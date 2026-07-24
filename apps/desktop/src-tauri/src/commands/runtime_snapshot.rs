use serde_json::Value;
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;
use uuid::Uuid;

use crate::adapter_runner::{AdapterRunner, AdapterRunnerResult};
use crate::runtime_error::{CommandResponse, RuntimeError, RuntimeErrorCode};

#[derive(Default)]
pub struct LocalRuntimeState {
    runner: AdapterRunner,
}

impl LocalRuntimeState {
    pub fn new(runner: AdapterRunner) -> Self {
        Self { runner }
    }
}

#[tauri::command]
pub fn refresh_runtime_snapshot(
    state: tauri::State<'_, LocalRuntimeState>,
) -> CommandResponse<Value> {
    refresh_runtime_snapshot_with_runner(&state.runner)
}

#[tauri::command]
pub fn get_runtime_snapshot(state: tauri::State<'_, LocalRuntimeState>) -> CommandResponse<Value> {
    get_runtime_snapshot_with_runner(&state.runner)
}

pub fn refresh_runtime_snapshot_with_runner(runner: &AdapterRunner) -> CommandResponse<Value> {
    let request_id = format!("runtime-refresh-{}", Uuid::new_v4());
    let AdapterRunnerResult {
        ok,
        snapshot,
        error,
    } = runner.run(&request_id);
    let completed_at = completed_at();

    if ok {
        if let Some(snapshot) = snapshot {
            return CommandResponse::ok(snapshot, request_id, completed_at);
        }

        return CommandResponse::error(
            None,
            RuntimeError::new(
                RuntimeErrorCode::AdapterValidationFailed,
                "Runtime Adapter did not return a Runtime Snapshot",
                true,
            ),
            request_id,
            completed_at,
        );
    }

    CommandResponse::error(
        snapshot,
        error.unwrap_or_else(|| {
            RuntimeError::new(RuntimeErrorCode::Unknown, "Runtime refresh failed", true)
        }),
        request_id,
        completed_at,
    )
}

pub fn get_runtime_snapshot_with_runner(runner: &AdapterRunner) -> CommandResponse<Value> {
    let request_id = format!("runtime-cache-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match runner.cached_snapshot() {
        Some(snapshot) => CommandResponse::ok(snapshot, request_id, completed_at),
        None => CommandResponse::error(
            None,
            RuntimeError::new(
                RuntimeErrorCode::AdapterUnavailable,
                "Runtime Snapshot cache is empty",
                true,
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
