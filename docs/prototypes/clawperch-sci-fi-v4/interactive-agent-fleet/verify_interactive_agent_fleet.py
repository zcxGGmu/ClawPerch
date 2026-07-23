from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"
CONTRACT = ROOT / "agent_runtime_state.json"
README = ROOT / "README.md"
ADAPTER = ROOT / "runtime_adapter"
ADAPTER_GENERATOR = ADAPTER / "generate_runtime_state.py"
ADAPTER_TEST = ADAPTER / "test_runtime_adapter.py"
ADAPTER_FIXTURES = ADAPTER / "fixtures"


REQUIRED_HTML_MARKERS = [
    "ClawPerch Agent Mission Control",
    "Runtime Snapshot",
    "刷新策略",
    "隐私模式",
    "Source Health",
    "心跳延迟",
    "日志证据缺失",
    "命令发送失败",
    "成本风险",
    "当前筛选未包含此 Agent",
    "data-testid=\"runtime-snapshot\"",
    "data-testid=\"source-health\"",
    "data-testid=\"privacy-mode\"",
    "data-testid=\"command-failure\"",
    "data-testid=\"filtered-detail-warning\"",
    "data-testid=\"agent-row\"",
    "data-scenario=\"six\"",
    "data-scenario=\"twenty\"",
    "data-scenario=\"fifty\"",
    "data-scenario=\"edge\"",
    "data-filter=\"offline\"",
    "row-status",
    "row-heartbeat",
    "expandedId",
    "aria-expanded=\"false\"",
    "renderRuntimeSnapshot",
    "renderSourceHealth",
    "renderDetail",
    "renderRows",
    "resetScenarioState",
]

REQUIRED_CONTRACT_STATUSES = {
    "blocked",
    "failed",
    "running",
    "recovering",
    "idle",
    "offline",
}

REQUIRED_ROOT_FIELDS = {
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
    "scenarioPresets",
    "interactionRules",
}

REQUIRED_AGENT_FIELDS = {
    "id",
    "name",
    "provider",
    "status",
    "statusReason",
    "currentTaskId",
    "heartbeat",
    "workspace",
    "capabilities",
    "runtime",
    "spend",
    "lastEventId",
    "allowedActionIds",
}

REQUIRED_TASK_FIELDS = {
    "id",
    "title",
    "state",
    "priority",
    "ownerAgentId",
    "queue",
    "phase",
    "blockedReason",
    "requiresApproval",
    "evidenceEventIds",
    "nextActionId",
}

REQUIRED_EVENT_FIELDS = {
    "id",
    "type",
    "severity",
    "timestamp",
    "actorId",
    "targetType",
    "targetId",
    "summary",
    "evidence",
}

REQUIRED_COMMAND_FIELDS = {
    "id",
    "label",
    "targetKind",
    "riskLevel",
    "requiresApproval",
    "expectedTransition",
    "rollbackActionId",
    "copy",
}


class ButtonCounter(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.buttons = 0
        self.inputs = 0
        self.aria_labels = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = dict(attrs)
        if tag == "button":
            self.buttons += 1
        if tag == "input":
            self.inputs += 1
        if "aria-label" in attr_map or "aria-labelledby" in attr_map:
            self.aria_labels += 1


def read_text(path: Path) -> str:
    if not path.exists():
        raise AssertionError(f"Missing expected file: {path.name}")
    return path.read_text(encoding="utf-8")


def assert_required_keys(name: str, payload: dict[str, Any], required: set[str]) -> None:
    missing = required - set(payload)
    if missing:
        raise AssertionError(f"{name} missing required keys: {sorted(missing)}")


def assert_boolean_flags(name: str, payload: dict[str, Any], keys: set[str]) -> None:
    for key in keys:
        if not isinstance(payload.get(key), bool):
            raise AssertionError(f"{name}.{key} should be a boolean")


def assert_html() -> None:
    html = read_text(INDEX)
    missing = [marker for marker in REQUIRED_HTML_MARKERS if marker not in html]
    if missing:
        raise AssertionError(f"index.html missing markers: {missing}")

    parser = ButtonCounter()
    parser.feed(html)
    if parser.buttons < 16:
        raise AssertionError("index.html should expose navigation, scenario, and filter buttons before runtime rendering")
    if parser.inputs < 2:
        raise AssertionError("index.html should include global command and Agent search inputs")
    if parser.aria_labels < 5:
        raise AssertionError("index.html should include accessible labels for major controls")


def assert_contract() -> None:
    payload = json.loads(read_text(CONTRACT))
    assert_required_keys("contract", payload, REQUIRED_ROOT_FIELDS)

    if payload.get("schemaVersion") != "clawperch.agent-runtime-state.v2":
        raise AssertionError("Unexpected schemaVersion")

    refresh = payload["refreshPolicy"]
    assert_required_keys(
        "refreshPolicy",
        refresh,
        {"mode", "intervalSeconds", "staleAfterSeconds", "offlineAfterSeconds"},
    )
    if refresh["staleAfterSeconds"] >= refresh["offlineAfterSeconds"]:
        raise AssertionError("staleAfterSeconds should be lower than offlineAfterSeconds")

    privacy = payload["privacyMode"]
    assert_boolean_flags("privacyMode", privacy, {"hideRawPrompt", "hideSecrets", "hideFullCommand"})
    if not all(privacy[key] for key in ("hideRawPrompt", "hideSecrets", "hideFullCommand")):
        raise AssertionError("Privacy mode should hide raw prompt, secrets, and full commands by default")

    source_health = payload["sourceHealth"]
    for key in ("openclaw", "codex", "localScanner", "logs"):
        if key not in source_health:
            raise AssertionError(f"sourceHealth missing {key}")

    statuses = {item["status"] for item in payload["statusDefinitions"]}
    if statuses != REQUIRED_CONTRACT_STATUSES:
        raise AssertionError(f"Unexpected statuses: {statuses}")

    for agent in payload["agents"]:
        assert_required_keys(f"agent {agent.get('id')}", agent, REQUIRED_AGENT_FIELDS)
        assert_required_keys(
            f"agent {agent.get('id')}.heartbeat",
            agent["heartbeat"],
            {"lastSeenAt", "secondsAgo", "stale", "offline"},
        )
        assert_required_keys(
            f"agent {agent.get('id')}.runtime",
            agent["runtime"],
            {"runtimeMinutes", "toolCalls", "successCalls", "failureCalls"},
        )
        assert_required_keys(
            f"agent {agent.get('id')}.spend",
            agent["spend"],
            {"tokens", "costUsd", "thresholdState"},
        )
        if agent["status"] in {"blocked", "failed", "offline"} and not agent["statusReason"]:
            raise AssertionError(f"agent {agent['id']} should explain {agent['status']} status")

    for task in payload["tasks"]:
        assert_required_keys(f"task {task.get('id')}", task, REQUIRED_TASK_FIELDS)

    for event in payload["events"]:
        assert_required_keys(f"event {event.get('id')}", event, REQUIRED_EVENT_FIELDS)

    for command in payload["commandTemplates"]:
        assert_required_keys(f"command {command.get('id')}", command, REQUIRED_COMMAND_FIELDS)

    scenarios = {item["id"]: item["agentCount"] for item in payload["scenarioPresets"]}
    if scenarios != {"six": 6, "twenty": 20, "fifty": 50, "edge": 8}:
        raise AssertionError(f"Unexpected scenario presets: {scenarios}")

    required_edge_signals = {
        "stale-heartbeat": any(agent["heartbeat"]["stale"] for agent in payload["agents"]),
        "offline-agent": any(agent["status"] == "offline" and agent["heartbeat"]["offline"] for agent in payload["agents"]),
        "command-failure": any(event["type"] == "command" and event["severity"] == "error" for event in payload["events"]),
        "missing-log-evidence": any(event["type"] == "log" and not event["evidence"] for event in payload["events"]),
        "cost-risk": payload["costSummary"].get("thresholdState") == "risk"
        or any(agent["spend"]["thresholdState"] == "risk" for agent in payload["agents"]),
        "approval-block": any(task["requiresApproval"] for task in payload["tasks"]),
    }
    missing_edges = [name for name, present in required_edge_signals.items() if not present]
    if missing_edges:
        raise AssertionError(f"Contract missing edge-case signals: {missing_edges}")

    text = json.dumps(payload, ensure_ascii=False).lower()
    forbidden = ["raw prompt:", "secret=", "api_key", "完整 shell command"]
    leaked = [marker for marker in forbidden if marker in text]
    if leaked:
        raise AssertionError(f"Contract contains privacy-sensitive examples: {leaked}")


def assert_readme() -> None:
    readme = read_text(README)
    markers = [
        "clawperch.agent-runtime-state.v2",
        "Runtime Snapshot",
        "Agent / Task / Event / Command",
        "V4.8 Runtime Adapter",
        "runtime_adapter/generate_runtime_state.py",
        "runtime_adapter/test_runtime_adapter.py",
        "adapter-generated",
        "心跳延迟",
        "命令发送失败",
        "日志证据缺失",
        "成本风险",
        "当前筛选未包含此 Agent",
        "verify_interactive_agent_fleet.py",
    ]
    for marker in markers:
        if marker not in readme:
            raise AssertionError(f"README.md missing marker: {marker}")


def assert_adapter() -> None:
    for path in (ADAPTER_GENERATOR, ADAPTER_TEST, ADAPTER_FIXTURES):
        if not path.exists():
            raise AssertionError(f"Missing runtime adapter artifact: {path.relative_to(ROOT)}")

    payload = json.loads(read_text(CONTRACT))
    if "adapter-generated" not in payload.get("purpose", ""):
        raise AssertionError("Runtime Snapshot should be adapter-generated in V4.8")

    generated_text = read_text(ADAPTER_GENERATOR)
    required_functions = [
        "def load_sources",
        "def build_runtime_snapshot",
        "def write_runtime_snapshot",
        "def build_governance_signals",
    ]
    missing = [marker for marker in required_functions if marker not in generated_text]
    if missing:
        raise AssertionError(f"generate_runtime_state.py missing functions: {missing}")


def main() -> None:
    assert_html()
    assert_contract()
    assert_adapter()
    assert_readme()
    print("Interactive Agent Fleet verification passed")


if __name__ == "__main__":
    main()
