use rusqlite::{params, Connection};
use serde_json::Value;

use super::{
    unavailable, validate_no_forbidden_markers, StorageError, StorageErrorCode, StorageResult,
};

#[derive(Clone, Debug)]
pub struct CommandAuditInsert {
    pub id: String,
    pub command_id: String,
    pub target_kind: String,
    pub target_id: String,
    pub risk_level: String,
    pub status: String,
    pub approval_required: bool,
    pub approved_at: Option<String>,
    pub result_json: Value,
    pub created_at: String,
}

#[derive(Clone, Debug)]
pub struct CommandAuditRecord {
    pub id: String,
    pub command_id: String,
    pub target_kind: String,
    pub target_id: String,
    pub risk_level: String,
    pub status: String,
    pub approval_required: bool,
    pub approved_at: Option<String>,
    pub result_json: Value,
    pub created_at: String,
}

pub fn persist_command_audit(
    connection: &Connection,
    audit: CommandAuditInsert,
) -> StorageResult<()> {
    validate_audit_value("command_id", &audit.command_id)?;
    validate_audit_value("target_kind", &audit.target_kind)?;
    validate_audit_value("target_id", &audit.target_id)?;
    validate_audit_value("risk_level", &audit.risk_level)?;
    validate_audit_value("status", &audit.status)?;

    let result_json = serde_json::to_string(&audit.result_json).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Command audit result JSON serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&result_json)?;

    connection
        .execute(
            "INSERT INTO command_audits \
             (id, command_id, target_kind, target_id, risk_level, status, approval_required, approved_at, result_json, created_at) \
             VALUES (?1, ?2, ?3, ?4, ?5, ?6, ?7, ?8, ?9, ?10)",
            params![
                audit.id,
                audit.command_id,
                audit.target_kind,
                audit.target_id,
                audit.risk_level,
                audit.status,
                if audit.approval_required { 1 } else { 0 },
                audit.approved_at,
                result_json,
                audit.created_at,
            ],
        )
        .map_err(unavailable)?;

    Ok(())
}

pub fn command_audit_records(connection: &Connection) -> StorageResult<Vec<CommandAuditRecord>> {
    let mut statement = connection
        .prepare(
            "SELECT id, command_id, target_kind, target_id, risk_level, status, approval_required, \
             approved_at, result_json, created_at FROM command_audits ORDER BY created_at, id",
        )
        .map_err(unavailable)?;
    let rows = statement
        .query_map([], command_audit_record_from_row)
        .map_err(unavailable)?;

    rows.collect::<Result<Vec<_>, _>>()
        .map_err(unavailable)?
        .into_iter()
        .map(validate_command_audit_record)
        .collect()
}

fn command_audit_record_from_row(row: &rusqlite::Row<'_>) -> rusqlite::Result<CommandAuditRecord> {
    let result_json: String = row.get(8)?;
    Ok(CommandAuditRecord {
        id: row.get(0)?,
        command_id: row.get(1)?,
        target_kind: row.get(2)?,
        target_id: row.get(3)?,
        risk_level: row.get(4)?,
        status: row.get(5)?,
        approval_required: row.get::<_, i64>(6)? == 1,
        approved_at: row.get(7)?,
        result_json: serde_json::from_str(&result_json).unwrap_or(Value::Null),
        created_at: row.get(9)?,
    })
}

fn validate_command_audit_record(record: CommandAuditRecord) -> StorageResult<CommandAuditRecord> {
    validate_audit_value("command_id", &record.command_id)?;
    validate_audit_value("target_kind", &record.target_kind)?;
    validate_audit_value("target_id", &record.target_id)?;
    validate_audit_value("risk_level", &record.risk_level)?;
    validate_audit_value("status", &record.status)?;
    let result_json = serde_json::to_string(&record.result_json).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Stored command audit JSON is invalid: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&result_json)?;
    Ok(record)
}

fn validate_audit_value(field: &str, value: &str) -> StorageResult<()> {
    if value.trim().is_empty() {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Command audit {field} is required"),
        ));
    }
    validate_no_forbidden_markers(value)
}
