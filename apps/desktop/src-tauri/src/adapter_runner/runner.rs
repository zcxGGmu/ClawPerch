use std::fs;
use std::path::PathBuf;
use std::process::{Command, Stdio};
use std::sync::Mutex;
use std::thread;
use std::time::{Duration, Instant};

use serde::Deserialize;
use serde_json::Value;

use crate::runtime_error::{RuntimeError, RuntimeErrorCode};

#[derive(Clone, Debug)]
pub struct AdapterRunnerConfig {
    pub adapter_command: String,
    pub adapter_args: Vec<String>,
    pub source_config_path: PathBuf,
    pub mode: String,
    pub privacy: String,
    pub timeout_ms: u64,
    pub temp_dir: PathBuf,
    pub env: Vec<(String, String)>,
}

impl Default for AdapterRunnerConfig {
    fn default() -> Self {
        let root = repo_root();
        Self {
            adapter_command: "python3".to_string(),
            adapter_args: vec!["-m".to_string(), "clawperch_adapter.cli".to_string()],
            source_config_path: root
                .join("packages/runtime-adapter/fixtures/source-config.fixture.json"),
            mode: "fixture".to_string(),
            privacy: "strict".to_string(),
            timeout_ms: 5_000,
            temp_dir: std::env::temp_dir().join("clawperch-runtime"),
            env: vec![(
                "PYTHONPATH".to_string(),
                root.join("packages/runtime-adapter/py")
                    .to_string_lossy()
                    .to_string(),
            )],
        }
    }
}

#[derive(Debug)]
pub struct AdapterRunnerResult {
    pub ok: bool,
    pub snapshot: Option<Value>,
    pub error: Option<RuntimeError>,
}

#[derive(Debug, Deserialize)]
#[serde(rename_all = "camelCase")]
struct AdapterRunSummary {
    exit_code: i32,
    status: String,
    error_code: String,
    message: String,
}

pub struct AdapterRunner {
    config: AdapterRunnerConfig,
    last_valid_snapshot: Mutex<Option<Value>>,
    in_flight_request_id: Mutex<Option<String>>,
}

impl AdapterRunner {
    pub fn new(config: AdapterRunnerConfig) -> Self {
        Self {
            config,
            last_valid_snapshot: Mutex::new(None),
            in_flight_request_id: Mutex::new(None),
        }
    }

    pub fn run(&self, request_id: &str) -> AdapterRunnerResult {
        {
            let mut in_flight = self
                .in_flight_request_id
                .lock()
                .expect("in-flight refresh mutex should not be poisoned");
            if let Some(existing_request_id) = in_flight.as_ref() {
                return AdapterRunnerResult {
                    ok: false,
                    snapshot: self.last_valid_snapshot(),
                    error: Some(RuntimeError::new(
                        RuntimeErrorCode::AdapterUnavailable,
                        format!("已有 Runtime Snapshot 刷新正在执行: {existing_request_id}"),
                        true,
                    )),
                };
            }
            *in_flight = Some(request_id.to_string());
        }

        let result = self.run_unlocked(request_id);

        let mut in_flight = self
            .in_flight_request_id
            .lock()
            .expect("in-flight refresh mutex should not be poisoned");
        *in_flight = None;

        result
    }

    pub fn cached_snapshot(&self) -> Option<Value> {
        self.last_valid_snapshot()
    }

    fn run_unlocked(&self, request_id: &str) -> AdapterRunnerResult {
        if let Err(error) = fs::create_dir_all(&self.config.temp_dir) {
            return self.failure(
                RuntimeErrorCode::AdapterUnavailable,
                format!("无法创建 Runtime Snapshot 临时目录: {error}"),
                true,
            );
        }

        let output_path = self
            .config
            .temp_dir
            .join(format!("{request_id}.runtime-snapshot.json"));
        let mut command = Command::new(&self.config.adapter_command);
        command
            .args(&self.config.adapter_args)
            .arg("generate")
            .arg("--sources")
            .arg(&self.config.source_config_path)
            .arg("--output")
            .arg(&output_path)
            .arg("--mode")
            .arg(&self.config.mode)
            .arg("--privacy")
            .arg(&self.config.privacy)
            .stdout(Stdio::piped())
            .stderr(Stdio::piped());

        for (key, value) in &self.config.env {
            command.env(key, value);
        }

        let mut child = match command.spawn() {
            Ok(child) => child,
            Err(error) => {
                return self.failure(
                    RuntimeErrorCode::AdapterUnavailable,
                    format!("Runtime Adapter 启动失败: {error}"),
                    true,
                );
            }
        };

        let started = Instant::now();
        let timeout = Duration::from_millis(self.config.timeout_ms);
        loop {
            match child.try_wait() {
                Ok(Some(_status)) => break,
                Ok(None) if started.elapsed() > timeout => {
                    let _ = child.kill();
                    let _ = child.wait();
                    return self.failure(
                        RuntimeErrorCode::AdapterUnavailable,
                        "Runtime Adapter 执行超时",
                        true,
                    );
                }
                Ok(None) => thread::sleep(Duration::from_millis(25)),
                Err(error) => {
                    return self.failure(
                        RuntimeErrorCode::AdapterUnavailable,
                        format!("Runtime Adapter 状态读取失败: {error}"),
                        true,
                    );
                }
            }
        }

        let output = match child.wait_with_output() {
            Ok(output) => output,
            Err(error) => {
                return self.failure(
                    RuntimeErrorCode::AdapterUnavailable,
                    format!("Runtime Adapter 输出读取失败: {error}"),
                    true,
                );
            }
        };

        let exit_code = output.status.code().unwrap_or(50);
        let stdout = String::from_utf8_lossy(&output.stdout);
        let summary = parse_summary(&stdout);

        match exit_code {
            0 | 10 => self.accept_snapshot(exit_code, &output_path, summary),
            20 => self.failure_with_last_valid(
                RuntimeErrorCode::AdapterValidationFailed,
                summary_message(summary, "Runtime Snapshot validation failed"),
                true,
            ),
            30 => self.failure_with_last_valid(
                RuntimeErrorCode::PrivacyBlocked,
                summary_message(summary, "Runtime Adapter privacy policy blocked output"),
                false,
            ),
            40 => self.failure_with_last_valid(
                RuntimeErrorCode::SourceConfigInvalid,
                summary_message(summary, "Runtime source configuration is invalid"),
                false,
            ),
            50 => self.failure_with_last_valid(
                RuntimeErrorCode::AdapterUnavailable,
                summary_message(summary, "Runtime Adapter unavailable"),
                true,
            ),
            _ => self.failure_with_last_valid(
                RuntimeErrorCode::Unknown,
                summary_message(summary, "Runtime Adapter failed with unknown exit code"),
                true,
            ),
        }
    }

    fn accept_snapshot(
        &self,
        exit_code: i32,
        output_path: &PathBuf,
        summary: Option<AdapterRunSummary>,
    ) -> AdapterRunnerResult {
        let snapshot = match fs::read_to_string(output_path) {
            Ok(raw) => match serde_json::from_str::<Value>(&raw) {
                Ok(snapshot) => snapshot,
                Err(error) => {
                    return self.failure_with_last_valid(
                        RuntimeErrorCode::AdapterValidationFailed,
                        format!("Runtime Snapshot JSON parse failed: {error}"),
                        true,
                    );
                }
            },
            Err(error) => {
                return self.failure_with_last_valid(
                    RuntimeErrorCode::AdapterValidationFailed,
                    format!("Runtime Snapshot output missing: {error}"),
                    true,
                );
            }
        };

        if let Err(message) = validate_runtime_snapshot(&snapshot) {
            return self.failure_with_last_valid(
                RuntimeErrorCode::AdapterValidationFailed,
                message,
                true,
            );
        }

        *self
            .last_valid_snapshot
            .lock()
            .expect("last valid snapshot mutex should not be poisoned") = Some(snapshot.clone());

        let _ = fs::remove_file(output_path);

        if exit_code == 10 {
            return AdapterRunnerResult {
                ok: false,
                snapshot: Some(snapshot),
                error: Some(RuntimeError::new(
                    RuntimeErrorCode::SourceDegraded,
                    summary_message(summary, "Runtime source degraded"),
                    true,
                )),
            };
        }

        AdapterRunnerResult {
            ok: true,
            snapshot: Some(snapshot),
            error: None,
        }
    }

    fn failure(
        &self,
        code: RuntimeErrorCode,
        message: impl Into<String>,
        retryable: bool,
    ) -> AdapterRunnerResult {
        AdapterRunnerResult {
            ok: false,
            snapshot: None,
            error: Some(RuntimeError::new(code, message, retryable)),
        }
    }

    fn failure_with_last_valid(
        &self,
        code: RuntimeErrorCode,
        message: impl Into<String>,
        retryable: bool,
    ) -> AdapterRunnerResult {
        AdapterRunnerResult {
            ok: false,
            snapshot: self.last_valid_snapshot(),
            error: Some(RuntimeError::new(code, message, retryable)),
        }
    }

    fn last_valid_snapshot(&self) -> Option<Value> {
        self.last_valid_snapshot
            .lock()
            .expect("last valid snapshot mutex should not be poisoned")
            .clone()
    }
}

impl Default for AdapterRunner {
    fn default() -> Self {
        Self::new(AdapterRunnerConfig::default())
    }
}

fn parse_summary(stdout: &str) -> Option<AdapterRunSummary> {
    stdout.lines().rev().find_map(|line| {
        let line = line.trim();
        if line.is_empty() {
            return None;
        }
        serde_json::from_str::<AdapterRunSummary>(line).ok()
    })
}

fn summary_message(summary: Option<AdapterRunSummary>, fallback: &str) -> String {
    summary
        .map(|summary| {
            let _ = (&summary.exit_code, &summary.status, &summary.error_code);
            summary.message
        })
        .filter(|message| !message.trim().is_empty())
        .unwrap_or_else(|| fallback.to_string())
}

fn validate_runtime_snapshot(snapshot: &Value) -> Result<(), String> {
    let object = snapshot
        .as_object()
        .ok_or_else(|| "Runtime Snapshot must be a JSON object".to_string())?;

    for key in [
        "schemaVersion",
        "updatedAt",
        "refreshPolicy",
        "privacyMode",
        "sourceHealth",
        "statusDefinitions",
        "agents",
        "tasks",
        "events",
        "commandTemplates",
        "costSummary",
        "governanceSignals",
    ] {
        if !object.contains_key(key) {
            return Err(format!("Runtime Snapshot missing required field: {key}"));
        }
    }

    if snapshot["schemaVersion"] != "clawperch.agent-runtime-state.v2" {
        return Err("Runtime Snapshot schemaVersion is unsupported".to_string());
    }

    let privacy = snapshot["privacyMode"]
        .as_object()
        .ok_or_else(|| "Runtime Snapshot privacyMode must be an object".to_string())?;
    for key in ["hideRawPrompt", "hideSecrets", "hideFullCommand"] {
        if privacy.get(key).and_then(Value::as_bool) != Some(true) {
            return Err(format!("Runtime Snapshot privacyMode.{key} must be true"));
        }
    }
    if privacy.get("visibleEvidence").and_then(Value::as_str) != Some("summaries-only") {
        return Err(
            "Runtime Snapshot privacyMode.visibleEvidence must be summaries-only".to_string(),
        );
    }

    for key in [
        "statusDefinitions",
        "agents",
        "tasks",
        "events",
        "commandTemplates",
        "governanceSignals",
    ] {
        if !snapshot[key].is_array() {
            return Err(format!("Runtime Snapshot {key} must be an array"));
        }
    }

    let source_health = snapshot["sourceHealth"]
        .as_object()
        .ok_or_else(|| "Runtime Snapshot sourceHealth must be an object".to_string())?;
    for provider in ["openclaw", "codex", "localScanner", "logs"] {
        if !source_health
            .get(provider)
            .and_then(Value::as_object)
            .is_some_and(|health| health.get("label").and_then(Value::as_str).is_some())
        {
            return Err(format!(
                "Runtime Snapshot sourceHealth.{provider} is required"
            ));
        }
    }

    Ok(())
}

fn repo_root() -> PathBuf {
    PathBuf::from(env!("CARGO_MANIFEST_DIR"))
        .ancestors()
        .nth(3)
        .expect("src-tauri must live under apps/desktop")
        .to_path_buf()
}
