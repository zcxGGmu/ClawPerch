use rusqlite::{params, Connection, OptionalExtension};
use serde::Serialize;
use serde_json::Value;
use time::format_description::well_known::Rfc3339;
use time::{Duration, OffsetDateTime};

use super::settings::{AppSettings, RuntimeMode};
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

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct SourceHealthHistoryEntry {
    pub run_id: String,
    pub mode: String,
    pub status: String,
    pub provider: String,
    pub state: String,
    pub label: String,
    pub reason: Option<String>,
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

#[derive(Clone, Debug, PartialEq, Eq, serde::Serialize)]
#[serde(rename_all = "camelCase")]
pub struct DiagnosticRetentionStatus {
    pub debug_retention_enabled: bool,
    pub snapshot_retention_count: u64,
    pub diagnostic_retention_max_age_days: u64,
    pub retained_snapshots: u64,
    pub retained_adapter_runs: u64,
    pub adapter_run_retention_count: u64,
    pub raw_payload_retention: String,
    pub oldest_retained_snapshot_at: Option<String>,
    pub oldest_retained_adapter_run_at: Option<String>,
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

pub fn runtime_snapshot_count(connection: &Connection) -> StorageResult<u64> {
    let count = connection
        .query_row("SELECT COUNT(*) FROM runtime_snapshots", [], |row| {
            row.get::<_, i64>(0)
        })
        .map_err(unavailable)?;

    Ok(count as u64)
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
    validate_no_raw_local_paths(&source_states_json)?;
    if let Some(message) = &run.sanitized_message {
        validate_no_forbidden_markers(message)?;
        validate_no_raw_local_paths(message)?;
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

pub fn adapter_run_ids(connection: &Connection) -> StorageResult<Vec<String>> {
    let mut statement = connection
        .prepare("SELECT id FROM adapter_runs ORDER BY started_at DESC, id DESC")
        .map_err(unavailable)?;
    let rows = statement
        .query_map([], |row| row.get::<_, String>(0))
        .map_err(unavailable)?;
    rows.collect::<Result<Vec<_>, _>>().map_err(unavailable)
}

pub fn adapter_run_count(connection: &Connection) -> StorageResult<u64> {
    let count = connection
        .query_row("SELECT COUNT(*) FROM adapter_runs", [], |row| {
            row.get::<_, i64>(0)
        })
        .map_err(unavailable)?;

    Ok(count as u64)
}

pub fn enforce_adapter_run_retention(
    connection: &Connection,
    retention_count: u64,
) -> StorageResult<()> {
    if !(1..=100).contains(&retention_count) {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "adapterRunRetentionCount must be between 1 and 100",
        ));
    }

    connection
        .execute(
            "DELETE FROM adapter_runs WHERE id NOT IN ( \
             SELECT id FROM adapter_runs ORDER BY started_at DESC, id DESC LIMIT ?1 \
             )",
            [retention_count as i64],
        )
        .map_err(unavailable)?;

    Ok(())
}

pub fn enforce_diagnostic_age_retention(
    connection: &Connection,
    now_utc: &str,
    max_age_days: u64,
) -> StorageResult<()> {
    if !(1..=365).contains(&max_age_days) {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "diagnosticRetentionMaxAgeDays must be between 1 and 365",
        ));
    }

    let now = parse_rfc3339_timestamp(now_utc, "diagnostic retention now")?;
    let cutoff = now - Duration::days(max_age_days as i64);
    let cutoff = cutoff.format(&Rfc3339).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Unable to format diagnostic retention cutoff: {error}"),
        )
    })?;

    connection
        .execute("DELETE FROM runtime_snapshots WHERE created_at < ?1", [&cutoff])
        .map_err(unavailable)?;
    connection
        .execute("DELETE FROM adapter_runs WHERE started_at < ?1", [&cutoff])
        .map_err(unavailable)?;

    Ok(())
}

pub fn diagnostic_retention_status(
    connection: &Connection,
    settings: &AppSettings,
) -> StorageResult<DiagnosticRetentionStatus> {
    Ok(DiagnosticRetentionStatus {
        debug_retention_enabled: settings.debug_retention_enabled,
        snapshot_retention_count: settings.snapshot_retention_count,
        diagnostic_retention_max_age_days: settings.diagnostic_retention_max_age_days,
        retained_snapshots: runtime_snapshot_count(connection)?,
        retained_adapter_runs: adapter_run_count(connection)?,
        adapter_run_retention_count: settings.snapshot_retention_count,
        raw_payload_retention: "blocked".to_string(),
        oldest_retained_snapshot_at: oldest_runtime_snapshot_created_at(connection)?,
        oldest_retained_adapter_run_at: oldest_adapter_run_started_at(connection)?,
    })
}

fn oldest_runtime_snapshot_created_at(connection: &Connection) -> StorageResult<Option<String>> {
    let timestamp = connection
        .query_row(
            "SELECT created_at FROM runtime_snapshots ORDER BY created_at ASC, id ASC LIMIT 1",
            [],
            |row| row.get::<_, String>(0),
        )
        .optional()
        .map_err(unavailable)?;

    validate_optional_timestamp(timestamp, "oldest retained Runtime Snapshot")
}

fn oldest_adapter_run_started_at(connection: &Connection) -> StorageResult<Option<String>> {
    let timestamp = connection
        .query_row(
            "SELECT started_at FROM adapter_runs ORDER BY started_at ASC, id ASC LIMIT 1",
            [],
            |row| row.get::<_, String>(0),
        )
        .optional()
        .map_err(unavailable)?;

    validate_optional_timestamp(timestamp, "oldest retained adapter run")
}

fn validate_optional_timestamp(
    timestamp: Option<String>,
    label: &str,
) -> StorageResult<Option<String>> {
    if let Some(timestamp) = timestamp {
        parse_rfc3339_timestamp(&timestamp, label)?;
        return Ok(Some(timestamp));
    }

    Ok(None)
}

fn parse_rfc3339_timestamp(value: &str, label: &str) -> StorageResult<OffsetDateTime> {
    OffsetDateTime::parse(value, &Rfc3339).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("{label} timestamp is invalid: {error}"),
        )
    })
}

pub fn source_health_history(
    connection: &Connection,
    limit: u64,
) -> StorageResult<Vec<SourceHealthHistoryEntry>> {
    let bounded_limit = limit.clamp(1, 50);
    let mut statement = connection
        .prepare(
            "SELECT id, mode, status, source_states_json, agent_count, task_count, event_count, \
             error_code, sanitized_message, started_at, completed_at \
             FROM adapter_runs ORDER BY started_at DESC, id DESC LIMIT ?1",
        )
        .map_err(unavailable)?;
    let rows = statement
        .query_map([bounded_limit as i64], adapter_run_record_from_row)
        .map_err(unavailable)?;

    let mut history = Vec::new();

    for row in rows {
        let record = validate_adapter_run_record(row.map_err(unavailable)?)?;
        append_source_history_entries(&mut history, &record);
    }

    history.truncate(bounded_limit as usize);
    Ok(history)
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
    validate_no_raw_local_paths(&raw)?;
    if let Some(message) = &record.sanitized_message {
        validate_no_forbidden_markers(message)?;
        validate_no_raw_local_paths(message)?;
    }
    Ok(record)
}

fn append_source_history_entries(
    history: &mut Vec<SourceHealthHistoryEntry>,
    record: &AdapterRunRecord,
) {
    for provider in ["openclaw", "codex", "localScanner", "logs"] {
        let Some(source_state) = record.source_states_json.get(provider) else {
            continue;
        };
        history.push(source_history_entry(record, provider, source_state));
    }
}

fn source_history_entry(
    record: &AdapterRunRecord,
    provider: &str,
    source_state: &Value,
) -> SourceHealthHistoryEntry {
    let state = source_state
        .as_object()
        .and_then(|object| object.get("state"))
        .and_then(Value::as_str)
        .or_else(|| source_state.as_str())
        .filter(|state| {
            matches!(
                *state,
                "healthy" | "warn" | "degraded" | "offline" | "unknown"
            )
        })
        .unwrap_or("unknown")
        .to_string();
    let label = source_state
        .as_object()
        .and_then(|object| object.get("label"))
        .and_then(Value::as_str)
        .map(sanitize_history_text)
        .unwrap_or_else(|| provider_label(provider).to_string());
    let reason = source_state
        .as_object()
        .and_then(|object| object.get("reason"))
        .and_then(Value::as_str)
        .map(sanitize_history_text)
        .filter(|value| !value.trim().is_empty());

    SourceHealthHistoryEntry {
        run_id: record.id.clone(),
        mode: record.mode.as_str().to_string(),
        status: record.status.clone(),
        provider: provider.to_string(),
        state,
        label,
        reason,
        error_code: record.error_code.clone(),
        sanitized_message: record
            .sanitized_message
            .as_deref()
            .map(sanitize_history_text),
        started_at: record.started_at.clone(),
        completed_at: record.completed_at.clone(),
    }
}

fn provider_label(provider: &str) -> &str {
    match provider {
        "openclaw" => "OpenClaw",
        "codex" => "Codex",
        "localScanner" => "Local Scanner",
        "logs" => "Logs",
        _ => "Source",
    }
}

fn sanitize_history_text(value: &str) -> String {
    let mut sanitized = value.to_string();
    for marker in [
        "RAW_PROMPT_SHOULD_NOT_LEAK",
        "SECRET_VALUE_SHOULD_NOT_LEAK",
        "API_KEY_SHOULD_NOT_LEAK",
        "FULL_COMMAND_SHOULD_NOT_LEAK",
        "FULL_LOG_BODY_SHOULD_NOT_LEAK",
        "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    ] {
        sanitized = sanitized.replace(marker, "[redacted]");
    }

    if contains_raw_local_path(&sanitized) {
        return "[redacted local path]".to_string();
    }

    sanitized
}

fn validate_no_raw_local_paths(value: &str) -> StorageResult<()> {
    if contains_raw_local_path(value) {
        return Err(StorageError::new(
            StorageErrorCode::SensitiveDataBlocked,
            "Adapter run history contains a raw local path",
        ));
    }

    Ok(())
}

fn contains_raw_local_path(value: &str) -> bool {
    value.contains("/Users/")
        || value.contains("/home/")
        || value.contains("/private/")
        || value.contains("\\Users\\")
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
