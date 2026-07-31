from __future__ import annotations

from datetime import datetime
from typing import Any, Dict, List, Tuple

from .providers import ProviderSource


SNAPSHOT_TIME = "2026-07-23T16:45:00+08:00"
SNAPSHOT_DT = datetime.fromisoformat(SNAPSHOT_TIME)
SNAPSHOT_ID = "fixture-2026-07-23T16:45:00+08:00"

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


def build_runtime_snapshot(
    sources: Dict[str, ProviderSource],
    mode: str = "fixture",
    omit_privacy_mode: bool = False,
) -> Dict[str, Any]:
    agents: List[Dict[str, Any]] = []
    tasks: List[Dict[str, Any]] = []

    openclaw_source = sources.get("openclaw")
    if openclaw_source and openclaw_source.enabled:
        for item in openclaw_source.payload["agents"]:
            agent, task = agent_from_openclaw(item)
            agents.append(agent)
            if task:
                tasks.append(task)

    local_source = sources.get("localScanner")
    if local_source and local_source.enabled:
        for item in local_source.payload["processes"]:
            agent, task = agent_from_local(item)
            agents.append(agent)
            tasks.append(task)

    codex_source = sources.get("codex")
    if codex_source and codex_source.enabled:
        for item in codex_source.payload["sessions"]:
            agent, task = agent_from_codex(item)
            agents.append(agent)
            tasks.append(task)

    logs_source = sources.get("logs")
    events = [event_from_log(item) for item in logs_source.payload["events"]] if logs_source and logs_source.enabled else []
    cost_summary = build_cost_summary(agents)
    governance = build_governance_signals(agents, tasks, events, cost_summary)
    status_rank = {item["status"]: item["sortRank"] for item in STATUS_DEFINITIONS}
    agents.sort(key=lambda agent: (status_rank[agent["status"]], agent["heartbeat"]["secondsAgo"], agent["name"]))

    snapshot = {
        "schemaVersion": "clawperch.agent-runtime-state.v2",
        "snapshotId": SNAPSHOT_ID,
        "mode": mode,
        "updatedAt": SNAPSHOT_TIME,
        "purpose": "V5 adapter package generated runtime snapshot for ClawPerch Agent Mission Control fixture mode.",
        "refreshPolicy": {"mode": "adapter-fixture-generation", "intervalSeconds": 15, "staleAfterSeconds": 30, "offlineAfterSeconds": 90},
        "privacyMode": {"hideRawPrompt": True, "hideSecrets": True, "hideFullCommand": True, "visibleEvidence": "summaries-only"},
        "sourceHealth": build_source_health(sources),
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
    if omit_privacy_mode:
        del snapshot["privacyMode"]
    return snapshot


def seconds_since(timestamp: str) -> int:
    seen_at = datetime.fromisoformat(timestamp)
    return max(0, int((SNAPSHOT_DT - seen_at).total_seconds()))


def heartbeat(last_seen_at: str) -> Dict[str, Any]:
    seconds = seconds_since(last_seen_at)
    return {
        "lastSeenAt": last_seen_at,
        "secondsAgo": seconds,
        "stale": seconds >= 30,
        "offline": seconds >= 90,
    }


def task_from_source(source_task: Dict[str, Any], owner_agent_id: str, evidence_event_ids: List[str]) -> Dict[str, Any]:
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


def agent_from_openclaw(item: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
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


def agent_from_codex(item: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    agent_id = item["sessionId"]
    event_id = item["lastEventId"]
    task = task_from_source(item["currentTask"], agent_id, [event_id])
    return (
        {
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
        },
        task,
    )


def agent_from_local(item: Dict[str, Any]) -> Tuple[Dict[str, Any], Dict[str, Any]]:
    agent_id = item["agentId"]
    source_task = item["currentTask"]
    event_id = "evt-agent-offline"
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
        task_from_source(source_task, agent_id, [event_id]),
    )


def event_from_log(item: Dict[str, Any]) -> Dict[str, Any]:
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


def build_cost_summary(agents: List[Dict[str, Any]]) -> Dict[str, Any]:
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


def build_governance_signals(
    agents: List[Dict[str, Any]],
    tasks: List[Dict[str, Any]],
    events: List[Dict[str, Any]],
    cost_summary: Dict[str, Any],
) -> List[Dict[str, str]]:
    signals: List[Dict[str, str]] = []
    if any(task["requiresApproval"] for task in tasks):
        signals.append({"state": "warn", "title": "审批未处理", "body": "SCOUT 需要 owner approval 后才能继续。"})
    if any(agent["status"] == "offline" for agent in agents):
        signals.append({"state": "risk", "title": "运行时离线", "body": "OPS-1 心跳超过 90 秒。"})
    if cost_summary["thresholdState"] == "risk":
        signals.append({"state": "risk", "title": "成本风险", "body": "今日成本超过 V4.8 mock 阈值。"})
    if any(event["type"] == "log" and not event["evidence"] for event in events):
        signals.append({"state": "warn", "title": "日志证据缺失", "body": "ROUTER 最近事件缺少完整回执。"})
    return signals


def build_source_health(sources: Dict[str, ProviderSource]) -> Dict[str, Dict[str, Any]]:
    health = {
        "openclaw": {"state": "healthy", "label": "OpenClaw Fixture Source", "latencyMs": 42},
        "codex": {"state": "healthy", "label": "Codex Fixture Source", "latencyMs": 38},
        "localScanner": {"state": "warn", "label": "Local Scanner Fixture", "latencyMs": 75},
        "logs": {"state": "degraded", "label": "Evidence Logs Fixture", "reason": "ROUTER 最近日志缺失"},
    }
    for provider_name, source in sources.items():
        if not source.enabled:
            health[provider_name] = {
                "state": "unknown",
                "label": f"{health[provider_name]['label']} disabled",
                "reason": source.health_reason,
            }
            continue
        if provider_name == "localScanner" and source.payload.get("providerKind") == "local-scanner-readonly":
            health[provider_name] = {
                "state": source.health_state,
                "label": "Local Scanner Read-Only Source",
                "reason": source.health_reason,
            }
            continue
        if source.health_state == "degraded":
            health[provider_name] = {
                "state": "degraded",
                "label": health[provider_name]["label"],
                "reason": source.health_reason or "fixture provider degraded",
            }
    return health
