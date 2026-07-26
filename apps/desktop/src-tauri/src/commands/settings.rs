use std::path::PathBuf;

use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;
use uuid::Uuid;

use crate::runtime_error::{CommandResponse, RuntimeError, RuntimeErrorCode};
use crate::storage::{
    AppSettings, AppSettingsPatch, ClearSnapshotCacheResult, DiagnosticRetentionStatus,
    SqliteStorage, StorageError, StorageErrorCode,
};

pub struct LocalStorageState {
    storage: SqliteStorage,
}

impl LocalStorageState {
    pub fn new(storage: SqliteStorage) -> Self {
        storage
            .run_migrations()
            .expect("ClawPerch SQLite migrations should run during storage initialization");
        Self { storage }
    }

    pub fn storage(&self) -> &SqliteStorage {
        &self.storage
    }
}

impl Default for LocalStorageState {
    fn default() -> Self {
        let storage = SqliteStorage::open(default_storage_path())
            .expect("ClawPerch SQLite storage should open during app startup");
        Self::new(storage)
    }
}

#[tauri::command]
pub fn get_settings(state: tauri::State<'_, LocalStorageState>) -> CommandResponse<AppSettings> {
    get_settings_with_storage(state.storage())
}

#[tauri::command]
pub fn save_settings(
    state: tauri::State<'_, LocalStorageState>,
    patch: AppSettingsPatch,
) -> CommandResponse<AppSettings> {
    save_settings_with_storage(state.storage(), patch)
}

#[tauri::command]
pub fn clear_snapshot_cache(
    state: tauri::State<'_, LocalStorageState>,
) -> CommandResponse<ClearSnapshotCacheResult> {
    clear_snapshot_cache_with_storage(state.storage())
}

#[tauri::command]
pub fn get_diagnostic_retention_status(
    state: tauri::State<'_, LocalStorageState>,
) -> CommandResponse<DiagnosticRetentionStatus> {
    get_diagnostic_retention_status_with_storage(state.storage())
}

pub fn get_settings_with_storage(storage: &SqliteStorage) -> CommandResponse<AppSettings> {
    let request_id = format!("settings-load-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match storage.load_settings() {
        Ok(settings) => CommandResponse::ok(settings, request_id, completed_at),
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
            request_id,
            completed_at,
        ),
    }
}

pub fn save_settings_with_storage(
    storage: &SqliteStorage,
    patch: AppSettingsPatch,
) -> CommandResponse<AppSettings> {
    let request_id = format!("settings-save-{}", Uuid::new_v4());
    let completed_at = completed_at();

    let current = match storage.load_settings() {
        Ok(settings) => settings,
        Err(error) => {
            return CommandResponse::error(
                None,
                runtime_error_from_storage(error),
                request_id,
                completed_at,
            );
        }
    };
    let next = current.apply_patch(patch);

    match storage.save_settings(&next) {
        Ok(()) => {
            if let Err(error) = storage
                .enforce_snapshot_retention(next.snapshot_retention_count)
                .and_then(|_| storage.enforce_adapter_run_retention(next.snapshot_retention_count))
                .and_then(|_| {
                    storage.enforce_diagnostic_age_retention(
                        &completed_at,
                        next.diagnostic_retention_max_age_days,
                    )
                })
            {
                return CommandResponse::error(
                    None,
                    runtime_error_from_storage(error),
                    request_id,
                    completed_at,
                );
            }

            CommandResponse::ok(next, request_id, completed_at)
        }
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
            request_id,
            completed_at,
        ),
    }
}

pub fn clear_snapshot_cache_with_storage(
    storage: &SqliteStorage,
) -> CommandResponse<ClearSnapshotCacheResult> {
    let request_id = format!("settings-clear-cache-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match storage.clear_runtime_snapshot_cache() {
        Ok(result) => CommandResponse::ok(result, request_id, completed_at),
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
            request_id,
            completed_at,
        ),
    }
}

pub fn get_diagnostic_retention_status_with_storage(
    storage: &SqliteStorage,
) -> CommandResponse<DiagnosticRetentionStatus> {
    let request_id = format!("diagnostic-retention-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match storage.diagnostic_retention_status() {
        Ok(status) => CommandResponse::ok(status, request_id, completed_at),
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
            request_id,
            completed_at,
        ),
    }
}

pub fn runtime_error_from_storage(error: StorageError) -> RuntimeError {
    let code = match error.code() {
        StorageErrorCode::ValidationFailed => RuntimeErrorCode::ValidationFailed,
        StorageErrorCode::SensitiveDataBlocked => RuntimeErrorCode::PrivacyBlocked,
        StorageErrorCode::SourceConfigInvalid => RuntimeErrorCode::SourceConfigInvalid,
        StorageErrorCode::Unavailable | StorageErrorCode::MigrationFailed => {
            RuntimeErrorCode::StorageUnavailable
        }
    };

    RuntimeError::new(
        code,
        error.message(),
        matches!(error.code(), StorageErrorCode::Unavailable),
    )
}

fn default_storage_path() -> PathBuf {
    if let Ok(path) = std::env::var("CLAWPERCH_STORAGE_PATH") {
        return PathBuf::from(path);
    }

    let base = std::env::var("HOME")
        .map(PathBuf::from)
        .unwrap_or_else(|_| std::env::temp_dir());

    base.join("Library")
        .join("Application Support")
        .join("ClawPerch")
        .join("clawperch-v5.sqlite3")
}

fn completed_at() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}
