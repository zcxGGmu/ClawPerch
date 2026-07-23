from __future__ import annotations

import json
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parent
INDEX = ROOT / "index.html"
CONTRACT = ROOT / "agent_runtime_state.json"
README = ROOT / "README.md"


REQUIRED_HTML_MARKERS = [
    "ClawPerch Agent Mission Control",
    "全局跳转",
    "任务管线",
    "活动流",
    "质量门禁",
    "data-testid=\"global-command\"",
    "data-testid=\"task-pipeline\"",
    "data-testid=\"activity-stream\"",
    "data-testid=\"governance-signals\"",
    "data-testid=\"agent-command-dock\"",
    "data-scenario=\"six\"",
    "data-scenario=\"twenty\"",
    "data-scenario=\"fifty\"",
    "data-filter=\"blocked\"",
    "data-testid=\"agent-row\"",
    "默认只显示单行横条",
    "row-status",
    "row-heartbeat",
    "expandedId",
    "aria-expanded=\"false\"",
    "aria-expanded",
    "keydown",
    "ArrowDown",
    "renderDetail",
    "renderTaskPipeline",
    "renderActivityStream",
    "renderGovernanceSignals",
    "resetScenarioState",
    "Wake",
    "Spawn",
    "Hide",
    "Sync Config",
]

REQUIRED_CONTRACT_STATUSES = {
    "blocked",
    "failed",
    "running",
    "recovering",
    "idle",
    "offline",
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
    if payload.get("schemaVersion") != "clawperch.agent-runtime-state.v1":
        raise AssertionError("Unexpected schemaVersion")

    statuses = {item["status"] for item in payload["statusDefinitions"]}
    if statuses != REQUIRED_CONTRACT_STATUSES:
        raise AssertionError(f"Unexpected statuses: {statuses}")

    scenarios = {item["id"]: item["agentCount"] for item in payload["scenarioPresets"]}
    if scenarios != {"six": 6, "twenty": 20, "fifty": 50}:
        raise AssertionError(f"Unexpected scenario presets: {scenarios}")

    surfaces = set(payload.get("controlPlaneSurfaces", []))
    expected_surfaces = {"globalCommand", "taskPipeline", "activityStream", "governanceSignals", "agentFleetRows", "agentCommandDock"}
    if surfaces != expected_surfaces:
        raise AssertionError(f"Unexpected controlPlaneSurfaces: {surfaces}")

    expected_collections = {
        "taskPipeline": 5,
        "activityEvents": 4,
        "governanceSignals": 3,
    }
    for key, minimum in expected_collections.items():
        if len(payload.get(key, [])) < minimum:
            raise AssertionError(f"Contract should include at least {minimum} {key} entries")

    if payload.get("missionCommands") != ["Wake", "Spawn", "Hide", "Sync Config"]:
        raise AssertionError("Contract should expose the expected missionCommands")

    if len(payload["exampleAgents"]) < 3:
        raise AssertionError("Contract should include representative exampleAgents")

    required_agent_fields = set(payload["agentShape"].keys())
    for agent in payload["exampleAgents"]:
        missing = required_agent_fields - set(agent.keys())
        if missing:
            raise AssertionError(f"Example agent {agent.get('id')} missing fields: {missing}")


def assert_readme() -> None:
    readme = read_text(README)
    for marker in ["6 / 20 / 50 Agents", "默认 Agent 条目是单行横条", "点击 Agent 横条", "任务管线", "活动流", "质量门禁", "verify_interactive_agent_fleet.py"]:
        if marker not in readme:
            raise AssertionError(f"README.md missing marker: {marker}")


def main() -> None:
    assert_html()
    assert_contract()
    assert_readme()
    print("Interactive Agent Fleet verification passed")


if __name__ == "__main__":
    main()
