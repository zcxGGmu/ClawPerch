use serde_json::Value;
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;
use uuid::Uuid;

use crate::adapter_runner::{AdapterRunner, AdapterRunnerResult};
use crate::commands::settings::{runtime_error_from_storage, LocalStorageState};
use crate::runtime_error::{CommandResponse, RuntimeError, RuntimeErrorCode};
use crate::storage::{
    AdapterRunInsert, RuntimeMode, RuntimeSnapshotInsert, SourceHealthHistoryEntry, SqliteStorage,
};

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
    storage: tauri::State<'_, LocalStorageState>,
) -> CommandResponse<Value> {
    refresh_runtime_snapshot_with_runner_and_storage(&state.runner, Some(storage.storage()))
}

#[tauri::command]
pub fn get_runtime_snapshot(state: tauri::State<'_, LocalRuntimeState>) -> CommandResponse<Value> {
    get_runtime_snapshot_with_runner(&state.runner)
}

#[tauri::command]
pub fn get_source_health_history(
    storage: tauri::State<'_, LocalStorageState>,
    limit: Option<u64>,
) -> CommandResponse<Vec<SourceHealthHistoryEntry>> {
    get_source_health_history_with_storage(storage.storage(), limit)
}

pub fn refresh_runtime_snapshot_with_runner(runner: &AdapterRunner) -> CommandResponse<Value> {
    refresh_runtime_snapshot_with_runner_and_storage(runner, None)
}

pub fn refresh_runtime_snapshot_with_runner_and_storage(
    runner: &AdapterRunner,
    storage: Option<&SqliteStorage>,
) -> CommandResponse<Value> {
    let request_id = format!("runtime-refresh-{}", Uuid::new_v4());
    let AdapterRunnerResult {
        ok,
        snapshot,
        error,
    } = runner.run(&request_id);
    let completed_at = completed_at();

    if ok {
        if let Some(snapshot) = snapshot {
            return response_with_storage_persistence(
                storage,
                CommandResponse::ok(snapshot, request_id, completed_at),
            );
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

    response_with_storage_persistence(
        storage,
        CommandResponse::error(
            snapshot,
            error.unwrap_or_else(|| {
                RuntimeError::new(RuntimeErrorCode::Unknown, "Runtime refresh failed", true)
            }),
            request_id,
            completed_at,
        ),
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

pub fn get_source_health_history_with_storage(
    storage: &SqliteStorage,
    limit: Option<u64>,
) -> CommandResponse<Vec<SourceHealthHistoryEntry>> {
    let request_id = format!("source-health-history-{}", Uuid::new_v4());
    let completed_at = completed_at();

    match storage.source_health_history(limit.unwrap_or(12)) {
        Ok(history) => CommandResponse::ok(history, request_id, completed_at),
        Err(error) => CommandResponse::error(
            None,
            runtime_error_from_storage(error),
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

fn response_with_storage_persistence(
    storage: Option<&SqliteStorage>,
    response: CommandResponse<Value>,
) -> CommandResponse<Value> {
    let Some(storage) = storage else {
        return response;
    };

    let should_persist_snapshot = response.ok
        || response
            .error
            .as_ref()
            .is_some_and(|error| error.code == RuntimeErrorCode::SourceDegraded);

    if should_persist_snapshot {
        if let Some(snapshot) = response.data.as_ref() {
            if let Err(error) = persist_runtime_snapshot_response(storage, &response, snapshot) {
                return CommandResponse::error(
                    response.data,
                    runtime_error_from_storage(error),
                    response.request_id,
                    response.completed_at,
                );
            }
        }
    }

    if let Err(error) = persist_adapter_run_response(storage, &response) {
        return CommandResponse::error(
            response.data,
            runtime_error_from_storage(error),
            response.request_id,
            response.completed_at,
        );
    }

    if let Err(error) = enforce_diagnostic_retention(storage) {
        return CommandResponse::error(
            response.data,
            runtime_error_from_storage(error),
            response.request_id,
            response.completed_at,
        );
    }

    response
}

fn persist_runtime_snapshot_response(
    storage: &SqliteStorage,
    response: &CommandResponse<Value>,
    snapshot: &Value,
) -> crate::storage::StorageResult<()> {
    let snapshot_id = snapshot
        .get("snapshotId")
        .and_then(Value::as_str)
        .filter(|value| !value.trim().is_empty())
        .map(ToString::to_string)
        .unwrap_or_else(|| response.request_id.clone());
    let created_at = snapshot
        .get("updatedAt")
        .and_then(Value::as_str)
        .unwrap_or(&response.completed_at)
        .to_string();
    let insert = RuntimeSnapshotInsert::from_snapshot(snapshot_id, snapshot.clone(), created_at)?;
    let settings = storage.load_settings()?;

    storage.persist_runtime_snapshot(insert)?;
    storage.enforce_snapshot_retention(settings.snapshot_retention_count)
}

fn persist_adapter_run_response(
    storage: &SqliteStorage,
    response: &CommandResponse<Value>,
) -> crate::storage::StorageResult<()> {
    let snapshot = response.data.as_ref();
    let error = response.error.as_ref();
    let status = if response.ok {
        "ok"
    } else if error.is_some_and(|error| error.code == RuntimeErrorCode::SourceDegraded) {
        "degraded"
    } else {
        "error"
    };

    let run = AdapterRunInsert {
        id: format!("adapter-run-{}", response.request_id),
        mode: snapshot
            .and_then(|snapshot| snapshot.get("mode"))
            .and_then(Value::as_str)
            .map(runtime_mode_from_str)
            .unwrap_or(RuntimeMode::Fixture),
        status: status.to_string(),
        source_states_json: snapshot
            .and_then(|snapshot| snapshot.get("sourceHealth"))
            .cloned()
            .unwrap_or_else(|| serde_json::json!({})),
        agent_count: snapshot
            .and_then(|snapshot| snapshot.get("agents"))
            .and_then(Value::as_array)
            .map_or(0, |items| items.len() as u64),
        task_count: snapshot
            .and_then(|snapshot| snapshot.get("tasks"))
            .and_then(Value::as_array)
            .map_or(0, |items| items.len() as u64),
        event_count: snapshot
            .and_then(|snapshot| snapshot.get("events"))
            .and_then(Value::as_array)
            .map_or(0, |items| items.len() as u64),
        error_code: error.map(|error| format!("{:?}", error.code)),
        sanitized_message: error.map(|error| error.message.clone()),
        started_at: response.completed_at.clone(),
        completed_at: Some(response.completed_at.clone()),
    };

    storage.persist_adapter_run(run)
}

fn enforce_diagnostic_retention(storage: &SqliteStorage) -> crate::storage::StorageResult<()> {
    let settings = storage.load_settings()?;
    storage.enforce_snapshot_retention(settings.snapshot_retention_count)?;
    storage.enforce_adapter_run_retention(settings.snapshot_retention_count)?;
    storage.enforce_diagnostic_age_retention(
        &completed_at(),
        settings.diagnostic_retention_max_age_days,
    )
}

fn runtime_mode_from_str(value: &str) -> RuntimeMode {
    match value {
        "local-readonly" => RuntimeMode::LocalReadonly,
        "local-guarded" => RuntimeMode::LocalGuarded,
        _ => RuntimeMode::Fixture,
    }
}
