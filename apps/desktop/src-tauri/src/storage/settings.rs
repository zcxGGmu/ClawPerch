use rusqlite::{params, Connection, OptionalExtension};
use serde::{Deserialize, Serialize};
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;

use super::{
    unavailable, validate_no_forbidden_markers, StorageError, StorageErrorCode, StorageResult,
};

const SETTINGS_KEY: &str = "app";

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "kebab-case")]
pub enum RuntimeMode {
    Fixture,
    LocalReadonly,
    LocalGuarded,
}

impl RuntimeMode {
    pub fn as_str(&self) -> &'static str {
        match self {
            RuntimeMode::Fixture => "fixture",
            RuntimeMode::LocalReadonly => "local-readonly",
            RuntimeMode::LocalGuarded => "local-guarded",
        }
    }
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct AppSettings {
    pub refresh_interval_seconds: u64,
    pub privacy_mode: String,
    pub runtime_mode: RuntimeMode,
    pub snapshot_retention_count: u64,
    pub debug_retention_enabled: bool,
    #[serde(default = "default_diagnostic_retention_max_age_days")]
    pub diagnostic_retention_max_age_days: u64,
}

impl Default for AppSettings {
    fn default() -> Self {
        Self {
            refresh_interval_seconds: 60,
            privacy_mode: "strict".to_string(),
            runtime_mode: RuntimeMode::Fixture,
            snapshot_retention_count: 25,
            debug_retention_enabled: false,
            diagnostic_retention_max_age_days: default_diagnostic_retention_max_age_days(),
        }
    }
}

#[derive(Clone, Debug, Default, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct AppSettingsPatch {
    pub refresh_interval_seconds: Option<u64>,
    pub privacy_mode: Option<String>,
    pub runtime_mode: Option<RuntimeMode>,
    pub snapshot_retention_count: Option<u64>,
    pub debug_retention_enabled: Option<bool>,
    pub diagnostic_retention_max_age_days: Option<u64>,
}

impl AppSettings {
    pub fn apply_patch(&self, patch: AppSettingsPatch) -> Self {
        Self {
            refresh_interval_seconds: patch
                .refresh_interval_seconds
                .unwrap_or(self.refresh_interval_seconds),
            privacy_mode: patch
                .privacy_mode
                .unwrap_or_else(|| self.privacy_mode.clone()),
            runtime_mode: patch
                .runtime_mode
                .unwrap_or_else(|| self.runtime_mode.clone()),
            snapshot_retention_count: patch
                .snapshot_retention_count
                .unwrap_or(self.snapshot_retention_count),
            debug_retention_enabled: patch
                .debug_retention_enabled
                .unwrap_or(self.debug_retention_enabled),
            diagnostic_retention_max_age_days: patch
                .diagnostic_retention_max_age_days
                .unwrap_or(self.diagnostic_retention_max_age_days),
        }
    }
}

pub fn validate_settings(settings: &AppSettings) -> StorageResult<()> {
    if !(15..=3600).contains(&settings.refresh_interval_seconds) {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "refreshIntervalSeconds must be between 15 and 3600",
        ));
    }

    if settings.privacy_mode != "strict" {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "privacyMode must remain strict for the V5 MVP",
        ));
    }

    if !(1..=100).contains(&settings.snapshot_retention_count) {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "snapshotRetentionCount must be between 1 and 100",
        ));
    }

    if !(1..=365).contains(&settings.diagnostic_retention_max_age_days) {
        return Err(StorageError::new(
            StorageErrorCode::ValidationFailed,
            "diagnosticRetentionMaxAgeDays must be between 1 and 365",
        ));
    }

    Ok(())
}

pub fn load_settings(connection: &Connection) -> StorageResult<AppSettings> {
    let raw = connection
        .query_row(
            "SELECT value_json FROM settings WHERE key = ?1",
            [SETTINGS_KEY],
            |row| row.get::<_, String>(0),
        )
        .optional()
        .map_err(unavailable)?;

    let Some(raw) = raw else {
        return Ok(AppSettings::default());
    };

    validate_no_forbidden_markers(&raw)?;
    let settings = serde_json::from_str::<AppSettings>(&raw).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Stored settings JSON is invalid: {error}"),
        )
    })?;
    validate_settings(&settings)?;

    Ok(settings)
}

pub fn save_settings(connection: &Connection, settings: &AppSettings) -> StorageResult<()> {
    validate_settings(settings)?;
    let value_json = serde_json::to_string(settings).map_err(|error| {
        StorageError::new(
            StorageErrorCode::ValidationFailed,
            format!("Settings JSON serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&value_json)?;

    connection
        .execute(
            "INSERT INTO settings (key, value_json, updated_at) VALUES (?1, ?2, ?3) \
             ON CONFLICT(key) DO UPDATE SET value_json = excluded.value_json, updated_at = excluded.updated_at",
            params![SETTINGS_KEY, value_json, now()],
        )
        .map_err(unavailable)?;

    Ok(())
}

fn now() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}

fn default_diagnostic_retention_max_age_days() -> u64 {
    30
}
