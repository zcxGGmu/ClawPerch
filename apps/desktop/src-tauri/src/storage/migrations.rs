use rusqlite::Connection;
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;

use super::{StorageError, StorageErrorCode, StorageResult};

const INITIAL_SCHEMA_VERSION: i64 = 1;

pub fn run_migrations(connection: &Connection) -> StorageResult<()> {
    connection.execute_batch(INITIAL_SCHEMA).map_err(|error| {
        StorageError::new(
            StorageErrorCode::MigrationFailed,
            format!("SQLite initial migration failed: {error}"),
        )
    })?;

    connection
        .execute(
            "INSERT OR IGNORE INTO schema_migrations (version, applied_at) VALUES (?1, ?2)",
            (INITIAL_SCHEMA_VERSION, now()),
        )
        .map_err(|error| {
            StorageError::new(
                StorageErrorCode::MigrationFailed,
                format!("SQLite migration tracking failed: {error}"),
            )
        })?;

    Ok(())
}

fn now() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}

const INITIAL_SCHEMA: &str = r#"
CREATE TABLE IF NOT EXISTS schema_migrations (
  version INTEGER PRIMARY KEY,
  applied_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS settings (
  key TEXT PRIMARY KEY,
  value_json TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS source_configs (
  id TEXT PRIMARY KEY,
  provider TEXT NOT NULL,
  enabled INTEGER NOT NULL CHECK (enabled IN (0, 1)),
  config_json TEXT NOT NULL,
  created_at TEXT NOT NULL,
  updated_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS runtime_snapshots (
  id TEXT PRIMARY KEY,
  schema_version TEXT NOT NULL,
  mode TEXT NOT NULL,
  snapshot_json TEXT NOT NULL,
  agent_count INTEGER NOT NULL,
  task_count INTEGER NOT NULL,
  event_count INTEGER NOT NULL,
  created_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS adapter_runs (
  id TEXT PRIMARY KEY,
  mode TEXT NOT NULL,
  status TEXT NOT NULL,
  source_states_json TEXT NOT NULL,
  agent_count INTEGER NOT NULL,
  task_count INTEGER NOT NULL,
  event_count INTEGER NOT NULL,
  error_code TEXT,
  sanitized_message TEXT,
  started_at TEXT NOT NULL,
  completed_at TEXT
);

CREATE TABLE IF NOT EXISTS command_audits (
  id TEXT PRIMARY KEY,
  command_id TEXT NOT NULL,
  target_kind TEXT NOT NULL,
  target_id TEXT NOT NULL,
  risk_level TEXT NOT NULL,
  status TEXT NOT NULL,
  approval_required INTEGER NOT NULL CHECK (approval_required IN (0, 1)),
  approved_at TEXT,
  result_json TEXT,
  created_at TEXT NOT NULL
);
"#;
