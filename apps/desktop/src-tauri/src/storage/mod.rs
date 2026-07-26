pub mod command_audits;
pub mod migrations;
pub mod settings;
pub mod snapshots;
pub mod source_config;

use std::fmt;
use std::path::Path;
use std::sync::Mutex;

use rusqlite::Connection;

pub use command_audits::{CommandAuditInsert, CommandAuditRecord};
pub use settings::{AppSettings, AppSettingsPatch, RuntimeMode};
pub use snapshots::{
    AdapterRunInsert, AdapterRunRecord, ClearSnapshotCacheResult, DiagnosticRetentionStatus,
    RuntimeSnapshotInsert, RuntimeSnapshotRecord, SourceHealthHistoryEntry,
};
pub use source_config::{
    CodexSourceConfig, LocalScannerSourceConfig, LogsSourceConfig, OpenClawSourceConfig,
    SourceConfig, SourceConfigProviders, SourceProviderName, SOURCE_CONFIG_SCHEMA_VERSION,
};

pub type StorageResult<T> = Result<T, StorageError>;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum StorageErrorCode {
    Unavailable,
    MigrationFailed,
    ValidationFailed,
    SensitiveDataBlocked,
    SourceConfigInvalid,
}

#[derive(Debug)]
pub struct StorageError {
    code: StorageErrorCode,
    message: String,
}

impl StorageError {
    pub fn new(code: StorageErrorCode, message: impl Into<String>) -> Self {
        Self {
            code,
            message: sanitize_error_message(message.into()),
        }
    }

    pub fn code(&self) -> StorageErrorCode {
        self.code
    }

    pub fn message(&self) -> &str {
        &self.message
    }
}

impl fmt::Display for StorageError {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(formatter, "{}", self.message)
    }
}

impl std::error::Error for StorageError {}

pub struct SqliteStorage {
    connection: Mutex<Connection>,
}

impl SqliteStorage {
    pub fn open(path: impl AsRef<Path>) -> StorageResult<Self> {
        if let Some(parent) = path.as_ref().parent() {
            std::fs::create_dir_all(parent).map_err(|error| {
                StorageError::new(
                    StorageErrorCode::Unavailable,
                    format!("Unable to create SQLite storage directory: {error}"),
                )
            })?;
        }

        let connection = Connection::open(path).map_err(|error| {
            StorageError::new(
                StorageErrorCode::Unavailable,
                format!("Unable to open SQLite storage: {error}"),
            )
        })?;

        Ok(Self {
            connection: Mutex::new(connection),
        })
    }

    pub fn run_migrations(&self) -> StorageResult<()> {
        let connection = self.connection()?;
        migrations::run_migrations(&connection)
    }

    pub fn table_names(&self) -> StorageResult<Vec<String>> {
        let connection = self.connection()?;
        let mut statement = connection
            .prepare("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY name")
            .map_err(unavailable)?;
        let rows = statement
            .query_map([], |row| row.get::<_, String>(0))
            .map_err(unavailable)?;
        rows.collect::<Result<Vec<_>, _>>().map_err(unavailable)
    }

    pub fn applied_migration_versions(&self) -> StorageResult<Vec<i64>> {
        let connection = self.connection()?;
        let mut statement = connection
            .prepare("SELECT version FROM schema_migrations ORDER BY version")
            .map_err(unavailable)?;
        let rows = statement
            .query_map([], |row| row.get::<_, i64>(0))
            .map_err(unavailable)?;
        rows.collect::<Result<Vec<_>, _>>().map_err(unavailable)
    }

    pub fn load_settings(&self) -> StorageResult<AppSettings> {
        let connection = self.connection()?;
        settings::load_settings(&connection)
    }

    pub fn save_settings(&self, settings: &AppSettings) -> StorageResult<()> {
        let connection = self.connection()?;
        settings::save_settings(&connection, settings)
    }

    pub fn load_source_config(&self) -> StorageResult<SourceConfig> {
        let connection = self.connection()?;
        source_config::load_source_config(&connection)
    }

    pub fn save_source_config(&self, config: &SourceConfig) -> StorageResult<()> {
        let connection = self.connection()?;
        source_config::save_source_config(&connection, config)
    }

    pub fn preview_source_config_path(&self, raw_path: &str) -> StorageResult<String> {
        source_config::preview_source_config_path(raw_path)
    }

    pub fn persist_runtime_snapshot(&self, snapshot: RuntimeSnapshotInsert) -> StorageResult<()> {
        let connection = self.connection()?;
        snapshots::persist_runtime_snapshot(&connection, snapshot)
    }

    pub fn latest_runtime_snapshot(&self) -> StorageResult<Option<RuntimeSnapshotRecord>> {
        let connection = self.connection()?;
        snapshots::latest_runtime_snapshot(&connection)
    }

    pub fn runtime_snapshot_ids(&self) -> StorageResult<Vec<String>> {
        let connection = self.connection()?;
        snapshots::runtime_snapshot_ids(&connection)
    }

    pub fn runtime_snapshot_count(&self) -> StorageResult<u64> {
        let connection = self.connection()?;
        snapshots::runtime_snapshot_count(&connection)
    }

    pub fn enforce_snapshot_retention(&self, retention_count: u64) -> StorageResult<()> {
        let connection = self.connection()?;
        snapshots::enforce_snapshot_retention(&connection, retention_count)
    }

    pub fn clear_runtime_snapshot_cache(&self) -> StorageResult<ClearSnapshotCacheResult> {
        let connection = self.connection()?;
        snapshots::clear_runtime_snapshot_cache(&connection)
    }

    pub fn persist_adapter_run(&self, run: AdapterRunInsert) -> StorageResult<()> {
        let connection = self.connection()?;
        snapshots::persist_adapter_run(&connection, run)
    }

    pub fn adapter_run_ids(&self) -> StorageResult<Vec<String>> {
        let connection = self.connection()?;
        snapshots::adapter_run_ids(&connection)
    }

    pub fn adapter_run_count(&self) -> StorageResult<u64> {
        let connection = self.connection()?;
        snapshots::adapter_run_count(&connection)
    }

    pub fn enforce_adapter_run_retention(&self, retention_count: u64) -> StorageResult<()> {
        let connection = self.connection()?;
        snapshots::enforce_adapter_run_retention(&connection, retention_count)
    }

    pub fn enforce_diagnostic_age_retention(
        &self,
        now_utc: &str,
        max_age_days: u64,
    ) -> StorageResult<()> {
        let connection = self.connection()?;
        snapshots::enforce_diagnostic_age_retention(&connection, now_utc, max_age_days)
    }

    pub fn diagnostic_retention_status(&self) -> StorageResult<DiagnosticRetentionStatus> {
        let settings = self.load_settings()?;
        let connection = self.connection()?;
        snapshots::diagnostic_retention_status(&connection, &settings)
    }

    pub fn latest_adapter_run(&self) -> StorageResult<Option<AdapterRunRecord>> {
        let connection = self.connection()?;
        snapshots::latest_adapter_run(&connection)
    }

    pub fn source_health_history(
        &self,
        limit: u64,
    ) -> StorageResult<Vec<SourceHealthHistoryEntry>> {
        let connection = self.connection()?;
        snapshots::source_health_history(&connection, limit)
    }

    pub fn persist_command_audit(&self, audit: CommandAuditInsert) -> StorageResult<()> {
        let connection = self.connection()?;
        command_audits::persist_command_audit(&connection, audit)
    }

    pub fn command_audit_records(&self) -> StorageResult<Vec<CommandAuditRecord>> {
        let connection = self.connection()?;
        command_audits::command_audit_records(&connection)
    }

    fn connection(&self) -> StorageResult<std::sync::MutexGuard<'_, Connection>> {
        self.connection.lock().map_err(|_| {
            StorageError::new(
                StorageErrorCode::Unavailable,
                "SQLite storage connection lock is unavailable",
            )
        })
    }
}

pub fn unavailable(error: rusqlite::Error) -> StorageError {
    StorageError::new(StorageErrorCode::Unavailable, error.to_string())
}

pub fn validate_no_forbidden_markers(value: &str) -> StorageResult<()> {
    for marker in [
        "RAW_PROMPT_SHOULD_NOT_LEAK",
        "SECRET_VALUE_SHOULD_NOT_LEAK",
        "API_KEY_SHOULD_NOT_LEAK",
        "FULL_COMMAND_SHOULD_NOT_LEAK",
        "FULL_LOG_BODY_SHOULD_NOT_LEAK",
        "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    ] {
        if value.contains(marker) {
            return Err(StorageError::new(
                StorageErrorCode::SensitiveDataBlocked,
                "Storage payload contains a forbidden sensitive marker",
            ));
        }
    }

    Ok(())
}

fn sanitize_error_message(message: String) -> String {
    let lower = message.to_ascii_lowercase();
    if lower.contains("secret")
        || lower.contains("token")
        || lower.contains("api_key")
        || lower.contains("password")
    {
        return "Storage operation failed with sanitized details".to_string();
    }

    message
}
