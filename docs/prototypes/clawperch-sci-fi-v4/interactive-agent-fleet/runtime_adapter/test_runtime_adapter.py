from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ADAPTER_ROOT = Path(__file__).resolve().parent
GENERATED = ROOT / "agent_runtime_state.json"
PROJECT_ROOT = ROOT.parents[3]

sys.path.insert(0, str(ADAPTER_ROOT))

from generate_runtime_state import build_runtime_snapshot, load_sources, write_runtime_snapshot  # noqa: E402


REQUIRED_STATUSES = {"blocked", "failed", "running", "recovering", "idle", "offline"}
FORBIDDEN_OUTPUT_MARKERS = ["rawPrompt", "example-redacted-token", "fullCommand", "secret=", "api_key", "完整 shell command"]


def assert_true(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def load_generated() -> dict:
    return json.loads(GENERATED.read_text(encoding="utf-8"))


def test_adapter_builds_v2_snapshot() -> None:
    payload = build_runtime_snapshot(load_sources())
    assert_true(payload["schemaVersion"] == "clawperch.agent-runtime-state.v2", "schema version should remain V2")
    assert_true({item["status"] for item in payload["statusDefinitions"]} == REQUIRED_STATUSES, "status definitions should remain complete")
    assert_true(len(payload["agents"]) == 8, "adapter should generate the 8-Agent edge fixture")
    assert_true({item["id"]: item["agentCount"] for item in payload["scenarioPresets"]} == {"six": 6, "twenty": 20, "fifty": 50, "edge": 8}, "scenario presets should remain stable")


def test_adapter_maps_sources_to_required_edges() -> None:
    payload = build_runtime_snapshot(load_sources())
    agents = {agent["id"]: agent for agent in payload["agents"]}
    events = payload["events"]
    tasks = payload["tasks"]
    assert_true(agents["scout"]["provider"] == "openclaw", "SCOUT should map from OpenClaw")
    assert_true(agents["codex-1"]["provider"] == "codex", "CODEX-1 should map from Codex")
    assert_true(agents["writer"]["provider"] == "codex", "WRITER should map from Codex")
    assert_true(agents["ops-1"]["provider"] == "local", "OPS-1 should map from local scanner")
    assert_true(any(task["id"] == "task-readme-update" and task["ownerAgentId"] == "writer" for task in tasks), "writer documentation task should be preserved")
    assert_true(agents["router"]["heartbeat"]["stale"], "ROUTER should surface stale heartbeat")
    assert_true(agents["ops-1"]["status"] == "offline" and agents["ops-1"]["heartbeat"]["offline"], "OPS-1 should surface offline edge")
    assert_true(any(event["type"] == "command" and event["severity"] == "error" for event in events), "command failure edge missing")
    assert_true(any(event["type"] == "log" and not event["evidence"] for event in events), "missing log evidence edge missing")
    assert_true(any(task["requiresApproval"] for task in tasks), "approval block edge missing")
    assert_true(payload["costSummary"]["thresholdState"] == "risk", "cost risk edge missing")


def test_adapter_removes_sensitive_source_values() -> None:
    sources = load_sources()
    sources["logs"]["privacyProbe"] = {
        "rawPrompt": "Summarize sensitive task context.",
        "secret": "example-redacted-token",
        "fullCommand": "python internal_tool.py --token example-redacted-token",
    }
    payload = build_runtime_snapshot(sources)
    text = json.dumps(payload, ensure_ascii=False)
    leaked = [marker for marker in FORBIDDEN_OUTPUT_MARKERS if marker in text]
    assert_true(not leaked, f"adapter output leaked sensitive markers: {leaked}")
    assert_true(payload["privacyMode"]["hideRawPrompt"], "raw prompts should be hidden")
    assert_true(payload["privacyMode"]["hideSecrets"], "secrets should be hidden")
    assert_true(payload["privacyMode"]["hideFullCommand"], "full commands should be hidden")


def test_generator_writes_stable_snapshot() -> None:
    payload = build_runtime_snapshot(load_sources())
    write_runtime_snapshot(payload, GENERATED)
    generated = load_generated()
    assert_true(generated == payload, "generated Runtime Snapshot should match adapter output")


def main() -> None:
    test_adapter_builds_v2_snapshot()
    test_adapter_maps_sources_to_required_edges()
    test_adapter_removes_sensitive_source_values()
    test_generator_writes_stable_snapshot()
    print("Runtime Adapter verification passed")


if __name__ == "__main__":
    main()
