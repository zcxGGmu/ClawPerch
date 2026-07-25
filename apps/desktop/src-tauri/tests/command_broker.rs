use clawperch_desktop::command_broker::broker::{CommandBroker, CommandSnapshotContext};
use clawperch_desktop::command_broker::contracts::{
    CommandRequest, CommandRiskLevel, CommandStatus, CommandTargetKind,
};
use clawperch_desktop::runtime_error::RuntimeErrorCode;
use clawperch_desktop::storage::{
    CommandAuditInsert, RuntimeMode, SqliteStorage, StorageErrorCode,
};
use serde_json::json;
use std::fs;
use std::path::Path;

fn migrated_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch-command-broker.sqlite3"))
        .expect("SQLite storage should open");
    storage
        .run_migrations()
        .expect("initial migrations should run");
    (temp_dir, storage)
}

fn request(command_id: &str, target_kind: CommandTargetKind, target_id: &str) -> CommandRequest {
    CommandRequest {
        command_id: command_id.to_string(),
        target_kind,
        target_id: target_id.to_string(),
        requested_at: "2026-07-25T08:00:00Z".to_string(),
        snapshot_id: "snapshot-current".to_string(),
        approval_id: None,
    }
}

fn approved_request(
    command_id: &str,
    target_kind: CommandTargetKind,
    target_id: &str,
) -> CommandRequest {
    CommandRequest {
        approval_id: Some("approval-123".to_string()),
        ..request(command_id, target_kind, target_id)
    }
}

fn current_snapshot() -> CommandSnapshotContext {
    CommandSnapshotContext {
        snapshot_id: "snapshot-current".to_string(),
        mode: RuntimeMode::Fixture,
        stale: false,
    }
}

fn stale_snapshot() -> CommandSnapshotContext {
    CommandSnapshotContext {
        stale: true,
        ..current_snapshot()
    }
}

#[test]
fn unknown_command_id_is_blocked_and_audited() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let result = broker.preview(request(
        "not_in_whitelist",
        CommandTargetKind::Agent,
        "router",
    ));

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );

    let audits = storage.command_audit_records().unwrap();
    assert_eq!(audits.len(), 1);
    assert_eq!(audits[0].command_id, "not_in_whitelist");
    assert_eq!(audits[0].status, "blocked");
}

#[test]
fn safe_commands_preview_and_execute_through_broker() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let preview = broker.preview(request(
        "refresh_runtime_snapshot",
        CommandTargetKind::App,
        "runtime",
    ));

    assert!(preview.ok);
    let preview = preview
        .data
        .expect("safe command should return preview data");
    assert_eq!(preview.command_id, "refresh_runtime_snapshot");
    assert_eq!(preview.risk_level, CommandRiskLevel::Safe);
    assert!(!preview.approval_required);
    assert!(preview.summary.contains("刷新"));

    let result = broker.execute(
        request("open_log_summary", CommandTargetKind::Agent, "router"),
        current_snapshot(),
    );

    assert!(result.ok);
    let result = result.data.expect("safe command should return result data");
    assert_eq!(result.status, CommandStatus::Sent);
    assert_eq!(result.command_id, "open_log_summary");
    assert!(result.summary.contains("摘要"));

    let audits = storage.command_audit_records().unwrap();
    assert_eq!(audits.len(), 2);
    assert_eq!(audits[0].status, "previewed");
    assert_eq!(audits[1].status, "sent");
}

#[test]
fn guarded_command_preview_requires_approval() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let preview = broker.preview(request(
        "preview_retry_task",
        CommandTargetKind::Task,
        "task-recover-router",
    ));

    assert!(preview.ok);
    let preview = preview
        .data
        .expect("guarded command should return preview data");
    assert_eq!(preview.risk_level, CommandRiskLevel::Guarded);
    assert!(preview.approval_required);
    assert_eq!(
        preview.rollback_action_id.as_deref(),
        Some("rollback_last_command")
    );
}

#[test]
fn guarded_command_with_stale_snapshot_is_blocked() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let result = broker.execute(
        approved_request(
            "preview_retry_task",
            CommandTargetKind::Task,
            "task-recover-router",
        ),
        stale_snapshot(),
    );

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );
    assert!(result
        .error
        .as_ref()
        .expect("blocked command should include an error")
        .message
        .contains("stale"));
}

#[test]
fn dangerous_command_is_always_blocked() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let result = broker.execute(
        approved_request("execute_shell_command", CommandTargetKind::App, "terminal"),
        current_snapshot(),
    );

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );

    let audits = storage.command_audit_records().unwrap();
    assert_eq!(audits.len(), 1);
    assert_eq!(audits[0].command_id, "execute_shell_command");
    assert_eq!(audits[0].risk_level, "dangerous");
    assert_eq!(audits[0].status, "blocked");
    assert!(
        !audits[0]
            .result_json
            .to_string()
            .contains("FULL_COMMAND_SHOULD_NOT_LEAK"),
        "audit result must remain sanitized"
    );
}

#[test]
fn dangerous_command_remains_blocked_in_local_readonly_mode() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let result = broker.execute(
        approved_request("execute_shell_command", CommandTargetKind::App, "terminal"),
        CommandSnapshotContext {
            snapshot_id: "snapshot-local-readonly".to_string(),
            mode: RuntimeMode::LocalReadonly,
            stale: false,
        },
    );

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );

    let audits = storage.command_audit_records().unwrap();
    assert_eq!(audits.len(), 1);
    assert_eq!(audits[0].command_id, "execute_shell_command");
    assert_eq!(audits[0].risk_level, "dangerous");
    assert_eq!(audits[0].status, "blocked");
}

#[test]
fn dangerous_command_remains_blocked_in_local_guarded_mode() {
    let (_temp_dir, storage) = migrated_storage();
    let broker = CommandBroker::new(&storage);

    let result = broker.execute(
        approved_request("execute_shell_command", CommandTargetKind::App, "terminal"),
        CommandSnapshotContext {
            snapshot_id: "snapshot-local-guarded".to_string(),
            mode: RuntimeMode::LocalGuarded,
            stale: false,
        },
    );

    assert!(!result.ok);
    assert_eq!(
        result.error.as_ref().map(|error| &error.code),
        Some(&RuntimeErrorCode::CommandBlocked)
    );

    let audits = storage.command_audit_records().unwrap();
    assert_eq!(audits.len(), 1);
    assert_eq!(audits[0].command_id, "execute_shell_command");
    assert_eq!(audits[0].risk_level, "dangerous");
    assert_eq!(audits[0].status, "blocked");
}

#[test]
fn command_audit_persistence_rejects_forbidden_sensitive_markers() {
    let (_temp_dir, storage) = migrated_storage();

    let error = storage
        .persist_command_audit(CommandAuditInsert {
            id: "audit-sensitive".to_string(),
            command_id: "open_log_summary".to_string(),
            target_kind: "agent".to_string(),
            target_id: "router".to_string(),
            risk_level: "safe".to_string(),
            status: "sent".to_string(),
            approval_required: false,
            approved_at: None,
            result_json: json!({ "summary": "FULL_COMMAND_SHOULD_NOT_LEAK" }),
            created_at: "2026-07-25T08:10:00Z".to_string(),
        })
        .expect_err("forbidden command audit marker should be blocked");

    assert_eq!(error.code(), StorageErrorCode::SensitiveDataBlocked);
    assert!(storage.command_audit_records().unwrap().is_empty());
}

#[test]
fn command_audit_sensitive_marker_scan_artifact_contains_only_sanitized_rows() {
    let artifact_dir = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("tests")
        .join(".artifacts")
        .join("command-broker");
    fs::create_dir_all(&artifact_dir).expect("command audit artifact directory should be writable");
    let db_path = artifact_dir.join("clawperch-command-audits.sqlite3");
    let _ = fs::remove_file(&db_path);
    let storage = SqliteStorage::open(&db_path).expect("artifact SQLite storage should open");
    storage.run_migrations().unwrap();
    let broker = CommandBroker::new(&storage);

    let result = broker.execute(
        request("open_log_summary", CommandTargetKind::Agent, "router"),
        current_snapshot(),
    );

    assert!(result.ok);
    assert!(db_path.exists());
    assert_eq!(storage.command_audit_records().unwrap().len(), 1);
}
