use rusqlite::{params, Connection, OptionalExtension};
use serde_json::Value;

use super::settings::RuntimeMode;
use super::{
    unavailable, validate_no_forbidden_markers, StorageError, StorageErrorCode, StorageResult,
};

#[derive(Clone, Debug)]
pub struct RuntimeSnapshotInsert {
    pub id: String,
    pub schema_version: String,
    pub mode: RuntimeMode,
    pub snapshot_json: Value,
    pub agent_count: u64,
    pub task_count: u64,
    pub event_count: u64,
    pub created_at: String,
}

#[derive(Clone, Debug)]
pub struct RuntimeSnapshotRecord {
    pub id: String,
    pub schema_version: String,
    pub mode: RuntimeMode,
    pub snapshot_json: Value,
    pub agent_count: u64,
    pub task_count: u64,
    pub event_count: u64,
    pub created_at: String,
}

#[derive(Clone, Debug)]
pub struct AdapterRunInsert {
    pub id: String,
    pub mode: RuntimeMode,
    pub status: String,
    pub source_states_json: Value,
    pub agent_count: u64,
    pub task_count: u64,
    pub event_count: u64,
    pub error_code: Option<String>,
    pub sanitized_message: Option<String>,
    pub started_at: String,
    pub completed_at: Option<String>,
}

#[derive(Clone, Debug)]
pub struct AdapterRunRecord {
    pub id: String,
    pub mode: RuntimeMode,
    pub status: String,
    pub source_states_json: Value,
    pub agent_count: u64,
    pub task_count: u64,
    pub event_count: u64,
    pub error_code: Option<String>,
    pub sanitized_message: Option<String>,
    pub started_at: String,
    pub completed_at: Option<String>,
}

#[derive(Clone, Debug, serde::Serialize)]
#[serde(rename_all = "camelCase")]
pub struct ClearSnapshotCacheResult {
    pub cleared_snapshots: u64,
}

impl RuntimeSnapshotInsert {
    pub fn from_snapshot(id: String, snapshot: Value, created_at: String) -> StorageResult<Self> {
        let schema_version = snapshot
            .get("schemaVersion")
            .and_then(Value::as_str)
            .filter(|value| !value.trim().is_empty())
            .ok_or_else(|| {
                StorageError::new(
                    StorageErrorCode::ValidationFailed,
                    "Runtime Snapshot schemaVersion is required before persistence",
                )
            })?
            .to_string();

        if schema_version != "clawperch.agent-runtime-state.v2" {
            return Err(StorageError::new(
                StorageErrorCode::ValidationFailed,
                "Runtime Snapshot schemaVersion is unsupported",
            ));
        }

        let mode = runtime_mode_from_value(snapshot.get("mode")).unwrap_or(RuntimeMode::Fixture);
        let agent_count = array_len(&snapshot, "agents")?;
        let task_count = array_len(&snapshot, "tasks")?;
        let event_count = array_len(&snapshot, "events")?;

        Ok(Self {
            id,
            schema_version,
            mode,
            snapshot_json: snapshot,
            agent_count,
            task_count,
            event_count,
            created_at,
        })
    }
}

pub fn persist_runtime_snapshot(
    connection: &Connection,
    snapshot: RuntimeSnapshotInsert,
) -> StorageResult<()> {
    let snapshot_json = serde_json::to_string(&snapshot.snapshot_json).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Runtime Snapshot JSON serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&snapshot_json)?;

    connection
        .execute(
            "INSERT INTO runtime_snapshots \
             (id, schema_version, mode, snapshot_json, agent_count, task_count, event_count, created_at) \
             VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8) \
             ON CONFLICT(id) DO UPDATE SET \
             schema_version = excluded.schema_version, mode = excluded.mode, snapshot_json = excluded.snapshot_json, \
             agent_count = excluded.agent_count, task_count = excluded.task_count, event_count = excluded.event_count, \
             created_at = excluded.created_at",
            params![
                snapshot.id,
                snapshot.schema_version,
                snapshot.mode.as_str(),
                snapshot_json,
                snapshot.agent_count as i64,
                snapshot.task_count as i64,
                snapshot.event_count as i64,
                snapshot.created_at,
            ],
        )
        .map_err(unavailable)?;

    Ok(())
}

pub fn latest_runtime_snapshot(
    connection: &Connection,
) -> StorageResult<Option<RuntimeSnapshotRecord>> {
    connection
        .query_row(
            "SELECT id, schema_version, mode, snapshot_json, agent_count, task_count, event_count, created_at \
             FROM runtime_snapshots ORDER BY created_at DESC, id DESC LIMIT 1",
            [],
            runtime_snapshot_record_from_row,
        )
        .optional()
        .map_err(unavailable)?
        .map(validate_runtime_snapshot_record)
        .transpose()
}

pub fn runtime_snapshot_ids(connection: &Connection) -> StorageResult<Vec<String>> {
    let mut statement = connection
        .prepare("SELECT id FROM runtime_snapshots ORDER BY created_at DESC, id DESC")
        .map_err(unavailable)?;
    let rows = statement
        .query_map([], |row| row.get::<_, String>(0))
        .map_err(unavailable)?;
    rows.collect::<Result<Vec<_>, _>>().map_err(unavailable)
}

pub fn enforce_snapshot_retention(
    connection: &Connection,
    retention_count: u64,
) -> StorageResult<()> {
    if !(1..=100).contains(&retention_count) {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "snapshotRetentionCount must be between 1 and 100",
        ));
    }

    connection
        .execute(
            "DELETE FROM runtime_snapshots WHERE id NOT IN ( \
             SELECT id FROM runtime_snapshots ORDER BY created_at DESC, id DESC LIMIT ?1 \
             )",
            [retention_count as i64],
        )
        .map_err(unavailable)?;

    Ok(())
}

pub fn clear_runtime_snapshot_cache(
    connection: &Connection,
) -> StorageResult<ClearSnapshotCacheResult> {
    let cleared = connection
        .execute("DELETE FROM runtime_snapshots", [])
        .map_err(unavailable)?;

    Ok(ClearSnapshotCacheResult {
        cleared_snapshots: cleared as u64,
    })
}

pub fn persist_adapter_run(connection: &Connection, run: AdapterRunInsert) -> StorageResult<()> {
    let source_states_json = serde_json::to_string(&run.source_states_json).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Adapter run source state serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&source_states_json)?;
    if let Some(message) = &run.sanitized_message {
        validate_no_forbidden_markers(message)?;
    }

    connection
        .execute(
            "INSERT INTO adapter_runs \
             (id, mode, status, source_states_json, agent_count, task_count, event_count, error_code, sanitized_message, started_at, completed_at) \
             VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10, ?11)",
            params![
                run.id,
                run.mode.as_str(),
                run.status,
                source_states_json,
                run.agent_count as i64,
                run.task_count as i64,
                run.event_count as i64,
                run.error_code,
                run.sanitized_message,
                run.started_at,
                run.completed_at,
            ],
        )
        .map_err(unavailable)?;

    Ok(())
}

pub fn latest_adapter_run(connection: &Connection) -> StorageResult<Option<AdapterRunRecord>> {
    connection
        .query_row(
            "SELECT id, mode, status, source_states_json, agent_count, task_count, event_count, \
             error_code, sanitized_message, started_at, completed_at \
             FROM adapter_runs ORDER BY started_at DESC, id DESC LIMIT 1",
            [],
            adapter_run_record_from_row,
        )
        .optional()
        .map_err(unavailable)?
        .map(validate_adapter_run_record)
        .transpose()
}

fn runtime_snapshot_record_from_row(
    row: &rusqlite::Row<'_>,
) -> rusqlite::Result<RuntimeSnapshotRecord> {
    let mode: String = row.get(2)?;
    let snapshot_json: String = row.get(3)?;
    Ok(RuntimeSnapshotRecord {
        id: row.get(0)?,
        schema_version: row.get(1)?,
        mode: runtime_mode_from_str(&mode).unwrap_or(RuntimeMode::Fixture),
        snapshot_json: serde_json::from_str(&snapshot_json).unwrap_or(Value::Null),
        agent_count: row.get::<_, i64>(4)? as u64,
        task_count: row.get::<_, i64>(5)? as u64,
        event_count: row.get::<_, i64>(6)? as u64,
        created_at: row.get(7)?,
    })
}

fn adapter_run_record_from_row(row: &rusqlite::Row<'_>) -> rusqlite::Result<AdapterRunRecord> {
    let mode: String = row.get(1)?;
    let source_states_json: String = row.get(3)?;
    Ok(AdapterRunRecord {
        id: row.get(0)?,
        mode: runtime_mode_from_str(&mode).unwrap_or(RuntimeMode::Fixture),
        status: row.get(2)?,
        source_states_json: serde_json::from_str(&source_states_json).unwrap_or(Value::Null),
        agent_count: row.get::<_, i64>(4)? as u64,
        task_count: row.get::<_, i64>(5)? as u64,
        event_count: row.get::<_, i64>(6)? as u64,
        error_code: row.get(7)?,
        sanitized_message: row.get(8)?,
        started_at: row.get(9)?,
        completed_at: row.get(10)?,
    })
}

fn validate_runtime_snapshot_record(
    record: RuntimeSnapshotRecord,
) -> StorageResult<RuntimeSnapshotRecord> {
    let raw = serde_json::to_string(&record.snapshot_json).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Stored Runtime Snapshot JSON is invalid: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&raw)?;
    RuntimeSnapshotInsert::from_snapshot(
        record.id.clone(),
        record.snapshot_json.clone(),
        record.created_at.clone(),
    )?;
    Ok(record)
}

fn validate_adapter_run_record(record: AdapterRunRecord) -> StorageResult<AdapterRunRecord> {
    let raw = serde_json::to_string(&record.source_states_json).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Stored adapter run JSON is invalid: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&raw)?;
    if let Some(message) = &record.sanitized_message {
        validate_no_forbidden_markers(message)?;
    }
    Ok(record)
}

fn array_len(snapshot: &Value, key: &str) -> StorageResult<u64> {
    snapshot
        .get(key)
        .and_then(Value::as_array)
        .map(|items| items.len() as u64)
        .ok_or_else(|| {
            StorageError::new(
                StorageErrorCode::ValidationFailed,
                format!("Runtime Snapshot {key} must be an array before persistence"),
            )
        })
}

fn runtime_mode_from_value(value: Option<&Value>) -> Option<RuntimeMode> {
    value
        .and_then(Value::as_str)
        .and_then(runtime_mode_from_str)
}

fn runtime_mode_from_str(value: &str) -> Option<RuntimeMode> {
    match value {
        "fixture" => Some(RuntimeMode::Fixture),
        "local-readonly" => Some(RuntimeMode::LocalReadonly),
        "local-guarded" => Some(RuntimeMode::LocalGuarded),
        _ => None,
    }
}
