use clawperch_desktop::storage::{
    RuntimeMode, SourceConfig, SourceProviderName, SqliteStorage, StorageErrorCode,
};
use std::fs;

fn migrated_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(temp_dir.path().join("clawperch-source-config.sqlite3"))
        .expect("SQLite storage should open");
    storage
        .run_migrations()
        .expect("initial migrations should run");
    (temp_dir, storage)
}

#[test]
fn missing_source_config_loads_disabled_local_readonly_defaults() {
    let (_temp_dir, storage) = migrated_storage();

    let config = storage
        .load_source_config()
        .expect("default source config should load");

    assert_eq!(config.schema_version, "clawperch.source-config.v1");
    assert_eq!(config.mode, RuntimeMode::LocalReadonly);
    assert_eq!(config.privacy, "strict");
    assert!(!config.providers.openclaw.enabled);
    assert!(!config.providers.codex.enabled);
    assert!(!config.providers.local_scanner.enabled);
    assert!(!config.providers.logs.enabled);
}

#[test]
fn source_config_round_trips_provider_rows() {
    let (temp_dir, storage) = migrated_storage();
    let openclaw_root = temp_dir.path().join("openclaw-state");
    fs::create_dir_all(&openclaw_root).unwrap();
    let mut config = SourceConfig::disabled_default();
    config.providers.openclaw.enabled = true;
    config.providers.openclaw.root_path = openclaw_root.to_string_lossy().to_string();

    storage
        .save_source_config(&config)
        .expect("valid source config should persist");

    let loaded = storage
        .load_source_config()
        .expect("persisted source config should load");
    assert!(loaded.providers.openclaw.enabled);
    assert_eq!(
        loaded.providers.openclaw.root_path,
        openclaw_root.canonicalize().unwrap().to_string_lossy()
    );
    assert_eq!(
        loaded.enabled_providers(),
        vec![SourceProviderName::OpenClaw]
    );
}

#[test]
fn enabled_provider_rejects_broad_home_or_root_paths() {
    let (_temp_dir, storage) = migrated_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.local_scanner.enabled = true;
    config.providers.local_scanner.allowlisted_roots = vec!["/".to_string()];

    let error = storage
        .save_source_config(&config)
        .expect_err("root path should be rejected");

    assert_eq!(error.code(), StorageErrorCode::SourceConfigInvalid);
}

#[test]
fn symlink_escape_is_rejected_for_enabled_provider() {
    let (temp_dir, storage) = migrated_storage();
    let allowed = temp_dir.path().join("allowed");
    let outside = temp_dir.path().join("outside");
    fs::create_dir_all(&allowed).unwrap();
    fs::create_dir_all(&outside).unwrap();
    let escape = allowed.join("escape");
    #[cfg(unix)]
    std::os::unix::fs::symlink(&outside, &escape).unwrap();

    let mut config = SourceConfig::disabled_default();
    config.providers.codex.enabled = true;
    config.providers.codex.session_roots = vec![escape.to_string_lossy().to_string()];

    let error = storage
        .save_source_config(&config)
        .expect_err("symlink escape should be rejected");

    assert_eq!(error.code(), StorageErrorCode::SourceConfigInvalid);
}

#[test]
fn forbidden_markers_are_rejected_before_sqlite_write() {
    let (_temp_dir, storage) = migrated_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.openclaw.enabled = true;
    config.providers.openclaw.root_path = "/tmp/SECRET_VALUE_SHOULD_NOT_LEAK".to_string();

    let error = storage
        .save_source_config(&config)
        .expect_err("sensitive source config should be rejected");

    assert_eq!(error.code(), StorageErrorCode::SensitiveDataBlocked);
    assert!(storage
        .load_source_config()
        .unwrap()
        .enabled_providers()
        .is_empty());
}

#[test]
fn source_config_error_message_sanitizes_token_like_paths() {
    let (_temp_dir, storage) = migrated_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.openclaw.enabled = true;
    config.providers.openclaw.root_path = "/tmp/token-value".to_string();

    let error = storage
        .save_source_config(&config)
        .expect_err("token-like path should fail safely");

    assert_eq!(
        error.message(),
        "Storage operation failed with sanitized details"
    );
}
