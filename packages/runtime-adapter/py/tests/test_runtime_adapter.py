from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any

import pytest


REPO_ROOT = Path(__file__).resolve().parents[4]
PACKAGE_ROOT = REPO_ROOT / "packages" / "runtime-adapter"
PY_ROOT = PACKAGE_ROOT / "py"
FIXTURES = PACKAGE_ROOT / "fixtures"
SOURCE_CONFIG = FIXTURES / "source-config.fixture.json"
FORBIDDEN_MARKERS = [
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "SECRET_VALUE_SHOULD_NOT_LEAK",
    "API_KEY_SHOULD_NOT_LEAK",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    "example-redacted-token",
    "secret=",
    "api_key",
]


def run_adapter(
    tmp_path: Path,
    config_path: Path,
    *extra_args: str,
    mode: str = "fixture",
) -> subprocess.CompletedProcess[str]:
    output_path = tmp_path / "runtime-snapshot.json"
    env = os.environ.copy()
    env["PYTHONPATH"] = str(PY_ROOT)
    return subprocess.run(
        [
            sys.executable,
            "-m",
            "clawperch_adapter.cli",
            "generate",
            "--sources",
            str(config_path),
            "--output",
            str(output_path),
            "--mode",
            mode,
            "--privacy",
            "strict",
            *extra_args,
        ],
        cwd=REPO_ROOT,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )


def load_output(tmp_path: Path) -> dict[str, Any]:
    return json.loads((tmp_path / "runtime-snapshot.json").read_text(encoding="utf-8"))


def assert_runtime_snapshot_contract(snapshot: dict[str, Any], expected_mode: str = "fixture") -> None:
    assert snapshot["schemaVersion"] == "clawperch.agent-runtime-state.v2"
    assert snapshot["mode"] == expected_mode
    assert snapshot["privacyMode"] == {
        "hideRawPrompt": True,
        "hideSecrets": True,
        "hideFullCommand": True,
        "visibleEvidence": "summaries-only",
    }
    assert set(snapshot["sourceHealth"]) == {"openclaw", "codex", "localScanner", "logs"}
    assert snapshot["agents"]
    assert snapshot["tasks"]
    assert snapshot["events"]
    assert snapshot["commandTemplates"]
    assert {item["status"] for item in snapshot["statusDefinitions"]} == {
        "blocked",
        "failed",
        "running",
        "recovering",
        "offline",
        "idle",
    }
    assert all(command["riskLevel"] in {"safe", "guarded", "dangerous"} for command in snapshot["commandTemplates"])
    assert not any(
        command["riskLevel"] == "dangerous" and command.get("executable")
        for command in snapshot["commandTemplates"]
    )


def assert_sanitized_text(*parts: str) -> None:
    text = "\n".join(parts)
    leaked = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    assert not leaked, f"adapter leaked forbidden markers: {leaked}"


def read_config() -> dict[str, Any]:
    return json.loads(SOURCE_CONFIG.read_text(encoding="utf-8"))


def write_config(tmp_path: Path, config: dict[str, Any]) -> Path:
    for provider in config.get("providers", {}).values():
        provider_path = provider.get("path")
        if isinstance(provider_path, str) and not Path(provider_path).is_absolute():
            provider["path"] = str(FIXTURES / provider_path)
    path = tmp_path / "source-config.json"
    path.write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return path


def write_openclaw_state(root: Path, payload: dict[str, Any] | None = None) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    state = payload or json.loads((FIXTURES / "openclaw_agents.json").read_text(encoding="utf-8"))
    state_path = root / "agents.json"
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return state_path


def write_codex_sessions(root: Path, payload: dict[str, Any] | None = None) -> Path:
    root.mkdir(parents=True, exist_ok=True)
    state = payload or json.loads((FIXTURES / "codex_sessions.json").read_text(encoding="utf-8"))
    state_path = root / "sessions.json"
    state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return state_path


def write_local_scanner_workspace(root: Path) -> Path:
    (root / "src").mkdir(parents=True, exist_ok=True)
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "node_modules" / "ignored").mkdir(parents=True, exist_ok=True)
    (root / "target").mkdir(parents=True, exist_ok=True)
    (root / "README.md").write_text("LOCAL_SCANNER_BODY_SHOULD_NOT_APPEAR\n", encoding="utf-8")
    (root / "src" / "main.ts").write_text("export const app = 'clawperch';\n", encoding="utf-8")
    (root / "docs" / "notes.md").write_text("metadata notes only\n", encoding="utf-8")
    (root / "node_modules" / "ignored" / "package.js").write_text("ignored();\n", encoding="utf-8")
    (root / "target" / "debug.log").write_text("ignored target output\n", encoding="utf-8")
    (root / ".env.local").write_text("ignored dotenv value\n", encoding="utf-8")
    (root / "local-secret.txt").write_text("ignored secret path\n", encoding="utf-8")
    return root


def local_readonly_openclaw_config(root_path: str, *, openclaw_enabled: bool = True) -> dict[str, Any]:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    config["providers"]["openclaw"] = {
        "enabled": openclaw_enabled,
        "kind": "openclaw-local-state",
        "rootPath": root_path,
        "timeoutMs": 1500,
    }
    config["providers"]["codex"] = {
        "enabled": False,
        "kind": "codex-session-index",
        "sessionRoots": [],
        "timeoutMs": 1500,
    }
    config["providers"]["localScanner"] = {
        "enabled": False,
        "kind": "local-scanner-readonly",
        "allowlistedRoots": [],
        "maxDepth": 4,
        "maxFiles": 500,
        "includeGlobs": ["**/*"],
        "excludeGlobs": [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
        "timeoutMs": 1500,
    }
    config["providers"]["logs"] = {
        "enabled": True,
        "kind": "logs-fixture",
        "path": "logs_source.json",
        "timeoutMs": 1000,
    }
    return config


def local_readonly_codex_config(session_root: str, *, codex_enabled: bool = True) -> dict[str, Any]:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    config["providers"]["openclaw"] = {
        "enabled": False,
        "kind": "openclaw-local-state",
        "rootPath": "",
        "timeoutMs": 1500,
    }
    config["providers"]["codex"] = {
        "enabled": codex_enabled,
        "kind": "codex-session-index",
        "sessionRoots": [session_root] if session_root else [],
        "timeoutMs": 1500,
    }
    config["providers"]["localScanner"] = {
        "enabled": False,
        "kind": "local-scanner-readonly",
        "allowlistedRoots": [],
        "maxDepth": 4,
        "maxFiles": 500,
        "includeGlobs": ["**/*"],
        "excludeGlobs": [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
        "timeoutMs": 1500,
    }
    config["providers"]["logs"] = {
        "enabled": True,
        "kind": "logs-fixture",
        "path": "logs_source.json",
        "timeoutMs": 1000,
    }
    return config


def local_readonly_local_scanner_config(
    root_path: str,
    *,
    max_depth: int = 4,
    max_files: int = 500,
    local_scanner_enabled: bool = True,
) -> dict[str, Any]:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    config["providers"]["openclaw"] = {
        "enabled": True,
        "kind": "openclaw-fixture",
        "path": "openclaw_agents.json",
        "timeoutMs": 1500,
    }
    config["providers"]["codex"] = {
        "enabled": False,
        "kind": "codex-session-index",
        "sessionRoots": [],
        "timeoutMs": 1500,
    }
    config["providers"]["localScanner"] = {
        "enabled": local_scanner_enabled,
        "kind": "local-scanner-readonly",
        "allowlistedRoots": [root_path] if root_path else [],
        "maxDepth": max_depth,
        "maxFiles": max_files,
        "includeGlobs": ["**/*"],
        "excludeGlobs": [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
        "timeoutMs": 1500,
    }
    config["providers"]["logs"] = {
        "enabled": True,
        "kind": "logs-fixture",
        "path": "logs_source.json",
        "timeoutMs": 1000,
    }
    return config


def test_fixture_sources_generate_schema_valid_runtime_snapshot(tmp_path: Path) -> None:
    result = run_adapter(tmp_path, SOURCE_CONFIG)

    assert result.returncode == 0, result.stderr
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot)
    assert len(snapshot["agents"]) == 8
    assert {preset["id"]: preset["agentCount"] for preset in snapshot["scenarioPresets"]} == {
        "six": 6,
        "twenty": 20,
        "fifty": 50,
        "edge": 8,
    }
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_degraded_source_returns_exit_10_with_valid_snapshot(tmp_path: Path) -> None:
    config = read_config()
    config["providers"]["codex"]["simulate"] = "degraded"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path)

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot)
    assert snapshot["sourceHealth"]["codex"]["state"] == "degraded"
    assert "degraded" in result.stdout
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_source_timeout_returns_exit_10_with_valid_snapshot(tmp_path: Path) -> None:
    config = read_config()
    config["providers"]["openclaw"]["simulate"] = "timeout"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path)

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot)
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "degraded"
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_missing_privacy_mode_returns_exit_20(tmp_path: Path) -> None:
    config = read_config()
    config["omitPrivacyModeForTest"] = True
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path)

    assert result.returncode == 20
    assert "AdapterValidationFailed" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


@pytest.mark.parametrize("provider_name,fixture_name", [
    ("openclaw", "openclaw_agents.json"),
    ("codex", "codex_sessions.json"),
    ("localScanner", "local_scanner.json"),
    ("logs", "logs_source.json"),
])
def test_privacy_probe_fields_return_exit_30(
    tmp_path: Path,
    provider_name: str,
    fixture_name: str,
) -> None:
    source_copy = tmp_path / fixture_name
    payload = json.loads((FIXTURES / fixture_name).read_text(encoding="utf-8"))
    payload["privacyProbe"] = {
        "rawPrompt": "RAW_PROMPT_SHOULD_NOT_LEAK",
        "secret": "SECRET_VALUE_SHOULD_NOT_LEAK",
        "apiKey": "API_KEY_SHOULD_NOT_LEAK",
        "fullCommand": "FULL_COMMAND_SHOULD_NOT_LEAK",
        "fullLogBody": "FULL_LOG_BODY_SHOULD_NOT_LEAK",
        "fileContent": "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    }
    source_copy.write_text(json.dumps(payload, ensure_ascii=False), encoding="utf-8")

    config = read_config()
    for provider in config["providers"].values():
        provider["path"] = str(FIXTURES / provider["path"])
    config["providers"][provider_name]["path"] = str(source_copy)
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path)

    assert result.returncode == 30
    assert "PrivacyBlocked" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_invalid_source_config_returns_exit_40(tmp_path: Path) -> None:
    config_path = write_config(tmp_path, {"providers": {"openclaw": {"enabled": True}}})

    result = run_adapter(tmp_path, config_path)

    assert result.returncode == 40
    assert "SourceConfigInvalid" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_unexpected_provider_error_returns_exit_50_with_sanitized_summary(tmp_path: Path) -> None:
    config = read_config()
    config["providers"]["logs"]["simulate"] = "unexpected-error"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path)

    assert result.returncode == 50
    assert "AdapterUnavailable" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


@pytest.mark.parametrize(
    "provider_name,field_name,marker",
    [
        ("openclaw", "rootPath", "RAW_PROMPT_SHOULD_NOT_LEAK"),
        ("codex", "sessionRoots", "FULL_COMMAND_SHOULD_NOT_LEAK"),
        ("localScanner", "allowlistedRoots", "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK"),
        ("logs", "allowlistedRoots", "FULL_LOG_BODY_SHOULD_NOT_LEAK"),
    ],
)
def test_source_config_v1_privacy_markers_return_exit_30(
    tmp_path: Path,
    provider_name: str,
    field_name: str,
    marker: str,
) -> None:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    for provider in config["providers"].values():
        provider["path"] = str(FIXTURES / provider["path"])
    config["providers"][provider_name]["kind"] = {
        "openclaw": "openclaw-local-state",
        "codex": "codex-session-index",
        "localScanner": "local-scanner-readonly",
        "logs": "sanitized-evidence-log",
    }[provider_name]
    if field_name in {"sessionRoots", "allowlistedRoots"}:
        config["providers"][provider_name][field_name] = [f"/tmp/{marker}"]
    else:
        config["providers"][provider_name][field_name] = f"/tmp/{marker}"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 30
    assert "PrivacyBlocked" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_disabled_codex_reports_unknown_without_codex_payload(tmp_path: Path) -> None:
    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "local-readonly"
    config["privacy"] = "strict"
    for provider in config["providers"].values():
        provider["path"] = str(FIXTURES / provider["path"])
    config["providers"]["codex"]["enabled"] = False
    config["providers"]["openclaw"]["kind"] = "openclaw-fixture"
    config["providers"]["localScanner"]["kind"] = "local-scanner-fixture"
    config["providers"]["logs"]["kind"] = "logs-fixture"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["codex"]["state"] == "unknown"
    assert all(agent["provider"] != "codex" for agent in snapshot["agents"])


def test_fixture_generation_ignores_saved_real_source_config_shape(tmp_path: Path) -> None:
    fixture_result = run_adapter(tmp_path, SOURCE_CONFIG)
    assert fixture_result.returncode == 0
    fixture_snapshot = load_output(tmp_path)

    config = read_config()
    config["schemaVersion"] = "clawperch.source-config.v1"
    config["mode"] = "fixture"
    config["privacy"] = "strict"
    config_path = write_config(tmp_path, config)
    second_dir = tmp_path / "second"
    second_dir.mkdir()

    second_result = run_adapter(second_dir, config_path)

    assert second_result.returncode == 0
    assert load_output(second_dir) == fixture_snapshot


def test_local_readonly_openclaw_provider_maps_allowlisted_state_to_snapshot(tmp_path: Path) -> None:
    openclaw_root = tmp_path / "openclaw-state"
    write_openclaw_state(openclaw_root)
    config_path = write_config(tmp_path, local_readonly_openclaw_config(str(openclaw_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "healthy"
    assert {agent["provider"] for agent in snapshot["agents"]} == {"openclaw"}
    assert any(task["ownerAgentId"] == "scout" for task in snapshot["tasks"])
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_local_readonly_disabled_openclaw_reports_unknown_without_payload(tmp_path: Path) -> None:
    config = local_readonly_openclaw_config("", openclaw_enabled=False)
    config["providers"]["codex"] = {
        "enabled": True,
        "kind": "codex-fixture",
        "path": "codex_sessions.json",
        "timeoutMs": 1500,
    }
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "unknown"
    assert all(agent["provider"] != "openclaw" for agent in snapshot["agents"])


def test_local_readonly_openclaw_relative_root_is_resolved_against_config_dir(tmp_path: Path) -> None:
    write_openclaw_state(tmp_path / "openclaw-state")
    config_path = write_config(tmp_path, local_readonly_openclaw_config("openclaw-state"))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "healthy"


def test_local_readonly_openclaw_relative_root_escape_returns_exit_40(tmp_path: Path) -> None:
    outside_root = tmp_path.parent / "outside-openclaw-state"
    write_openclaw_state(outside_root)
    config_path = write_config(tmp_path, local_readonly_openclaw_config("../outside-openclaw-state"))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 40
    assert "SourceConfigInvalid" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_openclaw_privacy_probe_returns_exit_30(tmp_path: Path) -> None:
    payload = json.loads((FIXTURES / "openclaw_agents.json").read_text(encoding="utf-8"))
    payload["privacyProbe"] = {
        "rawPrompt": "RAW_PROMPT_SHOULD_NOT_LEAK",
        "toolInvocation": "FULL_COMMAND_SHOULD_NOT_LEAK",
        "token": "SECRET_VALUE_SHOULD_NOT_LEAK",
    }
    openclaw_root = tmp_path / "openclaw-state"
    write_openclaw_state(openclaw_root, payload)
    config_path = write_config(tmp_path, local_readonly_openclaw_config(str(openclaw_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 30
    assert "PrivacyBlocked" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_openclaw_timeout_degrades_source_health(tmp_path: Path) -> None:
    openclaw_root = tmp_path / "openclaw-state"
    write_openclaw_state(openclaw_root)
    config = local_readonly_openclaw_config(str(openclaw_root))
    config["providers"]["openclaw"]["simulate"] = "timeout"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "degraded"
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_openclaw_local_readonly_does_not_change_fixture_generation(tmp_path: Path) -> None:
    before_dir = tmp_path / "before"
    before_dir.mkdir()
    before_result = run_adapter(before_dir, SOURCE_CONFIG)
    assert before_result.returncode == 0
    fixture_snapshot = load_output(before_dir)

    openclaw_root = tmp_path / "openclaw-state"
    write_openclaw_state(openclaw_root)
    real_config_path = write_config(tmp_path, local_readonly_openclaw_config(str(openclaw_root)))
    real_dir = tmp_path / "real"
    real_dir.mkdir()
    real_result = run_adapter(real_dir, real_config_path, mode="local-readonly")
    assert real_result.returncode == 0, real_result.stdout

    after_dir = tmp_path / "after"
    after_dir.mkdir()
    after_result = run_adapter(after_dir, SOURCE_CONFIG)
    assert after_result.returncode == 0
    assert load_output(after_dir) == fixture_snapshot


def test_local_readonly_codex_provider_maps_session_index_to_snapshot(tmp_path: Path) -> None:
    codex_root = tmp_path / "codex-sessions"
    write_codex_sessions(codex_root)
    config_path = write_config(tmp_path, local_readonly_codex_config(str(codex_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["codex"]["state"] == "healthy"
    assert {agent["provider"] for agent in snapshot["agents"]} == {"codex"}
    assert any(agent["id"] == "codex-1" for agent in snapshot["agents"])
    assert any(task["ownerAgentId"] == "codex-1" for task in snapshot["tasks"])
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_local_readonly_codex_relative_session_root_is_resolved_against_config_dir(tmp_path: Path) -> None:
    write_codex_sessions(tmp_path / "codex-sessions")
    config_path = write_config(tmp_path, local_readonly_codex_config("codex-sessions"))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["codex"]["state"] == "healthy"


def test_local_readonly_codex_relative_session_root_escape_returns_exit_40(tmp_path: Path) -> None:
    outside_root = tmp_path.parent / "outside-codex-sessions"
    write_codex_sessions(outside_root)
    config_path = write_config(tmp_path, local_readonly_codex_config("../outside-codex-sessions"))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 40
    assert "SourceConfigInvalid" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_codex_privacy_probe_returns_exit_30(tmp_path: Path) -> None:
    payload = json.loads((FIXTURES / "codex_sessions.json").read_text(encoding="utf-8"))
    payload["privacyProbe"] = {
        "sessionTranscript": "RAW_PROMPT_SHOULD_NOT_LEAK",
        "toolInput": "FULL_COMMAND_SHOULD_NOT_LEAK",
        "terminalSnippet": "FULL_LOG_BODY_SHOULD_NOT_LEAK",
        "modelPrompt": "SECRET_VALUE_SHOULD_NOT_LEAK",
    }
    codex_root = tmp_path / "codex-sessions"
    write_codex_sessions(codex_root, payload)
    config_path = write_config(tmp_path, local_readonly_codex_config(str(codex_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 30
    assert "PrivacyBlocked" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_codex_timeout_degrades_source_health(tmp_path: Path) -> None:
    codex_root = tmp_path / "codex-sessions"
    write_codex_sessions(codex_root)
    config = local_readonly_codex_config(str(codex_root))
    config["providers"]["codex"]["simulate"] = "timeout"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["codex"]["state"] == "degraded"
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_codex_local_readonly_failure_does_not_break_openclaw_payload(tmp_path: Path) -> None:
    openclaw_root = tmp_path / "openclaw-state"
    codex_root = tmp_path / "codex-sessions"
    write_openclaw_state(openclaw_root)
    write_codex_sessions(codex_root)
    config = local_readonly_openclaw_config(str(openclaw_root))
    config["providers"]["codex"] = {
        "enabled": True,
        "kind": "codex-session-index",
        "sessionRoots": [str(codex_root)],
        "timeoutMs": 1500,
        "simulate": "timeout",
    }
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "healthy"
    assert snapshot["sourceHealth"]["codex"]["state"] == "degraded"
    assert {"openclaw", "codex"}.issubset({agent["provider"] for agent in snapshot["agents"]})
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_codex_local_readonly_does_not_change_fixture_generation(tmp_path: Path) -> None:
    before_dir = tmp_path / "before"
    before_dir.mkdir()
    before_result = run_adapter(before_dir, SOURCE_CONFIG)
    assert before_result.returncode == 0
    fixture_snapshot = load_output(before_dir)

    codex_root = tmp_path / "codex-sessions"
    write_codex_sessions(codex_root)
    real_config_path = write_config(tmp_path, local_readonly_codex_config(str(codex_root)))
    real_dir = tmp_path / "real"
    real_dir.mkdir()
    real_result = run_adapter(real_dir, real_config_path, mode="local-readonly")
    assert real_result.returncode == 0, real_result.stdout

    after_dir = tmp_path / "after"
    after_dir.mkdir()
    after_result = run_adapter(after_dir, SOURCE_CONFIG)
    assert after_result.returncode == 0
    assert load_output(after_dir) == fixture_snapshot


def test_local_readonly_local_scanner_reads_allowlisted_root_metadata_without_file_bodies(tmp_path: Path) -> None:
    scanner_root = write_local_scanner_workspace(tmp_path / "workspace")
    config_path = write_config(tmp_path, local_readonly_local_scanner_config(str(scanner_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 0, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    health = snapshot["sourceHealth"]["localScanner"]
    assert health["state"] == "healthy"
    assert health["label"] == "Local Scanner Read-Only Source"
    assert "files=3" in health["reason"]
    assert "extensions=.md:2,.ts:1" in health["reason"]
    assert all(agent["provider"] != "local" for agent in snapshot["agents"])
    snapshot_text = json.dumps(snapshot, ensure_ascii=False)
    assert "LOCAL_SCANNER_BODY_SHOULD_NOT_APPEAR" not in snapshot_text
    assert "ignored dotenv value" not in snapshot_text
    assert_sanitized_text(result.stdout, result.stderr, snapshot_text)


def test_local_readonly_local_scanner_relative_root_escape_returns_exit_40(tmp_path: Path) -> None:
    outside_root = write_local_scanner_workspace(tmp_path.parent / f"{tmp_path.name}-outside-scanner")
    assert outside_root.exists()
    config_path = write_config(tmp_path, local_readonly_local_scanner_config(f"../{outside_root.name}"))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 40
    assert "SourceConfigInvalid" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_local_scanner_symlink_root_returns_exit_40(tmp_path: Path) -> None:
    outside_root = write_local_scanner_workspace(tmp_path / "outside-scanner")
    symlink_root = tmp_path / "scanner-link"
    symlink_root.symlink_to(outside_root, target_is_directory=True)
    config_path = write_config(tmp_path, local_readonly_local_scanner_config(str(symlink_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 40
    assert "SourceConfigInvalid" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_local_scanner_max_files_budget_degrades_source_health(tmp_path: Path) -> None:
    scanner_root = write_local_scanner_workspace(tmp_path / "workspace")
    config_path = write_config(tmp_path, local_readonly_local_scanner_config(str(scanner_root), max_files=2))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    health = snapshot["sourceHealth"]["localScanner"]
    assert health["state"] == "degraded"
    assert "maxFiles=2" in health["reason"]
    assert "files=2" in health["reason"]
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_local_readonly_local_scanner_privacy_probe_returns_exit_30(tmp_path: Path) -> None:
    scanner_root = write_local_scanner_workspace(tmp_path / "workspace")
    (scanner_root / "docs" / "probe.md").write_text(
        "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK\n",
        encoding="utf-8",
    )
    config_path = write_config(tmp_path, local_readonly_local_scanner_config(str(scanner_root)))

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 30
    assert "PrivacyBlocked" in result.stdout
    assert not (tmp_path / "runtime-snapshot.json").exists()
    assert_sanitized_text(result.stdout, result.stderr)


def test_local_readonly_local_scanner_timeout_degrades_source_health(tmp_path: Path) -> None:
    scanner_root = write_local_scanner_workspace(tmp_path / "workspace")
    config = local_readonly_local_scanner_config(str(scanner_root))
    config["providers"]["localScanner"]["simulate"] = "timeout"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["localScanner"]["state"] == "degraded"
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))


def test_local_scanner_local_readonly_does_not_change_fixture_generation(tmp_path: Path) -> None:
    before_dir = tmp_path / "before"
    before_dir.mkdir()
    before_result = run_adapter(before_dir, SOURCE_CONFIG)
    assert before_result.returncode == 0
    fixture_snapshot = load_output(before_dir)

    scanner_root = write_local_scanner_workspace(tmp_path / "workspace")
    real_config_path = write_config(tmp_path, local_readonly_local_scanner_config(str(scanner_root)))
    real_dir = tmp_path / "real"
    real_dir.mkdir()
    real_result = run_adapter(real_dir, real_config_path, mode="local-readonly")
    assert real_result.returncode == 0, real_result.stdout

    after_dir = tmp_path / "after"
    after_dir.mkdir()
    after_result = run_adapter(after_dir, SOURCE_CONFIG)
    assert after_result.returncode == 0
    assert load_output(after_dir) == fixture_snapshot


def test_local_scanner_failure_does_not_break_openclaw_or_codex_payload(tmp_path: Path) -> None:
    openclaw_root = tmp_path / "openclaw-state"
    codex_root = tmp_path / "codex-sessions"
    scanner_root = write_local_scanner_workspace(tmp_path / "workspace")
    write_openclaw_state(openclaw_root)
    write_codex_sessions(codex_root)
    config = local_readonly_local_scanner_config(str(scanner_root))
    config["providers"]["openclaw"] = {
        "enabled": True,
        "kind": "openclaw-local-state",
        "rootPath": str(openclaw_root),
        "timeoutMs": 1500,
    }
    config["providers"]["codex"] = {
        "enabled": True,
        "kind": "codex-session-index",
        "sessionRoots": [str(codex_root)],
        "timeoutMs": 1500,
    }
    config["providers"]["localScanner"]["simulate"] = "timeout"
    config_path = write_config(tmp_path, config)

    result = run_adapter(tmp_path, config_path, mode="local-readonly")

    assert result.returncode == 10, result.stdout
    snapshot = load_output(tmp_path)
    assert_runtime_snapshot_contract(snapshot, expected_mode="local-readonly")
    assert snapshot["sourceHealth"]["openclaw"]["state"] == "healthy"
    assert snapshot["sourceHealth"]["codex"]["state"] == "healthy"
    assert snapshot["sourceHealth"]["localScanner"]["state"] == "degraded"
    assert {"openclaw", "codex"}.issubset({agent["provider"] for agent in snapshot["agents"]})
    assert all(agent["provider"] != "local" for agent in snapshot["agents"])
    assert_sanitized_text(result.stdout, result.stderr, json.dumps(snapshot, ensure_ascii=False))
