use std::fs;
use std::io::Write;
use std::path::{Path, PathBuf};

use clawperch_desktop::adapter_runner::{AdapterRunner, AdapterRunnerConfig};
use clawperch_desktop::commands::runtime_snapshot::{
    get_runtime_snapshot_with_runner, refresh_runtime_snapshot_with_runner,
    refresh_runtime_snapshot_with_runner_and_storage,
};
use clawperch_desktop::runtime_error::RuntimeErrorCode;
use clawperch_desktop::storage::SqliteStorage;
use serde_json::Value;

fn repo_root() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR"))
        .ancestors()
        .nth(3)
        .expect("src-tauri must live under apps/desktop")
        .to_path_buf()
}

fn fixture_snapshot_path() -> PathBuf {
    repo_root().join("apps/desktop/src/fixtures/runtime/base-runtime-snapshot.json")
}

fn write_adapter_snapshot(temp_dir: &Path) -> PathBuf {
    let raw =
        fs::read_to_string(fixture_snapshot_path()).expect("fixture snapshot should be readable");
    let mut snapshot: Value = serde_json::from_str(&raw).expect("fixture snapshot should be JSON");
    snapshot["mode"] = Value::String("fixture".to_string());

    let snapshot_path = temp_dir.join("adapter-runtime-snapshot.json");
    fs::write(
        &snapshot_path,
        serde_json::to_string_pretty(&snapshot).expect("snapshot should serialize"),
    )
    .expect("adapter-like snapshot should be writable");
    snapshot_path
}

fn write_invalid_adapter_snapshot(temp_dir: &Path) -> PathBuf {
    let snapshot_path = write_adapter_snapshot(temp_dir);
    let raw = fs::read_to_string(&snapshot_path).expect("adapter snapshot should be readable");
    let mut snapshot: Value = serde_json::from_str(&raw).expect("adapter snapshot should be JSON");
    snapshot
        .as_object_mut()
        .expect("adapter snapshot should be an object")
        .remove("privacyMode");
    fs::write(
        &snapshot_path,
        serde_json::to_string_pretty(&snapshot).expect("snapshot should serialize"),
    )
    .expect("invalid adapter snapshot should be writable");
    snapshot_path
}

fn fixture_source_config_path() -> PathBuf {
    repo_root().join("packages/runtime-adapter/fixtures/source-config.fixture.json")
}

fn write_fake_adapter(temp_dir: &Path) -> PathBuf {
    let script_path = temp_dir.join("fake_adapter.py");
    let script = r#"
import json
import os
import shutil
import sys
import time

scenario_path = os.environ["CLAWPERCH_FAKE_ADAPTER_SCENARIO"]
with open(scenario_path, "r", encoding="utf-8") as handle:
    scenario = json.load(handle)

if scenario.get("sleep_ms"):
    time.sleep(scenario["sleep_ms"] / 1000)

if "--output" in sys.argv and scenario.get("snapshot_path"):
    output_path = sys.argv[sys.argv.index("--output") + 1]
    shutil.copyfile(scenario["snapshot_path"], output_path)

print(json.dumps({
    "exitCode": scenario["exit_code"],
    "status": scenario.get("status", "ok"),
    "errorCode": scenario.get("error_code", ""),
    "message": scenario.get("message", "fake adapter completed"),
    "agentCount": scenario.get("agent_count", 8),
    "taskCount": scenario.get("task_count", 7),
    "eventCount": scenario.get("event_count", 10),
    "sourceStates": scenario.get("source_states", {}),
}))
sys.exit(scenario["exit_code"])
"#;
    fs::write(&script_path, script).expect("fake adapter script should be writable");
    script_path
}

fn write_scenario(
    path: &Path,
    exit_code: i32,
    status: &str,
    error_code: &str,
    message: &str,
    snapshot_path: Option<&Path>,
) {
    let mut scenario = serde_json::json!({
        "exit_code": exit_code,
        "status": status,
        "error_code": error_code,
        "message": message,
    });

    if let Some(snapshot_path) = snapshot_path {
        scenario["snapshot_path"] = serde_json::json!(snapshot_path);
    }

    let mut file = fs::File::create(path).expect("scenario file should be writable");
    file.write_all(scenario.to_string().as_bytes())
        .expect("scenario JSON should be writable");
}

fn fake_runner(temp_dir: &Path, scenario_path: &Path) -> AdapterRunner {
    fake_runner_with_timeout(temp_dir, scenario_path, 2_000)
}

fn fake_runner_with_timeout(
    temp_dir: &Path,
    scenario_path: &Path,
    timeout_ms: u64,
) -> AdapterRunner {
    let adapter_script = write_fake_adapter(temp_dir);
    AdapterRunner::new(AdapterRunnerConfig {
        adapter_command: "python3".to_string(),
        adapter_args: vec![adapter_script.to_string_lossy().to_string()],
        source_config_path: fixture_source_config_path(),
        mode: "fixture".to_string(),
        privacy: "strict".to_string(),
        timeout_ms,
        temp_dir: temp_dir.to_path_buf(),
        env: vec![(
            "CLAWPERCH_FAKE_ADAPTER_SCENARIO".to_string(),
            scenario_path.to_string_lossy().to_string(),
        )],
    })
}

fn migrated_storage(temp_dir: &Path) -> SqliteStorage {
    let storage = SqliteStorage::open(temp_dir.join("clawperch.sqlite3"))
        .expect("SQLite storage should open");
    storage
        .run_migrations()
        .expect("SQLite migrations should run");
    storage
}

fn write_timeout_scenario(path: &Path) {
    let scenario = serde_json::json!({
        "exit_code": 0,
        "status": "ok",
        "error_code": "",
        "message": "this response should time out",
        "sleep_ms": 250,
    });
    fs::write(path, scenario.to_string()).expect("timeout scenario should be writable");
}

#[test]
fn runtime_snapshot_command_returns_valid_command_response_in_fixture_mode() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let scenario_path = temp_dir.path().join("scenario.json");
    let adapter_snapshot_path = write_adapter_snapshot(temp_dir.path());
    write_scenario(
        &scenario_path,
        0,
        "ok",
        "",
        "generated valid Runtime Snapshot",
        Some(&adapter_snapshot_path),
    );

    let runner = fake_runner(temp_dir.path(), &scenario_path);
    let response = refresh_runtime_snapshot_with_runner(&runner);

    assert!(response.ok);
    assert!(response.error.is_none());
    assert!(!response.request_id.is_empty());
    assert!(!response.completed_at.is_empty());

    let snapshot = response
        .data
        .expect("successful response should include data");
    assert_eq!(
        snapshot["schemaVersion"],
        Value::String("clawperch.agent-runtime-state.v2".to_string())
    );
    assert_eq!(snapshot["mode"], Value::String("fixture".to_string()));
}

#[test]
fn runtime_snapshot_command_invokes_packaged_fixture_adapter() {
    let runner = AdapterRunner::default();
    let response = refresh_runtime_snapshot_with_runner(&runner);

    assert!(response.ok);
    assert_eq!(
        response.data.expect("adapter response should include data")["mode"],
        Value::String("fixture".to_string())
    );
}

#[test]
fn runtime_snapshot_command_persists_accepted_snapshot_and_adapter_run() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let scenario_path = temp_dir.path().join("scenario.json");
    let adapter_snapshot_path = write_adapter_snapshot(temp_dir.path());
    write_scenario(
        &scenario_path,
        0,
        "ok",
        "",
        "generated valid Runtime Snapshot",
        Some(&adapter_snapshot_path),
    );

    let runner = fake_runner(temp_dir.path(), &scenario_path);
    let storage = migrated_storage(temp_dir.path());
    let response = refresh_runtime_snapshot_with_runner_and_storage(&runner, Some(&storage));

    assert!(response.ok);
    assert_eq!(storage.runtime_snapshot_ids().unwrap().len(), 1);

    let latest_run = storage
        .latest_adapter_run()
        .unwrap()
        .expect("adapter run should persist");
    assert_eq!(latest_run.status, "ok");
    assert_eq!(latest_run.agent_count, 8);
}

#[test]
fn runtime_snapshot_command_bounds_adapter_invocation_time() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let scenario_path = temp_dir.path().join("scenario.json");
    write_timeout_scenario(&scenario_path);

    let runner = fake_runner_with_timeout(temp_dir.path(), &scenario_path, 50);
    let response = refresh_runtime_snapshot_with_runner(&runner);

    assert!(!response.ok);
    assert!(response.data.is_none());
    assert_eq!(
        response
            .error
            .as_ref()
            .expect("timeout should include error")
            .code,
        RuntimeErrorCode::AdapterUnavailable
    );
}

#[test]
fn runtime_snapshot_command_rejects_invalid_output_even_when_adapter_exits_zero() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let scenario_path = temp_dir.path().join("scenario.json");
    let invalid_snapshot_path = write_invalid_adapter_snapshot(temp_dir.path());
    write_scenario(
        &scenario_path,
        0,
        "ok",
        "",
        "adapter claimed success with invalid output",
        Some(&invalid_snapshot_path),
    );

    let runner = fake_runner(temp_dir.path(), &scenario_path);
    let response = refresh_runtime_snapshot_with_runner(&runner);

    assert!(!response.ok);
    assert!(response.data.is_none());
    assert_eq!(
        response
            .error
            .as_ref()
            .expect("invalid output should include error")
            .code,
        RuntimeErrorCode::AdapterValidationFailed
    );
}

#[test]
fn runtime_snapshot_command_maps_validation_failure_and_returns_last_valid_snapshot() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let scenario_path = temp_dir.path().join("scenario.json");
    let adapter_snapshot_path = write_adapter_snapshot(temp_dir.path());
    let runner = fake_runner(temp_dir.path(), &scenario_path);

    write_scenario(
        &scenario_path,
        0,
        "ok",
        "",
        "generated valid Runtime Snapshot",
        Some(&adapter_snapshot_path),
    );
    let first_response = refresh_runtime_snapshot_with_runner(&runner);
    assert!(first_response.ok);

    write_scenario(
        &scenario_path,
        20,
        "AdapterValidationFailed",
        "AdapterValidationFailed",
        "Runtime Snapshot validation failed with 1 error(s).",
        None,
    );
    let failed_response = refresh_runtime_snapshot_with_runner(&runner);

    assert!(!failed_response.ok);
    assert_eq!(
        failed_response
            .error
            .as_ref()
            .expect("failure should include error")
            .code,
        RuntimeErrorCode::AdapterValidationFailed
    );
    assert!(
        failed_response.data.is_some(),
        "last valid snapshot should be returned"
    );

    let cached_response = get_runtime_snapshot_with_runner(&runner);
    assert!(cached_response.ok);
    assert!(cached_response.data.is_some());
}

#[test]
fn runtime_snapshot_command_returns_degraded_snapshot_with_typed_error() {
    let temp_dir = tempfile::tempdir().expect("temp dir should be available");
    let scenario_path = temp_dir.path().join("scenario.json");
    let adapter_snapshot_path = write_adapter_snapshot(temp_dir.path());
    write_scenario(
        &scenario_path,
        10,
        "SourceDegraded",
        "",
        "generated valid Runtime Snapshot with degraded source",
        Some(&adapter_snapshot_path),
    );

    let runner = fake_runner(temp_dir.path(), &scenario_path);
    let response = refresh_runtime_snapshot_with_runner(&runner);

    assert!(!response.ok);
    assert!(response.data.is_some());
    assert_eq!(
        response
            .error
            .as_ref()
            .expect("degraded response should include error")
            .code,
        RuntimeErrorCode::SourceDegraded
    );
}
