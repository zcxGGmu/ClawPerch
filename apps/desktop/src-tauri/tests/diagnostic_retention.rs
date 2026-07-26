use std::fs;
use std::path::{Path, PathBuf};

use clawperch_desktop::commands::settings::get_diagnostic_retention_status_with_storage;
use clawperch_desktop::storage::{
    AdapterRunInsert, AppSettings, RuntimeMode, RuntimeSnapshotInsert, SqliteStorage,
};
use serde_json::{json, Value};

fn repo_root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR"))
        .ancestors()
        .nth(3)
        .expect("src-tauri must live under apps/desktop")
        .to_path_buf()
}

fn fixture_snapshot() -> Value {
    let raw = fs::read_to_string(
        repo_root().join("apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json"),
    )
    .expect("fixture Runtime Snapshot should be readable");
    serde_json::from_str(&raw).expect("fixture Runtime Snapshot should be JSON")
}

fn migrated_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch.sqlite3"))
        .expect("SQLite storage should open");
    storage
        .run_migrations()
        .expect("SQLite migrations should run");
    (temp_dir, storage)
}

fn persist_adapter_run(storage: &SqliteStorage, index: usize) {
    storage
        .persist_adapter_run(AdapterRunInsert {
            id: format!("adapter-run-{index:02}"),
            mode: RuntimeMode::Fixture,
            status: "ok".to_string(),
            source_states_json: json!({
                "openclaw": {"state": "healthy", "label": "OpenClaw"},
                "codex": {"state": "unknown", "label": "Codex disabled"},
                "localScanner": {"state": "unknown", "label": "Local Scanner disabled"},
                "logs": {"state": "unknown", "label": "Logs disabled"}
            }),
            agent_count: 8,
            task_count: 7,
            event_count: 10,
            error_code: None,
            sanitized_message: Some("sanitized adapter run summary".to_string()),
            started_at: format!("2026-07-26T02:{index:02}:00Z"),
            completed_at: Some(format!("2026-07-26T02:{index:02}:01Z")),
        })
        .expect("sanitized adapter run should persist");
}

fn persist_runtime_snapshot(storage: &SqliteStorage, index: usize) {
    let insert = RuntimeSnapshotInsert::from_snapshot(
        format!("snapshot-{index:02}"),
        fixture_snapshot(),
        format!("2026-07-26T03:{index:02}:00Z"),
    )
    .expect("fixture snapshot should map to storage insert");
    storage
        .persist_runtime_snapshot(insert)
        .expect("Runtime Snapshot should persist");
}

#[test]
fn adapter_run_retention_keeps_latest_configured_count() {
    let (_temp_dir, storage) = migrated_storage();

    for index in 0..7 {
        persist_adapter_run(&storage, index);
    }

    storage
        .enforce_adapter_run_retention(3)
        .expect("adapter run retention should be enforced");

    let ids = storage
        .adapter_run_ids()
        .expect("adapter run ids should be readable");

    assert_eq!(
        ids,
        vec!["adapter-run-06", "adapter-run-05", "adapter-run-04"]
    );
}

#[test]
fn diagnostic_retention_status_returns_counts_without_payloads() {
    let (_temp_dir, storage) = migrated_storage();
    let settings = AppSettings {
        snapshot_retention_count: 3,
        debug_retention_enabled: false,
        ..AppSettings::default()
    };
    storage
        .save_settings(&settings)
        .expect("diagnostic settings should persist");

    for index in 0..2 {
        persist_runtime_snapshot(&storage, index);
    }
    for index in 0..4 {
        persist_adapter_run(&storage, index);
    }
    storage
        .enforce_adapter_run_retention(settings.snapshot_retention_count)
        .expect("adapter run retention should prune old rows");

    let response = get_diagnostic_retention_status_with_storage(&storage);

    assert!(response.ok);
    let status = response
        .data
        .expect("diagnostic retention status response should include data");
    assert!(!status.debug_retention_enabled);
    assert_eq!(status.snapshot_retention_count, 3);
    assert_eq!(status.retained_snapshots, 2);
    assert_eq!(status.retained_adapter_runs, 3);
    assert_eq!(status.adapter_run_retention_count, 3);
    assert_eq!(status.raw_payload_retention, "blocked");

    let serialized =
        serde_json::to_string(&status).expect("diagnostic status should serialize safely");
    assert!(!serialized.contains("/Users/"));
    assert!(!serialized.contains("RAW_PROMPT_SHOULD_NOT_LEAK"));
    assert!(!serialized.contains("FULL_LOG_BODY_SHOULD_NOT_LEAK"));
}
