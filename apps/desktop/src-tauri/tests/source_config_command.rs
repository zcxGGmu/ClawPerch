use clawperch_desktop::commands::source_config::{
    get_source_config_with_storage, preview_source_config_path_with_storage,
    save_source_config_with_storage, SourcePathPreviewRequest,
};
use clawperch_desktop::runtime_error::RuntimeErrorCode;
use clawperch_desktop::storage::{SourceConfig, SqliteStorage};
use std::fs;

fn state_storage() -> (tempfile::TempDir, SqliteStorage) {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let storage = SqliteStorage::open(
        temp_dir
            .path()
            .join("clawperch-source-config-command.sqlite3"),
    )
    .expect("SQLite storage should open");
    storage.run_migrations().unwrap();
    (temp_dir, storage)
}

#[test]
fn get_source_config_returns_disabled_defaults() {
    let (_temp_dir, storage) = state_storage();

    let response = get_source_config_with_storage(&storage);

    assert!(response.ok);
    assert!(!response.data.unwrap().providers.openclaw.enabled);
}

#[test]
fn save_source_config_rejects_invalid_path_without_changing_active_config() {
    let (_temp_dir, storage) = state_storage();
    let mut config = SourceConfig::disabled_default();
    config.providers.local_scanner.enabled = true;
    config.providers.local_scanner.allowlisted_roots = vec!["/".to_string()];

    let response = save_source_config_with_storage(&storage, config);

    assert!(!response.ok);
    assert_eq!(
        response.error.unwrap().code,
        RuntimeErrorCode::SourceConfigInvalid
    );
    assert!(storage
        .load_source_config()
        .unwrap()
        .enabled_providers()
        .is_empty());
}

#[test]
fn preview_source_config_path_returns_canonical_path() {
    let (temp_dir, storage) = state_storage();
    let root = temp_dir.path().join("codex");
    fs::create_dir_all(&root).unwrap();

    let response = preview_source_config_path_with_storage(
        &storage,
        SourcePathPreviewRequest {
            raw_path: root.to_string_lossy().to_string(),
        },
    );

    assert!(response.ok);
    assert_eq!(
        response.data.unwrap().canonical_path,
        root.canonicalize().unwrap().to_string_lossy()
    );
}

#[test]
fn preview_source_config_path_rejects_disallowed_root() {
    let (_temp_dir, storage) = state_storage();

    let response = preview_source_config_path_with_storage(
        &storage,
        SourcePathPreviewRequest {
            raw_path: "/".to_string(),
        },
    );

    assert!(!response.ok);
    assert_eq!(
        response.error.unwrap().code,
        RuntimeErrorCode::SourceConfigInvalid
    );
}
