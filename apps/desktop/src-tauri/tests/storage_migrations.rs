use std::fs;
use std::path::{Path, PathBuf};

use clawperch_desktop::storage::{
    AdapterRunInsert, AppSettings, RuntimeMode, RuntimeSnapshotInsert, SqliteStorage,
    StorageErrorCode,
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

fn migrated_storage(temp_dir: &tempfile::TempDir) -> SqliteStorage {
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch.sqlite3"))
        .expect("SQLite storage should open");
    storage
        .run_migrations()
        .expect("initial migrations should run");
    storage
}

fn snapshot_insert(id: impl Into<String>, created_at: impl Into<String>) -> RuntimeSnapshotInsert {
    RuntimeSnapshotInsert::from_snapshot(id.into(), fixture_snapshot(), created_at.into())
        .expect("fixture snapshot should map to a storage insert")
}

#[test]
fn empty_database_runs_initial_migration_and_creates_required_tables() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);

    let tables = storage
        .table_names()
        .expect("table names should be readable after migration");

    for table_name in [
        "schema_migrations",
        "settings",
        "source_configs",
        "runtime_snapshots",
        "adapter_runs",
        "command_audits",
    ] {
        assert!(
            tables.contains(&table_name.to_string()),
            "{table_name} should be created by the first migration"
        );
    }

    assert_eq!(storage.applied_migration_versions().unwrap(), vec![1]);
}

#[test]
fn invalid_settings_value_is_rejected_before_write() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);
    let invalid = AppSettings {
        refresh_interval_seconds: 5,
        ..AppSettings::default()
    };

    let error = storage
        .save_settings(&invalid)
        .expect_err("refresh interval below 15 seconds should be rejected");

    assert_eq!(error.code(), StorageErrorCode::ValidationFailed);
    assert!(
        storage.load_settings().is_ok(),
        "failed writes should not corrupt default settings"
    );
}

#[test]
fn settings_round_trip_validates_after_read() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);
    let settings = AppSettings {
        refresh_interval_seconds: 120,
        runtime_mode: RuntimeMode::LocalReadonly,
        snapshot_retention_count: 12,
        debug_retention_enabled: true,
        ..AppSettings::default()
    };

    storage
        .save_settings(&settings)
        .expect("valid settings should persist");

    assert_eq!(storage.load_settings().unwrap(), settings);
}

#[test]
fn settings_survive_storage_reopen() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let db_path = temp_dir.path().join("clawperch.sqlite3");
    let settings = AppSettings {
        refresh_interval_seconds: 300,
        runtime_mode: RuntimeMode::LocalGuarded,
        snapshot_retention_count: 10,
        ..AppSettings::default()
    };

    {
        let storage = SqliteStorage::open(&db_path).expect("SQLite storage should open");
        storage.run_migrations().unwrap();
        storage.save_settings(&settings).unwrap();
    }

    let reopened = SqliteStorage::open(&db_path).expect("SQLite storage should reopen");
    reopened.run_migrations().unwrap();

    assert_eq!(reopened.load_settings().unwrap(), settings);
}

#[test]
fn snapshot_retention_keeps_latest_twenty_five_by_default() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);
    let settings = AppSettings::default();

    for index in 0..30 {
        let created_at = format!("2026-07-25T00:{index:02}:00Z");
        storage
            .persist_runtime_snapshot(snapshot_insert(format!("snapshot-{index:02}"), created_at))
            .expect("snapshot should persist");
        storage
            .enforce_snapshot_retention(settings.snapshot_retention_count)
            .expect("snapshot retention should run");
    }

    let ids = storage
        .runtime_snapshot_ids()
        .expect("snapshot ids should be readable");

    assert_eq!(ids.len(), 25);
    assert_eq!(ids.first().map(String::as_str), Some("snapshot-29"));
    assert_eq!(ids.last().map(String::as_str), Some("snapshot-05"));
    assert!(!ids.contains(&"snapshot-04".to_string()));
}

#[test]
fn adapter_run_summary_persists_without_raw_source_payloads() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);

    storage
        .persist_adapter_run(AdapterRunInsert {
            id: "adapter-run-1".to_string(),
            mode: RuntimeMode::Fixture,
            status: "ok".to_string(),
            source_states_json: json!({
                "openclaw": "healthy",
                "codex": "healthy",
                "localScanner": "warn",
                "logs": "healthy"
            }),
            agent_count: 8,
            task_count: 7,
            event_count: 10,
            error_code: None,
            sanitized_message: Some("generated valid Runtime Snapshot".to_string()),
            started_at: "2026-07-25T01:00:00Z".to_string(),
            completed_at: Some("2026-07-25T01:00:01Z".to_string()),
        })
        .expect("sanitized adapter summary should persist");

    let latest = storage
        .latest_adapter_run()
        .expect("latest adapter run should be readable")
        .expect("adapter run should exist");

    assert_eq!(latest.id, "adapter-run-1");
    assert_eq!(latest.agent_count, 8);
    assert_eq!(
        latest.sanitized_message.as_deref(),
        Some("generated valid Runtime Snapshot")
    );
}

#[test]
fn runtime_snapshot_persistence_rejects_forbidden_sensitive_markers() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);
    let mut snapshot = fixture_snapshot();
    snapshot["events"][0]["summary"] = Value::String("SECRET_VALUE_SHOULD_NOT_LEAK".to_string());
    let insert = RuntimeSnapshotInsert::from_snapshot(
        "sensitive-snapshot".to_string(),
        snapshot,
        "2026-07-25T02:00:00Z".to_string(),
    )
    .expect("storage insert shape should be created before privacy validation");

    let error = storage
        .persist_runtime_snapshot(insert)
        .expect_err("forbidden marker should be blocked before persistence");

    assert_eq!(error.code(), StorageErrorCode::SensitiveDataBlocked);
    assert!(storage.runtime_snapshot_ids().unwrap().is_empty());
}

#[test]
fn clear_snapshot_cache_removes_runtime_snapshots_without_resetting_settings() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = migrated_storage(&temp_dir);
    let settings = AppSettings {
        refresh_interval_seconds: 240,
        ..AppSettings::default()
    };

    storage.save_settings(&settings).unwrap();
    storage
        .persist_runtime_snapshot(snapshot_insert("snapshot-cache", "2026-07-25T03:00:00Z"))
        .unwrap();

    storage
        .clear_runtime_snapshot_cache()
        .expect("snapshot cache should clear");

    assert!(storage.runtime_snapshot_ids().unwrap().is_empty());
    assert_eq!(storage.load_settings().unwrap(), settings);
}

#[test]
fn storage_sensitive_marker_scan_artifact_contains_only_sanitized_rows() {
    let artifact_dir = Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("tests")
        .join(".artifacts")
        .join("storage");
    fs::create_dir_all(&artifact_dir).expect("storage artifact directory should be writable");
    let db_path = artifact_dir.join("clawperch-storage.sqlite3");
    let _ = fs::remove_file(&db_path);
    let storage = SqliteStorage::open(&db_path).expect("artifact SQLite storage should open");
    storage.run_migrations().unwrap();

    storage
        .save_settings(&AppSettings::default())
        .expect("safe default settings should persist");
    storage
        .persist_runtime_snapshot(snapshot_insert("artifact-snapshot", "2026-07-25T04:00:00Z"))
        .expect("safe Runtime Snapshot should persist to artifact database");

    assert!(db_path.exists());
}
