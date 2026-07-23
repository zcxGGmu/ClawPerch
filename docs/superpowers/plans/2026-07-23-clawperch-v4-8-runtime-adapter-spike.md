# ClawPerch V4.8 Runtime Adapter Spike Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a lightweight Runtime Adapter spike that generates `clawperch.agent-runtime-state.v2` from fake/local source fixtures while preserving V4.7 UI, privacy, and verifier guarantees.

**Architecture:** Keep the work inside the existing interactive Agent Fleet prototype. Create a `runtime_adapter/` directory with source fixtures, a Python stdlib generator, and a Python stdlib test script. The adapter output replaces the hand-maintained `agent_runtime_state.json`, and the existing verifier gains checks that the generated output stays in sync.

**Tech Stack:** Python 3 stdlib, JSON fixtures, static HTML/CSS/JavaScript, existing V4 verifier scripts, shell-based syntax checks.

---

## File Structure

- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/openclaw_agents.json`
  - Fake OpenClaw-managed Agent source snapshot.
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/codex_sessions.json`
  - Fake Codex session/task scanner source snapshot.
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/local_scanner.json`
  - Fake local scanner heartbeat/workspace source snapshot.
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/logs_source.json`
  - Fake logs/evidence source snapshot.
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py`
  - Map source fixtures to Runtime Snapshot v2 and write `agent_runtime_state.json`.
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py`
  - Verify mapping rules, edge-case coverage, generated output shape, and privacy cleaning.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`
  - Regenerate from adapter fixtures.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
  - Add generated-output consistency and adapter documentation checks.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`
  - Document V4.8 adapter spike usage and boundaries.
- Modify: `docs/prototypes/clawperch-sci-fi-v4/README.md`
  - Add V4.8 note and verification command.
- Modify: `tasks/todo.md`
  - Track V4.8 implementation progress and final review notes.

## Task 1: Add Adapter Fixtures and Red Tests

**Files:**
- Modify: `tasks/todo.md`
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/openclaw_agents.json`
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/codex_sessions.json`
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/local_scanner.json`
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/logs_source.json`
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py`

- [ ] **Step 1: Update V4.8 implementation tracking**

In `tasks/todo.md`, under `# ClawPerch V4.8 Runtime Adapter Spike` `## Plan`, mark `Ask for user review before writing the implementation plan.` complete and add these items below it:

```markdown
- [x] Create the V4.8 runtime adapter spike implementation plan after spec approval.
- [ ] Add fake/local runtime source fixtures and failing adapter tests.
- [ ] Implement the Runtime Adapter generator and regenerate `agent_runtime_state.json`.
- [ ] Wire adapter generation into verifier and documentation.
- [ ] Run final verification and commit the V4.8 adapter spike.
```

Under the V4.8 `## Review`, add:

```markdown
- User approved the V4.8 Runtime Adapter Spike spec and requested moving into implementation planning.
- Implementation plan saved at `docs/superpowers/plans/2026-07-23-clawperch-v4-8-runtime-adapter-spike.md`.
```

- [ ] **Step 2: Create OpenClaw source fixture**

Create `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/openclaw_agents.json` with:

```json
{
  "source": "openclaw",
  "updatedAt": "2026-07-23T16:45:00+08:00",
  "agents": [
    {
      "sourceAgentId": "scout",
      "displayName": "SCOUT",
      "status": "waiting_approval",
      "statusReason": "等待 owner approval",
      "currentTask": {
        "id": "task-scout-analysis",
        "title": "整理 OpenClaw Agent 状态",
        "state": "blocked",
        "priority": "high",
        "queue": "openclaw-routing",
        "phase": "review",
        "requiresApproval": true,
        "blockedReason": "等待 owner approval",
        "nextActionId": "approve-resume"
      },
      "lastHeartbeatAt": "2026-07-23T16:44:49+08:00",
      "workspace": "openclaw-routing",
      "capabilities": ["research", "triage"],
      "toolCallSummary": {"runtimeMinutes": 18, "toolCalls": 4, "successCalls": 1, "failureCalls": 1},
      "spend": {"tokens": 41000, "costUsd": 0.86, "thresholdState": "warn"},
      "lastEventId": "evt-approval-block",
      "allowedActions": ["open-task", "open-logs", "approve-resume"]
    },
    {
      "sourceAgentId": "router",
      "displayName": "ROUTER",
      "status": "command_failed",
      "statusReason": "Gateway 502，命令发送失败",
      "currentTask": {
        "id": "task-router-recover",
        "title": "恢复 ROUTER 连接器",
        "state": "failed",
        "priority": "urgent",
        "queue": "gateway",
        "phase": "recovery",
        "requiresApproval": false,
        "blockedReason": "命令发送失败",
        "nextActionId": "retry-command"
      },
      "lastHeartbeatAt": "2026-07-23T16:44:21+08:00",
      "workspace": "gateway",
      "capabilities": ["routing", "ops"],
      "toolCallSummary": {"runtimeMinutes": 24, "toolCalls": 9, "successCalls": 6, "failureCalls": 3},
      "spend": {"tokens": 63000, "costUsd": 1.41, "thresholdState": "risk"},
      "lastEventId": "evt-command-failed",
      "allowedActions": ["retry-command", "open-logs", "rollback-command"]
    },
    {
      "sourceAgentId": "planner",
      "displayName": "PLANNER",
      "status": "recovering",
      "statusReason": "等待验证回执",
      "currentTask": {
        "id": "task-plan-refine",
        "title": "收敛 V4.8 adapter plan",
        "state": "running",
        "priority": "normal",
        "queue": "planning",
        "phase": "implementation",
        "requiresApproval": false,
        "blockedReason": null,
        "nextActionId": "open-task"
      },
      "lastHeartbeatAt": "2026-07-23T16:44:33+08:00",
      "workspace": "planning",
      "capabilities": ["planning", "review"],
      "toolCallSummary": {"runtimeMinutes": 11, "toolCalls": 5, "successCalls": 4, "failureCalls": 0},
      "spend": {"tokens": 24000, "costUsd": 0.49, "thresholdState": "normal"},
      "lastEventId": "evt-plan-recovering",
      "allowedActions": ["open-task", "open-logs", "sync-status"]
    },
    {
      "sourceAgentId": "critic",
      "displayName": "CRITIC",
      "status": "running",
      "statusReason": "审查测试覆盖",
      "currentTask": {
        "id": "task-quality-review",
        "title": "审查 adapter 验证覆盖",
        "state": "review",
        "priority": "normal",
        "queue": "quality",
        "phase": "review",
        "requiresApproval": false,
        "blockedReason": null,
        "nextActionId": "open-task"
      },
      "lastHeartbeatAt": "2026-07-23T16:44:42+08:00",
      "workspace": "quality",
      "capabilities": ["review", "test"],
      "toolCallSummary": {"runtimeMinutes": 9, "toolCalls": 3, "successCalls": 3, "failureCalls": 0},
      "spend": {"tokens": 21000, "costUsd": 0.43, "thresholdState": "normal"},
      "lastEventId": "evt-quality-review",
      "allowedActions": ["open-task", "open-logs", "sync-status"]
    },
    {
      "sourceAgentId": "idle-1",
      "displayName": "IDLE-1",
      "status": "idle",
      "statusReason": "可分配",
      "currentTask": null,
      "lastHeartbeatAt": "2026-07-23T16:44:58+08:00",
      "workspace": "standby",
      "capabilities": ["general"],
      "toolCallSummary": {"runtimeMinutes": 0, "toolCalls": 0, "successCalls": 0, "failureCalls": 0},
      "spend": {"tokens": 0, "costUsd": 0.0, "thresholdState": "normal"},
      "lastEventId": "evt-agent-idle",
      "allowedActions": ["open-task", "open-logs", "sync-status"]
    }
  ]
}
```

- [ ] **Step 3: Create Codex source fixture**

Create `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/codex_sessions.json` with:

```json
{
  "source": "codex",
  "updatedAt": "2026-07-23T16:45:00+08:00",
  "sessions": [
    {
      "sessionId": "codex-1",
      "displayName": "CODEX-1",
      "threadOrTaskTitle": "运行 adapter pytest scaffold",
      "branch": "codex/clawperch-v4-8-runtime-adapter-spike",
      "phase": "verification",
      "status": "running",
      "statusReason": "pytest scaffold 正在运行，等待输出。",
      "currentTask": {
        "id": "task-codex-tests",
        "title": "运行 adapter pytest scaffold",
        "state": "running",
        "priority": "normal",
        "queue": "codex/clawperch-v4-8-runtime-adapter-spike",
        "phase": "verification",
        "requiresApproval": false,
        "blockedReason": null,
        "nextActionId": "open-task"
      },
      "lastActivityAt": "2026-07-23T16:44:37+08:00",
      "workspace": "adapter-spike",
      "capabilities": ["code", "test"],
      "verificationSummary": "pytest scaffold 正在运行，等待输出。",
      "gitState": "clean",
      "runtimeMinutes": 16,
      "tokens": 46000,
      "costUsd": 0.95,
      "toolCalls": 7,
      "successCalls": 6,
      "failureCalls": 0,
      "lastEventId": "evt-tests-running",
      "allowedActions": ["open-task", "open-logs", "sync-status"]
    },
    {
      "sessionId": "writer",
      "displayName": "WRITER",
      "threadOrTaskTitle": "更新 V4.8 adapter 文档",
      "branch": "docs",
      "phase": "documentation",
      "status": "running",
      "statusReason": "整理 README 更新",
      "currentTask": {
        "id": "task-readme-update",
        "title": "更新 V4.8 adapter 文档",
        "state": "assigned",
        "priority": "normal",
        "queue": "docs",
        "phase": "documentation",
        "requiresApproval": false,
        "blockedReason": null,
        "nextActionId": "open-task"
      },
      "lastActivityAt": "2026-07-23T16:44:46+08:00",
      "workspace": "docs",
      "capabilities": ["docs", "summary"],
      "verificationSummary": "整理 README 更新",
      "gitState": "clean",
      "runtimeMinutes": 5,
      "tokens": 14000,
      "costUsd": 0.22,
      "toolCalls": 2,
      "successCalls": 2,
      "failureCalls": 0,
      "lastEventId": "evt-docs-update",
      "allowedActions": ["open-task", "open-logs"]
    }
  ]
}
```

- [ ] **Step 4: Create local scanner source fixture**

Create `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/local_scanner.json` with:

```json
{
  "source": "local-scanner",
  "updatedAt": "2026-07-23T16:45:00+08:00",
  "workspacePath": "runtime-watch",
  "processes": [
    {
      "agentId": "ops-1",
      "displayName": "OPS-1",
      "processState": "missing",
      "lastSeenAt": "2026-07-23T16:43:16+08:00",
      "scannerWarnings": ["心跳超过 90 秒"],
      "currentTask": {
        "id": "task-runtime-reconnect",
        "title": "重连本地 runtime watcher",
        "state": "blocked",
        "priority": "high",
        "queue": "runtime-watch",
        "phase": "recovery",
        "requiresApproval": false,
        "blockedReason": "Agent 离线",
        "nextActionId": "reconnect-agent"
      },
      "runtimeMinutes": 31,
      "toolCalls": 2,
      "successCalls": 1,
      "failureCalls": 1,
      "tokens": 17000,
      "costUsd": 0.31
    }
  ]
}
```

- [ ] **Step 5: Create logs source fixture**

Create `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures/logs_source.json` with:

```json
{
  "source": "logs",
  "updatedAt": "2026-07-23T16:45:00+08:00",
  "events": [
    {"eventId": "evt-approval-block", "type": "governance", "severity": "warn", "actorId": "scout", "targetType": "task", "targetId": "task-scout-analysis", "summary": "SCOUT 请求 owner approval 后继续。", "evidenceSummary": "审批上下文已摘要化。", "available": true},
    {"eventId": "evt-command-failed", "type": "command", "severity": "error", "actorId": "router", "targetType": "command", "targetId": "retry-command", "summary": "命令发送失败，ROUTER 保持 failed 状态。", "evidenceSummary": "Gateway 返回 502 摘要。", "available": true},
    {"eventId": "evt-log-missing", "type": "log", "severity": "warn", "actorId": "router", "targetType": "agent", "targetId": "router", "summary": "日志证据缺失：ROUTER 最近事件没有完整回执。", "evidenceSummary": "", "available": false},
    {"eventId": "evt-cost-risk", "type": "cost", "severity": "risk", "actorId": "system", "targetType": "system", "targetId": "cost", "summary": "成本风险：今日成本超过 V4.8 mock 阈值。", "evidenceSummary": "今日成本 $4.67，高于 $4.00 阈值。", "available": true},
    {"eventId": "evt-agent-offline", "type": "agent", "severity": "risk", "actorId": "ops-1", "targetType": "agent", "targetId": "ops-1", "summary": "OPS-1 心跳超过 90 秒，标记离线。", "evidenceSummary": "local scanner 最近一次看到 OPS-1 是 16:43:16。", "available": true},
    {"eventId": "evt-tests-running", "type": "task", "severity": "info", "actorId": "codex-1", "targetType": "task", "targetId": "task-codex-tests", "summary": "CODEX-1 正在运行 adapter pytest scaffold。", "evidenceSummary": "测试输出等待中。", "available": true},
    {"eventId": "evt-plan-recovering", "type": "task", "severity": "success", "actorId": "planner", "targetType": "task", "targetId": "task-plan-refine", "summary": "PLANNER 正在收敛 adapter plan。", "evidenceSummary": "计划审查摘要已记录。", "available": true},
    {"eventId": "evt-quality-review", "type": "task", "severity": "info", "actorId": "critic", "targetType": "task", "targetId": "task-quality-review", "summary": "CRITIC 审查 adapter 验证覆盖。", "evidenceSummary": "审查范围为映射、隐私和生成物一致性。", "available": true},
    {"eventId": "evt-docs-update", "type": "task", "severity": "success", "actorId": "writer", "targetType": "task", "targetId": "task-readme-update", "summary": "WRITER 正在整理 V4.8 adapter 文档。", "evidenceSummary": "文档更新摘要已记录。", "available": true},
    {"eventId": "evt-agent-idle", "type": "agent", "severity": "info", "actorId": "idle-1", "targetType": "agent", "targetId": "idle-1", "summary": "IDLE-1 可分配。", "evidenceSummary": "无活动任务。", "available": true}
  ]
}
```

- [ ] **Step 6: Create red adapter test script**

Create `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py` with:

```python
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
```

- [ ] **Step 7: Run red adapter tests**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
```

Expected: fail with `ModuleNotFoundError: No module named 'generate_runtime_state'`.

- [ ] **Step 8: Commit the red test phase**

Run:

```bash
git add tasks/todo.md docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/fixtures docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
git commit -m "test: 添加 ClawPerch V4.8 运行时适配器红灯测试" -m "新增 OpenClaw、Codex、本地扫描器和日志 source fixtures，并添加 adapter 测试覆盖 V2 snapshot、异常场景、source 映射和隐私清洗。" -m "验证：运行 test_runtime_adapter.py，确认缺少 generate_runtime_state 模块而按预期失败。"
```

## Task 2: Implement Runtime Adapter Generator

**Files:**
- Create: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py`
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`

- [ ] **Step 1: Create the generator module**

Create `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py` with:

```python
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
ADAPTER_ROOT = Path(__file__).resolve().parent
FIXTURES = ADAPTER_ROOT / "fixtures"
OUTPUT = ROOT / "agent_runtime_state.json"
SNAPSHOT_TIME = "2026-07-23T16:45:00+08:00"
SNAPSHOT_DT = datetime.fromisoformat(SNAPSHOT_TIME)


STATUS_DEFINITIONS = [
    {"status": "blocked", "label": "阻塞", "sortRank": 0, "colorToken": "amber", "defaultAction": "恢复"},
    {"status": "failed", "label": "失败", "sortRank": 1, "colorToken": "red", "defaultAction": "查看日志"},
    {"status": "running", "label": "运行中", "sortRank": 2, "colorToken": "cyan", "defaultAction": "任务"},
    {"status": "recovering", "label": "恢复中", "sortRank": 3, "colorToken": "green", "defaultAction": "任务"},
    {"status": "offline", "label": "离线", "sortRank": 4, "colorToken": "violet", "defaultAction": "重连"},
    {"status": "idle", "label": "空闲", "sortRank": 5, "colorToken": "muted", "defaultAction": "分配"},
]

COMMAND_TEMPLATES = [
    {"id": "open-task", "label": "打开任务", "targetKind": "task", "riskLevel": "safe", "requiresApproval": False, "expectedTransition": "Open the selected task detail without changing runtime state.", "rollbackActionId": None, "copy": "打开任务详情，不执行命令。"},
    {"id": "open-logs", "label": "查看日志", "targetKind": "agent", "riskLevel": "safe", "requiresApproval": False, "expectedTransition": "Open summarized evidence logs for the selected Agent.", "rollbackActionId": None, "copy": "只展示摘要化日志证据。"},
    {"id": "approve-resume", "label": "批准继续", "targetKind": "task", "riskLevel": "guarded", "requiresApproval": True, "expectedTransition": "Blocked task moves to running after owner approval.", "rollbackActionId": "rollback-command", "copy": "需要 owner approval 后继续。"},
    {"id": "retry-command", "label": "重试命令", "targetKind": "command", "riskLevel": "guarded", "requiresApproval": False, "expectedTransition": "Failed command retries while task remains recoverable.", "rollbackActionId": "rollback-command", "copy": "重试最近失败命令，只显示安全摘要。"},
    {"id": "rollback-command", "label": "撤回命令", "targetKind": "command", "riskLevel": "guarded", "requiresApproval": True, "expectedTransition": "Command result rolls back to the previous safe task state.", "rollbackActionId": None, "copy": "撤回失败命令并保留回滚记录。"},
    {"id": "reconnect-agent", "label": "重连 Agent", "targetKind": "agent", "riskLevel": "guarded", "requiresApproval": False, "expectedTransition": "Offline Agent moves to recovering when heartbeat returns.", "rollbackActionId": None, "copy": "尝试重连离线 Agent，不读取未授权文件。"},
    {"id": "pause-cost-risk", "label": "暂停成本风险", "targetKind": "fleet", "riskLevel": "guarded", "requiresApproval": True, "expectedTransition": "High-cost Agents stop receiving new tasks.", "rollbackActionId": None, "copy": "暂停成本风险 Agent 的新增任务分配。"},
    {"id": "sync-status", "label": "同步状态", "targetKind": "agent", "riskLevel": "safe", "requiresApproval": False, "expectedTransition": "Refresh current Agent heartbeat and source health.", "rollbackActionId": None, "copy": "刷新状态，不执行运行时命令。"},
]

SCENARIOS = [
    {"id": "six", "label": "6 Agents", "agentCount": 6, "intent": "Base review density; core states visible without scrolling."},
    {"id": "twenty", "label": "20 Agents", "agentCount": 20, "intent": "Normal team density; filters and search keep blocked agents discoverable."},
    {"id": "fifty", "label": "50 Agents", "agentCount": 50, "intent": "Stress density; compact rows stay scannable."},
    {"id": "edge", "label": "Edge Cases", "agentCount": 8, "intent": "Shows stale heartbeat, offline Agent, failed command, missing logs, cost risk, and approval block together."},
]

INTERACTION_RULES = [
    "Agents sort by statusDefinitions.sortRank, then by heartbeat recency.",
    "Collapsed Agent rows must remain single-line bars showing only Agent, status, task short name, heartbeat, and the expand affordance; no Agent row is expanded by default.",
    "Clicking an Agent row selects it, expands inline context, and syncs the detail drawer.",
    "Blocked and failed Agents must stay discoverable within the first visible rows.",
    "Filters never hide the active detail drawer until a new Agent is selected.",
    "If the active Agent is not in the filtered row set, the detail drawer must show a filtered-detail warning instead of clearing context.",
    "Search matches Agent name, task, queue, workspace, status reason, and latest event.",
    "Runtime Snapshot, Source Health, privacy mode, cost risk, and governance signals summarize fleet operations above the row list.",
    "Agent command dock exposes prototype actions only; real execution must pass approval and quality gates.",
    "Privacy mode hides raw prompts, secrets, and full commands by default.",
]

STATUS_MAP = {
    "waiting_approval": "blocked",
    "command_failed": "failed",
    "running": "running",
    "recovering": "recovering",
    "idle": "idle",
    "missing": "offline",
}


def read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def load_sources(fixtures_dir: Path = FIXTURES) -> dict[str, Any]:
    return {
        "openclaw": read_json(fixtures_dir / "openclaw_agents.json"),
        "codex": read_json(fixtures_dir / "codex_sessions.json"),
        "local": read_json(fixtures_dir / "local_scanner.json"),
        "logs": read_json(fixtures_dir / "logs_source.json"),
    }


def seconds_since(timestamp: str) -> int:
    seen_at = datetime.fromisoformat(timestamp)
    return max(0, int((SNAPSHOT_DT - seen_at).total_seconds()))


def heartbeat(last_seen_at: str) -> dict[str, Any]:
    seconds = seconds_since(last_seen_at)
    return {
        "lastSeenAt": last_seen_at,
        "secondsAgo": seconds,
        "stale": seconds >= 30,
        "offline": seconds >= 90,
    }


def task_from_source(source_task: dict[str, Any], owner_agent_id: str, evidence_event_ids: list[str]) -> dict[str, Any]:
    return {
        "id": source_task["id"],
        "title": source_task["title"],
        "state": source_task["state"],
        "priority": source_task["priority"],
        "ownerAgentId": owner_agent_id,
        "queue": source_task["queue"],
        "phase": source_task["phase"],
        "blockedReason": source_task["blockedReason"],
        "requiresApproval": source_task["requiresApproval"],
        "evidenceEventIds": evidence_event_ids,
        "nextActionId": source_task["nextActionId"],
    }


def agent_from_openclaw(item: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any] | None]:
    agent_id = item["sourceAgentId"]
    status = STATUS_MAP[item["status"]]
    source_task = item.get("currentTask")
    task = None
    evidence_ids = [item["lastEventId"]]
    if agent_id == "router":
        evidence_ids.append("evt-log-missing")
    if source_task:
        task = task_from_source(source_task, agent_id, evidence_ids)
    return (
        {
            "id": agent_id,
            "name": item["displayName"],
            "provider": "openclaw",
            "status": status,
            "statusReason": item["statusReason"],
            "currentTaskId": source_task["id"] if source_task else None,
            "heartbeat": heartbeat(item["lastHeartbeatAt"]),
            "workspace": item["workspace"],
            "capabilities": item["capabilities"],
            "runtime": {
                "runtimeMinutes": item["toolCallSummary"]["runtimeMinutes"],
                "toolCalls": item["toolCallSummary"]["toolCalls"],
                "successCalls": item["toolCallSummary"]["successCalls"],
                "failureCalls": item["toolCallSummary"]["failureCalls"],
            },
            "spend": item["spend"],
            "lastEventId": item["lastEventId"],
            "allowedActionIds": item["allowedActions"],
        },
        task,
    )


def agent_from_codex(item: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    agent_id = item["sessionId"]
    event_id = item["lastEventId"]
    task = task_from_source(item["currentTask"], agent_id, [event_id])
    agent = {
        "id": agent_id,
        "name": item["displayName"],
        "provider": "codex",
        "status": item["status"],
        "statusReason": item["statusReason"],
        "currentTaskId": task["id"],
        "heartbeat": heartbeat(item["lastActivityAt"]),
        "workspace": item["workspace"],
        "capabilities": item["capabilities"],
        "runtime": {"runtimeMinutes": item["runtimeMinutes"], "toolCalls": item["toolCalls"], "successCalls": item["successCalls"], "failureCalls": item["failureCalls"]},
        "spend": {"tokens": item["tokens"], "costUsd": item["costUsd"], "thresholdState": "normal"},
        "lastEventId": event_id,
        "allowedActionIds": item["allowedActions"],
    }
    return agent, task


def agent_from_local(item: dict[str, Any]) -> tuple[dict[str, Any], dict[str, Any]]:
    agent_id = item["agentId"]
    source_task = item["currentTask"]
    event_id = "evt-agent-offline"
    task = task_from_source(source_task, agent_id, [event_id])
    return (
        {
            "id": agent_id,
            "name": item["displayName"],
            "provider": "local",
            "status": "offline",
            "statusReason": "；".join(item["scannerWarnings"]),
            "currentTaskId": source_task["id"],
            "heartbeat": heartbeat(item["lastSeenAt"]),
            "workspace": source_task["queue"],
            "capabilities": ["ops", "monitoring"],
            "runtime": {"runtimeMinutes": item["runtimeMinutes"], "toolCalls": item["toolCalls"], "successCalls": item["successCalls"], "failureCalls": item["failureCalls"]},
            "spend": {"tokens": item["tokens"], "costUsd": item["costUsd"], "thresholdState": "normal"},
            "lastEventId": event_id,
            "allowedActionIds": ["reconnect-agent", "open-logs"],
        },
        task,
    )


def event_from_log(item: dict[str, Any]) -> dict[str, Any]:
    evidence = item["evidenceSummary"] if item["available"] else ""
    return {
        "id": item["eventId"],
        "type": item["type"],
        "severity": item["severity"],
        "timestamp": SNAPSHOT_TIME,
        "actorId": item["actorId"],
        "targetType": item["targetType"],
        "targetId": item["targetId"],
        "summary": item["summary"],
        "evidence": evidence,
    }


def build_cost_summary(agents: list[dict[str, Any]]) -> dict[str, Any]:
    tokens = sum(agent["spend"]["tokens"] for agent in agents)
    cost = round(sum(agent["spend"]["costUsd"] for agent in agents), 2)
    threshold = 4.0
    return {
        "tokensToday": tokens,
        "costUsdToday": cost,
        "thresholdUsd": threshold,
        "thresholdState": "risk" if cost > threshold else "normal",
        "riskReason": "今日成本超过 V4.8 mock 阈值" if cost > threshold else "今日成本低于 V4.8 mock 阈值",
    }


def build_governance_signals(agents: list[dict[str, Any]], tasks: list[dict[str, Any]], events: list[dict[str, Any]], cost_summary: dict[str, Any]) -> list[dict[str, str]]:
    signals: list[dict[str, str]] = []
    if any(task["requiresApproval"] for task in tasks):
        signals.append({"state": "warn", "title": "审批未处理", "body": "SCOUT 需要 owner approval 后才能继续。"})
    if any(agent["status"] == "offline" for agent in agents):
        signals.append({"state": "risk", "title": "运行时离线", "body": "OPS-1 心跳超过 90 秒。"})
    if cost_summary["thresholdState"] == "risk":
        signals.append({"state": "risk", "title": "成本风险", "body": "今日成本超过 V4.8 mock 阈值。"})
    if any(event["type"] == "log" and not event["evidence"] for event in events):
        signals.append({"state": "warn", "title": "日志证据缺失", "body": "ROUTER 最近事件缺少完整回执。"})
    return signals


def build_runtime_snapshot(sources: dict[str, Any]) -> dict[str, Any]:
    agents: list[dict[str, Any]] = []
    tasks: list[dict[str, Any]] = []

    for item in sources["openclaw"]["agents"]:
        agent, task = agent_from_openclaw(item)
        agents.append(agent)
        if task:
            tasks.append(task)

    for item in sources["local"]["processes"]:
        agent, task = agent_from_local(item)
        agents.append(agent)
        tasks.append(task)

    for item in sources["codex"]["sessions"]:
        agent, task = agent_from_codex(item)
        agents.append(agent)
        tasks.append(task)

    events = [event_from_log(item) for item in sources["logs"]["events"]]
    cost_summary = build_cost_summary(agents)
    governance = build_governance_signals(agents, tasks, events, cost_summary)

    status_rank = {item["status"]: item["sortRank"] for item in STATUS_DEFINITIONS}
    agents.sort(key=lambda agent: (status_rank[agent["status"]], agent["heartbeat"]["secondsAgo"], agent["name"]))

    return {
        "schemaVersion": "clawperch.agent-runtime-state.v2",
        "updatedAt": SNAPSHOT_TIME,
        "purpose": "V4.8 adapter-generated runtime snapshot for validating ClawPerch Agent Mission Control source mapping before binding to real OpenClaw or Codex runtime data.",
        "refreshPolicy": {"mode": "adapter-fixture-generation", "intervalSeconds": 15, "staleAfterSeconds": 30, "offlineAfterSeconds": 90},
        "privacyMode": {"hideRawPrompt": True, "hideSecrets": True, "hideFullCommand": True, "visibleEvidence": "summaries-only"},
        "sourceHealth": {
            "openclaw": {"state": "healthy", "label": "OpenClaw Fixture Source", "latencyMs": 42},
            "codex": {"state": "healthy", "label": "Codex Fixture Source", "latencyMs": 38},
            "localScanner": {"state": "warn", "label": "Local Scanner Fixture", "latencyMs": 75},
            "logs": {"state": "degraded", "label": "Evidence Logs Fixture", "reason": "ROUTER 最近日志缺失"},
        },
        "statusDefinitions": STATUS_DEFINITIONS,
        "agents": agents,
        "tasks": tasks,
        "events": events,
        "commandTemplates": COMMAND_TEMPLATES,
        "costSummary": cost_summary,
        "governanceSignals": governance,
        "scenarioPresets": SCENARIOS,
        "interactionRules": INTERACTION_RULES,
    }


def write_runtime_snapshot(payload: dict[str, Any], output_path: Path = OUTPUT) -> None:
    output_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    payload = build_runtime_snapshot(load_sources())
    write_runtime_snapshot(payload)
    print(f"Wrote {OUTPUT.relative_to(ROOT)} from runtime_adapter fixtures")


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Run adapter tests**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
```

Expected output:

```text
Runtime Adapter verification passed
```

- [ ] **Step 3: Regenerate Runtime Snapshot**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
```

Expected output:

```text
Wrote agent_runtime_state.json from runtime_adapter fixtures
```

- [ ] **Step 4: Verify generated JSON still satisfies V4.7 contract**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

Expected output:

```text
Interactive Agent Fleet verification passed
```

- [ ] **Step 5: Compile the generator**

Run:

```bash
python3 -m py_compile docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
```

Expected: command exits with status 0 and no output.

- [ ] **Step 6: Commit generator implementation**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json
git commit -m "feat: 生成 ClawPerch V4.8 运行时快照" -m "新增 Runtime Adapter 生成器，将 OpenClaw、Codex、本地扫描器和日志 fixtures 归一化为 clawperch.agent-runtime-state.v2。" -m "生成后的 agent_runtime_state.json 继续覆盖心跳延迟、离线 Agent、命令失败、日志证据缺失、成本风险和审批阻塞。" -m "验证：test_runtime_adapter.py 通过；generate_runtime_state.py 通过；verify_interactive_agent_fleet.py 通过；py_compile 通过。"
```

## Task 3: Wire Adapter Checks into Verifier and Documentation

**Files:**
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
- Modify: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`
- Modify: `docs/prototypes/clawperch-sci-fi-v4/README.md`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`

- [ ] **Step 1: Add adapter paths and README markers to verifier**

In `verify_interactive_agent_fleet.py`, below existing path constants, add:

```python
ADAPTER = ROOT / "runtime_adapter"
ADAPTER_GENERATOR = ADAPTER / "generate_runtime_state.py"
ADAPTER_TEST = ADAPTER / "test_runtime_adapter.py"
ADAPTER_FIXTURES = ADAPTER / "fixtures"
```

Update `assert_readme` markers to include:

```python
"V4.8 Runtime Adapter",
"runtime_adapter/generate_runtime_state.py",
"runtime_adapter/test_runtime_adapter.py",
"adapter-generated",
```

- [ ] **Step 2: Add adapter consistency assertion**

In `verify_interactive_agent_fleet.py`, add this function above `main`:

```python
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
```

Update `main` to call `assert_adapter()` after `assert_contract()` and before `assert_readme()`:

```python
def main() -> None:
    assert_html()
    assert_contract()
    assert_adapter()
    assert_readme()
    print("Interactive Agent Fleet verification passed")
```

- [ ] **Step 3: Document adapter spike in interactive README**

In `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md`, after the V4.7 Runtime Contract section, add:

```markdown
## V4.8 Runtime Adapter

V4.8 将 `agent_runtime_state.json` 从手写 mock 推进为 adapter-generated Runtime Snapshot。`runtime_adapter/fixtures/` 中的 OpenClaw、Codex、本地扫描器和日志 source fixtures 会通过 `runtime_adapter/generate_runtime_state.py` 归一化为 `clawperch.agent-runtime-state.v2`。

运行顺序：

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
```

边界：

- 只使用 fake/local fixtures，不连接真实 OpenClaw API 或 Codex session store。
- Adapter 负责隐私清洗；UI 不展示 raw prompt、secret 或完整 shell command。
- 桌面壳选型仍保持开放，V4.8 只验证数据接入边界。
```

- [ ] **Step 4: Document V4.8 in main V4 README**

In `docs/prototypes/clawperch-sci-fi-v4/README.md`, near the existing V4.7 note, add:

```markdown
V4.8 新增 Runtime Adapter spike：`interactive-agent-fleet/runtime_adapter/` 使用 fake/local source fixtures 生成 `clawperch.agent-runtime-state.v2`，让互动原型先验证 OpenClaw / Codex / local scanner / logs source 的归一化边界，而不是直接进入桌面 app 实现。
```

In the verification command block, add:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
```

- [ ] **Step 5: Run adapter and prototype verification**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
```

Expected outputs:

```text
Runtime Adapter verification passed
Wrote agent_runtime_state.json from runtime_adapter fixtures
Interactive Agent Fleet verification passed
V4 prototype verification passed
```

- [ ] **Step 6: Commit verifier and docs**

Run:

```bash
git add docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/README.md docs/prototypes/clawperch-sci-fi-v4/README.md
git commit -m "docs: 记录 ClawPerch V4.8 adapter 验证入口" -m "将互动原型 README 和 V4 README 更新为 adapter-generated Runtime Snapshot 工作流，并让 verifier 检查 runtime_adapter 生成器、测试和文档标记。" -m "验证：test_runtime_adapter.py 通过；generate_runtime_state.py 通过；verify_interactive_agent_fleet.py 通过；verify_sci_fi_v4.py 通过。"
```

## Task 4: Final V4.8 Verification and Review Notes

**Files:**
- Modify: `tasks/todo.md`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py`
- Test: `docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py`
- Test: `docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py`

- [ ] **Step 1: Mark V4.8 implementation items complete**

In `tasks/todo.md`, under `# ClawPerch V4.8 Runtime Adapter Spike` `## Plan`, mark these items complete:

```markdown
- [x] Add fake/local runtime source fixtures and failing adapter tests.
- [x] Implement the Runtime Adapter generator and regenerate `agent_runtime_state.json`.
- [x] Wire adapter generation into verifier and documentation.
- [x] Run final verification and commit the V4.8 adapter spike.
```

- [ ] **Step 2: Add final V4.8 review notes**

Under the V4.8 `## Review`, add:

```markdown
- V4.8 keeps the project in prototype/spike mode while moving `agent_runtime_state.json` from hand-maintained mock data to adapter-generated Runtime Snapshot output.
- The adapter fixtures cover OpenClaw Agents, Codex session state, local scanner heartbeat/offline status, and logs/evidence availability.
- The adapter tests prove source mapping, edge-case coverage, generated output stability, and privacy cleaning before the prototype verifier runs.
- Final verification covered adapter tests, adapter generation, interactive verifier, V4 verifier, Python compile, JavaScript syntax extraction check, and git diff whitespace check.
```

- [ ] **Step 3: Run full verification**

Run:

```bash
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py
python3 docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 docs/prototypes/clawperch-sci-fi-v4/verify_sci_fi_v4.py
python3 -m py_compile docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/generate_runtime_state.py docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/runtime_adapter/test_runtime_adapter.py docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/verify_interactive_agent_fleet.py
python3 - <<'PY'
from pathlib import Path
html = Path('docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/index.html').read_text(encoding='utf-8')
start = html.index('<script>') + len('<script>')
end = html.index('</script>', start)
Path('/tmp/clawperch-v48-index.js').write_text(html[start:end], encoding='utf-8')
PY
node --check /tmp/clawperch-v48-index.js
git diff --check main...HEAD
```

Expected outputs:

```text
Runtime Adapter verification passed
Wrote agent_runtime_state.json from runtime_adapter fixtures
Interactive Agent Fleet verification passed
V4 prototype verification passed
```

The `py_compile`, `node --check`, and `git diff --check` commands should exit with status 0 and no output.

- [ ] **Step 4: Commit final V4.8 review notes**

Run:

```bash
git add tasks/todo.md
git commit -m "docs: 记录 ClawPerch V4.8 adapter spike 结果" -m "更新 tasks/todo.md，记录 Runtime Adapter spike 已完成、生成物来源、source fixture 覆盖和最终验证结果。" -m "验证：完整 V4.8 验证链路通过，包括 adapter tests、adapter generation、interactive verifier、V4 verifier、py_compile、node --check 和 git diff --check。"
```
