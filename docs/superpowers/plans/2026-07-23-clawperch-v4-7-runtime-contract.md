# ClawPerch V4.7 Runtime Contract Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Upgrade the ClawPerch interactive Agent Fleet prototype from a display-oriented mock into a verifiable V2 runtime contract with explicit Agent, Task, Event, Command, Cost, Governance, refresh, privacy, and edge-case states.

**Architecture:** Keep V4.7 inside the existing static prototype directory. First strengthen `verify_interactive_agent_fleet.py` so the current V1 contract fails against V2 requirements, then update `agent_runtime_state.json`, adapt `index.html` rendering to V2, and document the new contract and edge-case matrix. Do not connect real OpenClaw or Codex runtime sources in this phase.

**Tech Stack:** Python 3 stdlib, static HTML/CSS/JavaScript, JSON, existing SVG/PNG V4 verifier, shell-based syntax checks.

---

## File Structure

- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
  - Assert V2 contract root fields, nested Agent / Task / Event / Command / Cost / Governance shapes, edge-case fixtures, privacy markers, and required HTML markers.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`
  - Replace the V1 display mock with `clawperch.agent-runtime-state.v2`, preserving the 6 / 20 / 50 scenario concept while adding edge-case entities.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html`
  - Render V2 fields, source health, refresh and privacy status, command failure, missing logs, cost risk, stale heartbeat, offline Agent, and filtered-detail warning states.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`
  - Document V4.7 contract boundaries, entity relationships, edge-case matrix, and verification command.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/README.md`
  - Add a V4.7 note to the main V4 prototype documentation.
- Modify: `tasks/todo.md`
  - Track implementation progress and final review notes for V4.7.

## Task 1: Strengthen the Interactive Verifier First

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
- Modify: `tasks/todo.md`

- [ ] **Step 1: Add V4.7 progress tracking**

In `tasks/todo.md`, under `# ClawPerch V4.7 Runtime Contract & Edge Cases` `## Plan`, mark `Create the V4.7 implementation plan after spec approval.` as complete when this plan has already been committed. Add these implementation items below the existing plan list:

```markdown
- [ ] Strengthen the interactive verifier so the current V1 mock fails against V4.7 contract requirements.
- [ ] Upgrade `agent_runtime_state.json` to `clawperch.agent-runtime-state.v2`.
- [ ] Update the interactive prototype to render V2 runtime fields and edge-case UI states.
- [ ] Update V4.7 documentation and run final verification.
```

- [ ] **Step 2: Replace the verifier constants**

In `verify_interactive_agent_fleet.py`, set:

```python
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
```

- [ ] **Step 3: Add shape assertion helpers**

Add these helpers below `read_text`:

```python
def assert_required_keys(name: str, payload: dict, required: set[str]) -> None:
    missing = required - set(payload)
    if missing:
        raise AssertionError(f"{name} missing required keys: {sorted(missing)}")


def assert_boolean_flags(name: str, payload: dict, keys: set[str]) -> None:
    for key in keys:
        if not isinstance(payload.get(key), bool):
            raise AssertionError(f"{name}.{key} should be a boolean")
```

- [ ] **Step 4: Replace `assert_contract` with V2 checks**

Replace the existing `assert_contract` body with:

```python
def assert_contract() -> None:
    payload = json.loads(read_text(CONTRACT))
    assert_required_keys("contract", payload, REQUIRED_ROOT_FIELDS)

    if payload.get("schemaVersion") != "clawperch.agent-runtime-state.v2":
        raise AssertionError("Unexpected schemaVersion")

    refresh = payload["refreshPolicy"]
    assert_required_keys("refreshPolicy", refresh, {"mode", "intervalSeconds", "staleAfterSeconds", "offlineAfterSeconds"})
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
        assert_required_keys(f"agent {agent.get('id')}.heartbeat", agent["heartbeat"], {"lastSeenAt", "secondsAgo", "stale", "offline"})
        assert_required_keys(f"agent {agent.get('id')}.runtime", agent["runtime"], {"runtimeMinutes", "toolCalls", "successCalls", "failureCalls"})
        assert_required_keys(f"agent {agent.get('id')}.spend", agent["spend"], {"tokens", "costUsd", "thresholdState"})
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
        "cost-risk": payload["costSummary"].get("thresholdState") == "risk" or any(agent["spend"]["thresholdState"] == "risk" for agent in payload["agents"]),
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
```

- [ ] **Step 5: Strengthen README checks**

Update `assert_readme` markers to:

```python
[
    "clawperch.agent-runtime-state.v2",
    "Runtime Snapshot",
    "Agent / Task / Event / Command",
    "心跳延迟",
    "命令发送失败",
    "日志证据缺失",
    "成本风险",
    "当前筛选未包含此 Agent",
    "verify_interactive_agent_fleet.py",
]
```

- [ ] **Step 6: Run the verifier and confirm the expected red state**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

Expected: fails with `AssertionError: Unexpected schemaVersion` or a missing V2 root-field error because `agent_runtime_state.json` is still V1.

- [ ] **Step 7: Commit the verifier red phase**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py tasks/todo.md
git commit -m "test: 收紧 ClawPerch V4.7 运行时契约校验" -m "先更新互动原型 verifier，让当前 V1 mock 数据无法通过 V4.7 的 V2 runtime contract 要求。" -m "新增检查覆盖根对象字段、Agent / Task / Event / Command 形状、刷新策略、隐私模式、异常场景信号和 README 标记。" -m "验证：运行 verify_interactive_agent_fleet.py，确认当前 V1 契约按预期失败。"
```

## Task 2: Upgrade `agent_runtime_state.json` to V2

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`

- [ ] **Step 1: Replace V1 root fields with the V2 snapshot**

Replace the top-level JSON structure so it contains these root keys in this order:

```json
{
  "schemaVersion": "clawperch.agent-runtime-state.v2",
  "updatedAt": "2026-07-23T16:45:00+08:00",
  "purpose": "V4.7 mock runtime snapshot for validating ClawPerch Agent Mission Control contract and edge-case interactions before binding to OpenClaw or Codex runtime data.",
  "refreshPolicy": {
    "mode": "polling-prototype",
    "intervalSeconds": 15,
    "staleAfterSeconds": 30,
    "offlineAfterSeconds": 90
  },
  "privacyMode": {
    "hideRawPrompt": true,
    "hideSecrets": true,
    "hideFullCommand": true,
    "visibleEvidence": "summaries-only"
  },
  "sourceHealth": {
    "openclaw": {"state": "healthy", "label": "OpenClaw Gateway", "latencyMs": 42},
    "codex": {"state": "healthy", "label": "Codex Session Scanner", "latencyMs": 38},
    "localScanner": {"state": "warn", "label": "Local Runtime Scanner", "latencyMs": 75},
    "logs": {"state": "degraded", "label": "Evidence Logs", "reason": "ROUTER 最近日志缺失"}
  },
  "statusDefinitions": [],
  "agents": [],
  "tasks": [],
  "events": [],
  "commandTemplates": [],
  "costSummary": {},
  "governanceSignals": [],
  "scenarioPresets": [],
  "interactionRules": []
}
```

Then fill the arrays and objects in the following steps.

- [ ] **Step 2: Preserve the six required Agent statuses**

Set `statusDefinitions` to six entries for `blocked`, `failed`, `running`, `recovering`, `idle`, and `offline`. Use this sort order: blocked `0`, failed `1`, running `2`, recovering `3`, offline `4`, idle `5`. Keep color tokens `amber`, `red`, `cyan`, `green`, `violet`, and `muted`.

- [ ] **Step 3: Add V2 Agent fixtures**

Add at least these eight Agents:

```json
[
  {
    "id": "scout",
    "name": "SCOUT",
    "provider": "openclaw",
    "status": "blocked",
    "statusReason": "等待 owner approval",
    "currentTaskId": "task-scout-analysis",
    "heartbeat": {"lastSeenAt": "2026-07-23T16:44:49+08:00", "secondsAgo": 11, "stale": false, "offline": false},
    "workspace": "openclaw-routing",
    "capabilities": ["research", "triage"],
    "runtime": {"runtimeMinutes": 18, "toolCalls": 4, "successCalls": 1, "failureCalls": 1},
    "spend": {"tokens": 41000, "costUsd": 0.86, "thresholdState": "warn"},
    "lastEventId": "evt-approval-block",
    "allowedActionIds": ["open-task", "open-logs", "approve-resume"]
  },
  {
    "id": "router",
    "name": "ROUTER",
    "provider": "openclaw",
    "status": "failed",
    "statusReason": "Gateway 502，命令发送失败",
    "currentTaskId": "task-router-recover",
    "heartbeat": {"lastSeenAt": "2026-07-23T16:44:21+08:00", "secondsAgo": 39, "stale": true, "offline": false},
    "workspace": "gateway",
    "capabilities": ["routing", "ops"],
    "runtime": {"runtimeMinutes": 24, "toolCalls": 9, "successCalls": 6, "failureCalls": 3},
    "spend": {"tokens": 63000, "costUsd": 1.41, "thresholdState": "risk"},
    "lastEventId": "evt-command-failed",
    "allowedActionIds": ["retry-command", "open-logs", "rollback-command"]
  },
  {
    "id": "ops-1",
    "name": "OPS-1",
    "provider": "local",
    "status": "offline",
    "statusReason": "心跳超过 90 秒",
    "currentTaskId": "task-runtime-reconnect",
    "heartbeat": {"lastSeenAt": "2026-07-23T16:43:16+08:00", "secondsAgo": 104, "stale": true, "offline": true},
    "workspace": "runtime-watch",
    "capabilities": ["ops", "monitoring"],
    "runtime": {"runtimeMinutes": 31, "toolCalls": 2, "successCalls": 1, "failureCalls": 1},
    "spend": {"tokens": 17000, "costUsd": 0.31, "thresholdState": "normal"},
    "lastEventId": "evt-agent-offline",
    "allowedActionIds": ["reconnect-agent", "open-logs"]
  }
]
```

Also include `codex-1`, `planner`, `critic`, `writer`, and `idle-1` with matching V2 fields so the `six`, `twenty`, `fifty`, and `edge` scenarios have enough seed rows.

- [ ] **Step 4: Add Task fixtures**

Add Tasks with ids referenced by every Agent `currentTaskId`. Include these required states:

```json
[
  {
    "id": "task-scout-analysis",
    "title": "整理 OpenClaw Agent 状态",
    "state": "blocked",
    "priority": "high",
    "ownerAgentId": "scout",
    "queue": "openclaw-routing",
    "phase": "review",
    "blockedReason": "等待 owner approval",
    "requiresApproval": true,
    "evidenceEventIds": ["evt-approval-block"],
    "nextActionId": "approve-resume"
  },
  {
    "id": "task-router-recover",
    "title": "恢复 ROUTER 连接器",
    "state": "failed",
    "priority": "urgent",
    "ownerAgentId": "router",
    "queue": "gateway",
    "phase": "recovery",
    "blockedReason": "命令发送失败",
    "requiresApproval": false,
    "evidenceEventIds": ["evt-command-failed", "evt-log-missing"],
    "nextActionId": "retry-command"
  }
]
```

- [ ] **Step 5: Add Events covering every edge case**

Add Events that include:

- `evt-approval-block`: `type=governance`, `severity=warn`.
- `evt-command-failed`: `type=command`, `severity=error`, summary includes `命令发送失败`.
- `evt-log-missing`: `type=log`, `severity=risk`, `evidence` is an empty string.
- `evt-cost-risk`: `type=cost`, `severity=risk`, summary includes `成本风险`.
- `evt-agent-offline`: `type=agent`, `severity=error`, summary includes `离线`.

Each event must include every field from `REQUIRED_EVENT_FIELDS`.

- [ ] **Step 6: Add command templates, cost summary, governance, scenarios, and rules**

Set `commandTemplates` to include `open-task`, `open-logs`, `approve-resume`, `retry-command`, `rollback-command`, `reconnect-agent`, `pause-cost-risk`, and `sync-status`.

Set `costSummary` to:

```json
{
  "tokensToday": 219000,
  "costUsdToday": 4.27,
  "thresholdUsd": 4,
  "thresholdState": "risk",
  "riskReason": "今日成本超过 V4.7 mock 阈值"
}
```

Set `scenarioPresets` to four entries:

```json
[
  {"id": "six", "label": "6 Agents", "agentCount": 6, "intent": "Base review density; core states visible without scrolling."},
  {"id": "twenty", "label": "20 Agents", "agentCount": 20, "intent": "Normal team density; filters and search keep blocked agents discoverable."},
  {"id": "fifty", "label": "50 Agents", "agentCount": 50, "intent": "Stress density; compact rows stay scannable."},
  {"id": "edge", "label": "Edge Cases", "agentCount": 8, "intent": "Shows stale heartbeat, offline Agent, failed command, missing logs, cost risk, and approval block together."}
]
```

Add `interactionRules` that preserve the compact row rule and mention filtered-detail warning behavior.

- [ ] **Step 7: Run the verifier and confirm remaining failures are HTML or README markers**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

Expected: contract shape checks pass far enough that the next failure points to missing `index.html` markers or README markers.

- [ ] **Step 8: Commit the V2 contract**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json
git commit -m "feat: 升级 ClawPerch V4.7 运行时状态契约" -m "将 Agent Fleet mock 数据从展示型 V1 升级为 clawperch.agent-runtime-state.v2，补齐刷新策略、隐私模式、source health、Agent、Task、Event、Command、Cost、Governance 和 edge-case scenario。" -m "新增 fixture 覆盖心跳延迟、Agent 离线、命令发送失败、日志证据缺失、成本风险和审批阻塞，为后续互动原型渲染提供稳定数据。" -m "验证：运行 verify_interactive_agent_fleet.py，确认契约字段进入 V2 检查路径，剩余失败集中在尚未更新的 HTML / README 标记。"
```

## Task 3: Render V2 Runtime and Edge-Case UI States

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`

- [ ] **Step 1: Add static fallback markers**

In the existing fallback HTML sections near the mission header and operations cards, add visible copy containing:

- `Runtime Snapshot`
- `刷新策略`
- `隐私模式`
- `Source Health`
- `心跳延迟`
- `日志证据缺失`
- `命令发送失败`
- `成本风险`
- `当前筛选未包含此 Agent`

Add containers with:

```html
<div id="runtime-snapshot" data-testid="runtime-snapshot"></div>
<div id="source-health" data-testid="source-health"></div>
<div id="privacy-mode" data-testid="privacy-mode"></div>
<div id="command-failure" data-testid="command-failure"></div>
<div id="filtered-detail-warning" data-testid="filtered-detail-warning"></div>
```

- [ ] **Step 2: Replace hard-coded JS seed data with the V2 snapshot**

In the `<script>` block, replace the V1 arrays with a `runtimeSnapshot` constant mirroring `agent_runtime_state.json` keys:

```javascript
const runtimeSnapshot = {
  schemaVersion: "clawperch.agent-runtime-state.v2",
  updatedAt: "2026-07-23T16:45:00+08:00",
  refreshPolicy: { mode: "polling-prototype", intervalSeconds: 15, staleAfterSeconds: 30, offlineAfterSeconds: 90 },
  privacyMode: { hideRawPrompt: true, hideSecrets: true, hideFullCommand: true, visibleEvidence: "summaries-only" },
  sourceHealth: {
    openclaw: { state: "healthy", label: "OpenClaw Gateway", latencyMs: 42 },
    codex: { state: "healthy", label: "Codex Session Scanner", latencyMs: 38 },
    localScanner: { state: "warn", label: "Local Runtime Scanner", latencyMs: 75 },
    logs: { state: "degraded", label: "Evidence Logs", reason: "ROUTER 最近日志缺失" }
  },
  statusDefinitions,
  agents,
  tasks,
  events,
  commandTemplates,
  costSummary,
  governanceSignals,
  scenarioPresets
};
```

Use the same data values as `agent_runtime_state.json`. Keep data duplicated in `index.html` for the zero-dependency prototype; do not fetch local JSON from browser JavaScript.

- [ ] **Step 3: Add lookup helpers**

Add these helpers before rendering functions:

```javascript
function taskById(taskId) {
  return runtimeSnapshot.tasks.find((task) => task.id === taskId) || null;
}

function eventById(eventId) {
  return runtimeSnapshot.events.find((event) => event.id === eventId) || null;
}

function commandsForAgent(agent) {
  return agent.allowedActionIds
    .map((actionId) => runtimeSnapshot.commandTemplates.find((command) => command.id === actionId))
    .filter(Boolean);
}
```

- [ ] **Step 4: Add runtime header renderers**

Add:

```javascript
function renderRuntimeSnapshot() {
  document.getElementById("runtime-snapshot").innerHTML = `
    <strong>Runtime Snapshot</strong>
    <span>刷新策略 ${runtimeSnapshot.refreshPolicy.intervalSeconds}s / stale ${runtimeSnapshot.refreshPolicy.staleAfterSeconds}s / offline ${runtimeSnapshot.refreshPolicy.offlineAfterSeconds}s</span>
    <span>更新 ${runtimeSnapshot.updatedAt}</span>
  `;
  document.getElementById("privacy-mode").innerHTML = `
    <strong>隐私模式</strong>
    <span>raw prompt / secret / full command 默认隐藏，仅展示摘要证据</span>
  `;
}

function renderSourceHealth() {
  const items = Object.values(runtimeSnapshot.sourceHealth);
  document.getElementById("source-health").innerHTML = items.map((source) => `
    <span class="source-chip source-${source.state}">${source.label}: ${source.state}${source.reason ? ` · ${source.reason}` : ""}</span>
  `).join("");
}
```

Call both functions inside `render()`.

- [ ] **Step 5: Update `allAgents` and scenario generation**

Change `allAgents()` so it starts from `runtimeSnapshot.agents`, then generates extra compact rows for 20 and 50 scenarios by cloning seed agents while preserving blocked / failed / offline examples at the top. Add `edge` scenario support that returns the first eight V2 fixture agents without synthetic expansion.

- [ ] **Step 6: Preserve compact row rendering while adding edge badges**

In `renderRows()`, keep the default row to one line with only Agent, status, task short title, heartbeat, and expand affordance. Add short badges only when needed:

- `心跳延迟` when `agent.heartbeat.stale && !agent.heartbeat.offline`.
- `离线` when `agent.heartbeat.offline`.
- `成本风险` when `agent.spend.thresholdState === "risk"`.

Do not add token, cost, queue, or recent event text to the collapsed row body.

- [ ] **Step 7: Move rich context into expanded row and detail drawer**

In `renderExpandedContext(item)` and `renderDetail()`, show:

- Current Task title and phase.
- Latest Event summary and evidence status.
- Runtime counts and spend.
- Source issue if logs are degraded.
- Command buttons from `commandsForAgent(item)`.
- `命令发送失败` panel when latest command event has `severity === "error"`.
- `日志证据缺失` panel when related log event evidence is empty.

- [ ] **Step 8: Add filtered-detail warning behavior**

Update filter handling so `selectedId` is not silently cleared when the active Agent disappears from `visibleAgents()`. Instead render:

```html
<div class="filtered-warning" data-testid="filtered-detail-warning">
  当前筛选未包含此 Agent。可清除筛选或选择一个可见 Agent。
</div>
```

The warning should disappear when the selected Agent is visible again.

- [ ] **Step 9: Run syntax and static verifier checks**

Run:

```bash
/Users/zq/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node --check docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

Expected: `node --check` cannot parse a full HTML file if run directly. If it fails with an HTML parse error, extract the script content with a temporary shell pipeline and run Node on that script:

```bash
python3 - <<'PY'
from pathlib import Path
html = Path("docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html").read_text()
script = html.split("<script>", 1)[1].split("</script>", 1)[0]
Path("/tmp/clawperch-v47-index-script.js").write_text(script)
PY
/Users/zq/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node --check /tmp/clawperch-v47-index-script.js
```

Expected after extraction: syntax check exits `0`, and verifier either passes or reports only README markers.

- [ ] **Step 10: Commit the V2 UI rendering pass**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html
git commit -m "feat: 渲染 ClawPerch V4.7 运行时异常状态" -m "更新互动 Agent Fleet 原型，让页面展示 V2 runtime snapshot、刷新策略、隐私模式、source health、心跳延迟、Agent 离线、命令发送失败、日志证据缺失、成本风险和筛选隐藏详情提示。" -m "保持 V4.6 紧凑横条规则：默认 Agent 行仍只显示 Agent、状态、任务短名、心跳和展开入口，成本、日志、队列和解释性上下文仅在展开态或右侧详情中出现。" -m "验证：Node 脚本语法检查；verify_interactive_agent_fleet.py。"
```

## Task 4: Update Documentation and Final Verification

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`
- Modify: `docs/prototypes/clawperch-sci-fi-v4/README.md`
- Modify: `tasks/todo.md`
- Test: V4 static verifier, interactive verifier, Python compile, JS syntax check

- [ ] **Step 1: Update interactive README**

Add a `## V4.7 Runtime Contract` section containing:

```markdown
## V4.7 Runtime Contract

V4.7 将 mock 数据升级为 `clawperch.agent-runtime-state.v2`。这个契约把展示数据拆成 Runtime Snapshot、Agent、Task、Event、Command、Cost 和 Governance signals，便于后续接入 OpenClaw / Codex runtime 前先验证状态语义。

### 实体关系

- Agent 表示 OpenClaw / Codex / local runtime 中的执行单元。
- Task 表示用户真正追踪的工作对象。
- Event 同时服务活动流、日志证据和详情抽屉。
- Command 仍是原型动作，不执行真实命令；每个命令都声明 risk level、approval 和 expected transition。

### 异常场景

- 心跳延迟：Agent row 显示短标记，详情解释 stale / offline 阈值。
- Agent 离线：详情显示最后在线时间，并提供重连与日志动作。
- 命令发送失败：任务保持原状态，详情显示失败原因、重试、撤回和日志动作。
- 日志证据缺失：详情显示 `日志证据缺失`，不伪造证据。
- 成本风险：顶部状态和展开态显示 `成本风险`。
- 当前筛选未包含此 Agent：右侧详情保留，并提示清除筛选或选择可见 Agent。
```

- [ ] **Step 2: Update main V4 README**

In the V4 README, update the interactive prototype row so it mentions V4.7 runtime contract and edge cases. Add a short paragraph under `### 可点击 Agent Fleet`:

```markdown
V4.7 进一步把 mock runtime state 升级为 `clawperch.agent-runtime-state.v2`，用于验证 Agent、Task、Event、Command、Cost、Governance、刷新策略、隐私模式和异常状态的关系。互动原型现在覆盖心跳延迟、Agent 离线、命令发送失败、日志证据缺失、成本风险和筛选隐藏详情提示。
```

- [ ] **Step 3: Update task progress and review**

In `tasks/todo.md`, mark all V4.7 implementation items as complete. Add review bullets:

```markdown
- V4.7 upgrades the interactive Agent Fleet mock data into a V2 runtime snapshot contract.
- The prototype now shows edge cases for stale heartbeat, offline Agent, command failure, missing log evidence, cost risk, approval block, and filtered-out selected detail.
- Final verification covered interactive verifier, V4 static verifier, Python compile, JavaScript syntax extraction check, and git diff whitespace check.
```

- [ ] **Step 4: Run final verification**

Run:

```bash
git diff --check
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
python3 -m py_compile docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 - <<'PY'
from pathlib import Path
html = Path("docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html").read_text()
script = html.split("<script>", 1)[1].split("</script>", 1)[0]
Path("/tmp/clawperch-v47-index-script.js").write_text(script)
PY
/Users/zq/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/bin/node --check /tmp/clawperch-v47-index-script.js
```

Expected:

- `git diff --check` exits `0`.
- Interactive verifier prints `Interactive Agent Fleet verification passed`.
- V4 verifier prints `V4 prototype verification passed`.
- Python compile exits `0`.
- Node syntax check prints no syntax errors and exits `0`.

- [ ] **Step 5: Commit V4.7 documentation and final verification notes**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md docs/prototypes/clawperch-sci-fi-v4/README.md tasks/todo.md
git commit -m "docs: 记录 ClawPerch V4.7 契约交付说明" -m "更新 V4 和互动 Agent Fleet README，说明 clawperch.agent-runtime-state.v2 的实体关系、异常场景、隐私边界和验证方式。" -m "同步 tasks/todo.md 的 V4.7 review，记录 runtime contract、edge-case UI 和最终验证结果。" -m "验证：git diff --check；interactive verifier；V4 verifier；Python compile；JavaScript syntax extraction check。"
```

## Final Review Checklist

- [ ] `agent_runtime_state.json` uses `clawperch.agent-runtime-state.v2`.
- [ ] V2 root fields include refresh policy, privacy mode, source health, agents, tasks, events, command templates, cost summary, governance signals, scenarios, and interaction rules.
- [ ] Edge cases are visible in both contract and UI: stale heartbeat, offline Agent, command failure, missing log evidence, cost risk, approval block, and filtered-out selected detail.
- [ ] Default Agent rows remain compact single-line bars.
- [ ] Rich context stays in expanded rows or the right detail drawer.
- [ ] README documents the V4.7 contract and verification command.
- [ ] All verification commands from Task 4 pass before final handoff.
