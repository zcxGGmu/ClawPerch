use clawperch_desktop::commands::runtime_snapshot::get_source_health_history_with_storage;
use clawperch_desktop::storage::{AdapterRunInsert, RuntimeMode, SqliteStorage, StorageErrorCode};
use serde_json::json;

fn migrated_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch.sqlite3"))
        .expect("SQLite storage should open");
    storage
        .run_migrations()
        .expect("SQLite migrations should run");
    (temp_dir, storage)
}

fn persist_adapter_run(
    storage: &SqliteStorage,
    id: &str,
    status: &str,
    source_states_json: serde_json::Value,
    started_at: &str,
) {
    storage
        .persist_adapter_run(AdapterRunInsert {
            id: id.to_string(),
            mode: RuntimeMode::LocalReadonly,
            status: status.to_string(),
            source_states_json,
            agent_count: 2,
            task_count: 3,
            event_count: 4,
            error_code: if status == "degraded" {
                Some("SourceDegraded".to_string())
            } else {
                None
            },
            sanitized_message: Some("sanitized adapter run summary".to_string()),
            started_at: started_at.to_string(),
            completed_at: Some(started_at.to_string()),
        })
        .expect("sanitized adapter run should persist");
}

#[test]
fn source_health_history_derives_from_sanitized_adapter_runs() {
    let (_temp_dir, storage) = migrated_storage();

    persist_adapter_run(
        &storage,
        "adapter-run-older",
        "degraded",
        json!({
            "openclaw": {"state": "healthy", "label": "OpenClaw Local State"},
            "codex": {"state": "degraded", "label": "Codex Sessions", "reason": "timeout after configured budget"},
            "localScanner": {"state": "offline", "label": "Local Scanner", "reason": "allowlisted root missing"},
            "logs": {"state": "unknown", "label": "Logs disabled"}
        }),
        "2026-07-26T01:00:00Z",
    );
    persist_adapter_run(
        &storage,
        "adapter-run-newer",
        "ok",
        json!({
            "openclaw": {"state": "healthy", "label": "OpenClaw Local State"},
            "codex": {"state": "unknown", "label": "Codex disabled"},
            "localScanner": {"state": "degraded", "label": "Local Scanner", "reason": "maxFiles budget reached"},
            "logs": {"state": "unknown", "label": "Logs disabled"}
        }),
        "2026-07-26T01:05:00Z",
    );

    let response = get_source_health_history_with_storage(&storage, Some(8));

    assert!(response.ok);
    let history = response
        .data
        .expect("source health history response should include data");
    assert_eq!(history.len(), 8);
    assert_eq!(history[0].run_id, "adapter-run-newer");
    assert_eq!(history[0].provider, "openclaw");
    assert_eq!(history[0].state, "healthy");
    assert_eq!(history[1].provider, "codex");
    assert_eq!(history[1].state, "unknown");
    assert_eq!(history[2].provider, "localScanner");
    assert_eq!(history[2].state, "degraded");
    assert_eq!(history[6].provider, "localScanner");
    assert_eq!(history[6].state, "offline");
    assert_eq!(
        history[6].reason.as_deref(),
        Some("allowlisted root missing")
    );
}

#[test]
fn adapter_run_history_blocks_raw_local_paths_before_sqlite_write() {
    let (_temp_dir, storage) = migrated_storage();

    let error = storage
        .persist_adapter_run(AdapterRunInsert {
            id: "adapter-run-path-leak".to_string(),
            mode: RuntimeMode::LocalReadonly,
            status: "degraded".to_string(),
            source_states_json: json!({
                "localScanner": {
                    "state": "offline",
                    "label": "Local Scanner",
                    "reason": "root missing at /Users/zq/private/raw-workspace"
                }
            }),
            agent_count: 0,
            task_count: 0,
            event_count: 0,
            error_code: Some("SourceDegraded".to_string()),
            sanitized_message: Some("source degraded".to_string()),
            started_at: "2026-07-26T01:10:00Z".to_string(),
            completed_at: Some("2026-07-26T01:10:00Z".to_string()),
        })
        .expect_err("raw local paths should not persist in adapter run history");

    assert_eq!(error.code(), StorageErrorCode::SensitiveDataBlocked);
    assert!(storage.latest_adapter_run().unwrap().is_none());
}
