use serde::{Deserialize, Serialize};
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;
use uuid::Uuid;

use crate::commands::settings::{runtime_error_from_storage, LocalStorageState};
use crate::runtime_error::{CommandResponse, RuntimeError, RuntimeErrorCode};
use crate::storage::{SourceConfig, SqliteStorage};

#[derive(Clone, Debug, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SourcePathPreviewRequest {
    pub raw_path: String,
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct SourcePathPreview {
    pub canonical_path: String,
    pub allowed: bool,
}

#[tauri::command]
pub fn get_source_config(
    state: tauri::State<'_, LocalStorageState>,
) -> CommandResponse<SourceConfig> {
    get_source_config_with_storage(state.storage())
}

#[tauri::command]
pub fn save_source_config(
    state: tauri::State<'_, LocalStorageState>,
    config: SourceConfig,
) -> CommandResponse<SourceConfig> {
    save_source_config_with_storage(state.storage(), config)
}

#[tauri::command]
pub fn preview_source_config_path(
    state: tauri::State<'_, LocalStorageState>,
    request: SourcePathPreviewRequest,
) -> CommandResponse<SourcePathPreview> {
    preview_source_config_path_with_storage(state.storage(), request)
}

pub fn get_source_config_with_storage(storage: &SqliteStorage) -> CommandResponse<SourceConfig> {
    let request_id = format!("source-config-load-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match storage.load_source_config() {
        Ok(config) => CommandResponse::ok(config, request_id, completed_at),
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
            request_id,
            completed_at,
        ),
    }
}

pub fn save_source_config_with_storage(
    storage: &SqliteStorage,
    config: SourceConfig,
) -> CommandResponse<SourceConfig> {
    let request_id = format!("source-config-save-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match storage
        .save_source_config(&config)
        .and_then(|_| storage.load_source_config())
    {
        Ok(config) => CommandResponse::ok(config, request_id, completed_at),
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
            request_id,
            completed_at,
        ),
    }
}

pub fn preview_source_config_path_with_storage(
    _storage: &SqliteStorage,
    request: SourcePathPreviewRequest,
) -> CommandResponse<SourcePathPreview> {
    let request_id = format!("source-config-preview-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match std::fs::canonicalize(&request.raw_path) {
        Ok(path) => CommandResponse::ok(
            SourcePathPreview {
                canonical_path: path.to_string_lossy().to_string(),
                allowed: true,
            },
            request_id,
            completed_at,
        ),
        Err(_) => CommandResponse::error(
            None,
            RuntimeError::new(
                RuntimeErrorCode::SourceConfigInvalid,
                "source path could not be canonicalized",
                false,
            ),
            request_id,
            completed_at,
        ),
    }
}

fn completed_at() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}
