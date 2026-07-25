use rusqlite::{params, Connection};
use serde::{Deserialize, Serialize};
use std::path::{Path, PathBuf};
use time::format_description::well_known::Rfc3339;
use time::OffsetDateTime;

use super::{
    unavailable, validate_no_forbidden_markers, RuntimeMode, StorageError, StorageErrorCode,
    StorageResult,
};

pub const SOURCE_CONFIG_SCHEMA_VERSION: &str = "clawperch.source-config.v1";

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SourceConfig {
    pub schema_version: String,
    pub mode: RuntimeMode,
    pub privacy: String,
    pub providers: SourceConfigProviders,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct SourceConfigProviders {
    pub openclaw: OpenClawSourceConfig,
    pub codex: CodexSourceConfig,
    #[serde(rename = "localScanner")]
    pub local_scanner: LocalScannerSourceConfig,
    pub logs: LogsSourceConfig,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct OpenClawSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub root_path: String,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct CodexSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub session_roots: Vec<String>,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct LocalScannerSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub allowlisted_roots: Vec<String>,
    pub max_depth: u64,
    pub max_files: u64,
    pub include_globs: Vec<String>,
    pub exclude_globs: Vec<String>,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct LogsSourceConfig {
    pub enabled: bool,
    pub kind: String,
    pub allowlisted_roots: Vec<String>,
    pub timeout_ms: u64,
}

#[derive(Clone, Debug, PartialEq, Eq)]
pub enum SourceProviderName {
    OpenClaw,
    Codex,
    LocalScanner,
    Logs,
}

impl SourceConfig {
    pub fn disabled_default() -> Self {
        Self {
            schema_version: SOURCE_CONFIG_SCHEMA_VERSION.to_string(),
            mode: RuntimeMode::LocalReadonly,
            privacy: "strict".to_string(),
            providers: SourceConfigProviders {
                openclaw: OpenClawSourceConfig {
                    enabled: false,
                    kind: "openclaw-local-state".to_string(),
                    root_path: String::new(),
                    timeout_ms: 1500,
                },
                codex: CodexSourceConfig {
                    enabled: false,
                    kind: "codex-session-index".to_string(),
                    session_roots: Vec::new(),
                    timeout_ms: 1500,
                },
                local_scanner: LocalScannerSourceConfig {
                    enabled: false,
                    kind: "local-scanner-readonly".to_string(),
                    allowlisted_roots: Vec::new(),
                    max_depth: 4,
                    max_files: 500,
                    include_globs: vec!["**/*".to_string()],
                    exclude_globs: vec![
                        ".git/**".to_string(),
                        "node_modules/**".to_string(),
                        "target/**".to_string(),
                        ".env*".to_string(),
                        "**/*secret*".to_string(),
                    ],
                    timeout_ms: 1500,
                },
                logs: LogsSourceConfig {
                    enabled: false,
                    kind: "sanitized-evidence-log".to_string(),
                    allowlisted_roots: Vec::new(),
                    timeout_ms: 1000,
                },
            },
        }
    }

    pub fn enabled_providers(&self) -> Vec<SourceProviderName> {
        let mut providers = Vec::new();
        if self.providers.openclaw.enabled {
            providers.push(SourceProviderName::OpenClaw);
        }
        if self.providers.codex.enabled {
            providers.push(SourceProviderName::Codex);
        }
        if self.providers.local_scanner.enabled {
            providers.push(SourceProviderName::LocalScanner);
        }
        if self.providers.logs.enabled {
            providers.push(SourceProviderName::Logs);
        }
        providers
    }
}

pub fn load_source_config(connection: &Connection) -> StorageResult<SourceConfig> {
    let mut config = SourceConfig::disabled_default();
    let mut statement = connection
        .prepare("SELECT provider, enabled, config_json FROM source_configs ORDER BY provider")
        .map_err(unavailable)?;
    let rows = statement
        .query_map([], |row| {
            Ok((
                row.get::<_, String>(0)?,
                row.get::<_, i64>(1)? == 1,
                row.get::<_, String>(2)?,
            ))
        })
        .map_err(unavailable)?;

    for row in rows {
        let (provider, enabled, config_json) = row.map_err(unavailable)?;
        validate_no_forbidden_markers(&config_json)?;
        match provider.as_str() {
            "openclaw" => {
                config.providers.openclaw =
                    serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.openclaw.enabled = enabled;
            }
            "codex" => {
                config.providers.codex =
                    serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.codex.enabled = enabled;
            }
            "localScanner" => {
                config.providers.local_scanner =
                    serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.local_scanner.enabled = enabled;
            }
            "logs" => {
                config.providers.logs = serde_json::from_str(&config_json).map_err(json_invalid)?;
                config.providers.logs.enabled = enabled;
            }
            _ => {
                return Err(source_config_invalid(
                    "stored source config has unknown provider",
                ))
            }
        }
    }

    validate_source_config(&mut config)?;
    Ok(config)
}

pub fn save_source_config(connection: &Connection, input: &SourceConfig) -> StorageResult<()> {
    let mut config = input.clone();
    validate_source_config(&mut config)?;
    let updated_at = now();
    let tx = connection.unchecked_transaction().map_err(unavailable)?;
    tx.execute("DELETE FROM source_configs", [])
        .map_err(unavailable)?;
    insert_provider(
        &tx,
        "openclaw",
        config.providers.openclaw.enabled,
        &config.providers.openclaw,
        &updated_at,
    )?;
    insert_provider(
        &tx,
        "codex",
        config.providers.codex.enabled,
        &config.providers.codex,
        &updated_at,
    )?;
    insert_provider(
        &tx,
        "localScanner",
        config.providers.local_scanner.enabled,
        &config.providers.local_scanner,
        &updated_at,
    )?;
    insert_provider(
        &tx,
        "logs",
        config.providers.logs.enabled,
        &config.providers.logs,
        &updated_at,
    )?;
    tx.commit().map_err(unavailable)?;
    Ok(())
}

pub fn preview_source_config_path(raw_path: &str) -> StorageResult<String> {
    canonical_allowed_root(raw_path)
}

pub fn validate_source_config(config: &mut SourceConfig) -> StorageResult<()> {
    let serialized = serde_json::to_string(config).map_err(|error| {
        StorageError::new(
            StorageErrorCode::SourceConfigInvalid,
            format!("Source config serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&serialized)?;

    if config.schema_version != SOURCE_CONFIG_SCHEMA_VERSION {
        return Err(source_config_invalid(
            "unsupported source config schemaVersion",
        ));
    }
    if config.privacy != "strict" {
        return Err(source_config_invalid(
            "source config privacy must remain strict",
        ));
    }

    validate_provider_kind(
        &config.providers.openclaw.kind,
        &["openclaw-local-state", "openclaw-fixture"],
        "openclaw.kind",
    )?;
    validate_provider_kind(
        &config.providers.codex.kind,
        &["codex-session-index", "codex-fixture"],
        "codex.kind",
    )?;
    validate_provider_kind(
        &config.providers.local_scanner.kind,
        &["local-scanner-readonly", "local-scanner-fixture"],
        "localScanner.kind",
    )?;
    validate_provider_kind(
        &config.providers.logs.kind,
        &["sanitized-evidence-log", "logs-fixture"],
        "logs.kind",
    )?;

    validate_timeout(config.providers.openclaw.timeout_ms, "openclaw.timeoutMs")?;
    validate_timeout(config.providers.codex.timeout_ms, "codex.timeoutMs")?;
    validate_timeout(
        config.providers.local_scanner.timeout_ms,
        "localScanner.timeoutMs",
    )?;
    validate_timeout(config.providers.logs.timeout_ms, "logs.timeoutMs")?;
    validate_scan_budget(
        config.providers.local_scanner.max_depth,
        config.providers.local_scanner.max_files,
    )?;

    if config.providers.openclaw.enabled {
        config.providers.openclaw.root_path =
            canonical_allowed_root(&config.providers.openclaw.root_path)?;
    }
    if config.providers.codex.enabled {
        config.providers.codex.session_roots =
            canonical_allowed_roots(&config.providers.codex.session_roots)?;
    }
    if config.providers.local_scanner.enabled {
        config.providers.local_scanner.allowlisted_roots =
            canonical_allowed_roots(&config.providers.local_scanner.allowlisted_roots)?;
    }
    if config.providers.logs.enabled {
        config.providers.logs.allowlisted_roots =
            canonical_allowed_roots(&config.providers.logs.allowlisted_roots)?;
    }

    Ok(())
}

fn insert_provider<T: Serialize>(
    tx: &rusqlite::Transaction<'_>,
    provider: &str,
    enabled: bool,
    config: &T,
    updated_at: &str,
) -> StorageResult<()> {
    let config_json = serde_json::to_string(config).map_err(|error| {
        StorageError::new(
            StorageErrorCode::SourceConfigInvalid,
            format!("Source config provider serialization failed: {error}"),
        )
    })?;
    validate_no_forbidden_markers(&config_json)?;

    tx.execute(
        "INSERT INTO source_configs (id, provider, enabled, config_json, created_at, updated_at) \
         VALUES (?1, ?2, ?3, ?4, ?5, ?6)",
        params![
            format!("source-config-{provider}"),
            provider,
            if enabled { 1 } else { 0 },
            config_json,
            updated_at,
            updated_at,
        ],
    )
    .map_err(unavailable)?;

    Ok(())
}

fn canonical_allowed_roots(paths: &[String]) -> StorageResult<Vec<String>> {
    if paths.is_empty() {
        return Err(source_config_invalid(
            "enabled source provider requires at least one path",
        ));
    }

    paths
        .iter()
        .map(|path| canonical_allowed_root(path))
        .collect()
}

fn canonical_allowed_root(raw_path: &str) -> StorageResult<String> {
    let trimmed = raw_path.trim();
    if trimmed.is_empty() {
        return Err(source_config_invalid("source config path is required"));
    }
    validate_no_forbidden_markers(trimmed)?;
    reject_sensitive_path_terms(trimmed)?;

    let path = Path::new(trimmed);
    if !path.is_absolute() {
        return Err(source_config_invalid("source config path must be absolute"));
    }

    let metadata = std::fs::symlink_metadata(path).map_err(|error| {
        source_config_invalid(format!(
            "source config path could not be inspected: {error}"
        ))
    })?;
    if metadata.file_type().is_symlink() {
        return Err(source_config_invalid(
            "source config path must not be a symlink",
        ));
    }

    let canonical = path.canonicalize().map_err(|error| {
        source_config_invalid(format!(
            "source config path could not be canonicalized: {error}"
        ))
    })?;
    reject_broad_root(&canonical)?;

    let canonical_path = canonical.to_string_lossy().to_string();
    validate_no_forbidden_markers(&canonical_path)?;

    Ok(canonical_path)
}

fn reject_sensitive_path_terms(raw_path: &str) -> StorageResult<()> {
    let lower = raw_path.to_ascii_lowercase();
    if lower.contains("secret")
        || lower.contains("token")
        || lower.contains("api_key")
        || lower.contains("password")
    {
        return Err(source_config_invalid(format!(
            "source config path contains sensitive term: {raw_path}"
        )));
    }

    Ok(())
}

fn reject_broad_root(path: &Path) -> StorageResult<()> {
    if path.parent().is_none() {
        return Err(source_config_invalid(
            "source config path must not be filesystem root",
        ));
    }

    if let Some(home) = home_dir().and_then(|home| home.canonicalize().ok()) {
        if path == home {
            return Err(source_config_invalid(
                "source config path must not be the home directory",
            ));
        }
    }

    Ok(())
}

fn validate_provider_kind(value: &str, allowed: &[&str], label: &str) -> StorageResult<()> {
    if allowed.contains(&value) {
        Ok(())
    } else {
        Err(source_config_invalid(format!("{label} is invalid")))
    }
}

fn validate_timeout(value: u64, label: &str) -> StorageResult<()> {
    if (100..=10_000).contains(&value) {
        Ok(())
    } else {
        Err(source_config_invalid(format!(
            "{label} must be between 100 and 10000"
        )))
    }
}

fn validate_scan_budget(max_depth: u64, max_files: u64) -> StorageResult<()> {
    if !(1..=8).contains(&max_depth) {
        return Err(source_config_invalid(
            "localScanner.maxDepth must be between 1 and 8",
        ));
    }
    if !(1..=5000).contains(&max_files) {
        return Err(source_config_invalid(
            "localScanner.maxFiles must be between 1 and 5000",
        ));
    }
    Ok(())
}

fn json_invalid(error: serde_json::Error) -> StorageError {
    StorageError::new(
        StorageErrorCode::SourceConfigInvalid,
        format!("Stored source config JSON is invalid: {error}"),
    )
}

fn source_config_invalid(message: impl Into<String>) -> StorageError {
    StorageError::new(StorageErrorCode::SourceConfigInvalid, message)
}

fn home_dir() -> Option<PathBuf> {
    std::env::var_os("HOME").map(PathBuf::from)
}

fn now() -> String {
    OffsetDateTime::now_utc()
        .format(&Rfc3339)
        .unwrap_or_else(|_| "1970-01-01T00:00:00Z".to_string())
}
