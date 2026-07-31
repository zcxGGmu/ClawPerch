from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Dict

from .sanitize import sanitize_message


EXIT_SUCCESS = 0
EXIT_SOURCE_DEGRADED = 10
EXIT_VALIDATION_FAILED = 20
EXIT_PRIVACY_BLOCKED = 30
EXIT_SOURCE_CONFIG_INVALID = 40
EXIT_ADAPTER_FAILURE = 50


@dataclass
class AdapterRunSummary:
    exit_code: int
    status: str
    message: str
    agent_count: int = 0
    task_count: int = 0
    event_count: int = 0
    source_states: Dict[str, str] = field(default_factory=dict)
    error_code: str = ""

    def to_dict(self) -> Dict[str, Any]:
        return {
            "exitCode": self.exit_code,
            "status": self.status,
            "errorCode": self.error_code,
            "message": sanitize_message(self.message),
            "agentCount": self.agent_count,
            "taskCount": self.task_count,
            "eventCount": self.event_count,
            "sourceStates": self.source_states,
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, sort_keys=True)


def summary_from_snapshot(exit_code: int, status: str, message: str, snapshot: Dict[str, Any]) -> AdapterRunSummary:
    return AdapterRunSummary(
        exit_code=exit_code,
        status=status,
        error_code="" if exit_code in {EXIT_SUCCESS, EXIT_SOURCE_DEGRADED} else status,
        message=message,
        agent_count=len(snapshot.get("agents", [])),
        task_count=len(snapshot.get("tasks", [])),
        event_count=len(snapshot.get("events", [])),
        source_states={
            provider: health.get("state", "unknown")
            for provider, health in snapshot.get("sourceHealth", {}).items()
            if isinstance(health, dict)
        },
    )
