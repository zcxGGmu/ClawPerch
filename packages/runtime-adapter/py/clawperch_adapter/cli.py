from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

from .map_snapshot import build_runtime_snapshot
from .providers import ProviderReadError, SourceConfigError, load_provider_sources, load_source_config
from .sanitize import PrivacyBlockedError, assert_sanitized_output
from .summary import (
    EXIT_ADAPTER_FAILURE,
    EXIT_PRIVACY_BLOCKED,
    EXIT_SOURCE_CONFIG_INVALID,
    EXIT_SOURCE_DEGRADED,
    EXIT_SUCCESS,
    EXIT_VALIDATION_FAILED,
    AdapterRunSummary,
    summary_from_snapshot,
)


RUNTIME_MODES = {"fixture", "local-readonly"}
SOURCE_PROVIDERS = ("openclaw", "codex", "localScanner", "logs")
SOURCE_HEALTH_STATES = {"healthy", "warn", "degraded", "offline", "unknown"}
AGENT_STATUSES = {"blocked", "failed", "running", "recovering", "offline", "idle"}
COMMAND_RISK_LEVELS = {"safe", "guarded", "dangerous"}
COST_THRESHOLD_STATES = {"normal", "healthy", "warn", "risk", "critical"}


def main(argv: List[str] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command != "generate":
        return emit_summary(
            EXIT_SOURCE_CONFIG_INVALID,
            "SourceConfigInvalid",
            "unsupported adapter command",
        )

    return generate(args)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="clawperch-adapter")
    subparsers = parser.add_subparsers(dest="command", required=True)
    generate_parser = subparsers.add_parser("generate")
    generate_parser.add_argument("--sources", required=True)
    generate_parser.add_argument("--output", required=True)
    generate_parser.add_argument("--mode", required=True, choices=sorted(RUNTIME_MODES))
    generate_parser.add_argument("--privacy", required=True, choices=["strict"])
    return parser


def generate(args: argparse.Namespace) -> int:
    output_path = Path(args.output)
    try:
        config_path = Path(args.sources)
        config = load_source_config(config_path, mode=args.mode)
        sources = load_provider_sources(config_path, mode=args.mode)
        snapshot = build_runtime_snapshot(
            sources,
            mode=args.mode,
            omit_privacy_mode=bool(config.get("omitPrivacyModeForTest")),
        )
        errors = validate_runtime_snapshot(snapshot)
        if errors:
            return emit_summary(
                EXIT_VALIDATION_FAILED,
                "AdapterValidationFailed",
                f"Runtime Snapshot validation failed with {len(errors)} error(s).",
            )

        assert_sanitized_output(snapshot)
        output_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

        degraded = any(source.health_state == "degraded" for source in sources.values())
        exit_code = EXIT_SOURCE_DEGRADED if degraded else EXIT_SUCCESS
        status = "SourceDegraded" if degraded else "ok"
        message = "generated valid Runtime Snapshot with degraded source" if degraded else "generated valid Runtime Snapshot"
        print(summary_from_snapshot(exit_code, status, message, snapshot).to_json())
        return exit_code
    except PrivacyBlockedError:
        output_path.unlink(missing_ok=True)
        return emit_summary(EXIT_PRIVACY_BLOCKED, "PrivacyBlocked", "adapter blocked raw provider payload by privacy policy")
    except SourceConfigError:
        output_path.unlink(missing_ok=True)
        return emit_summary(EXIT_SOURCE_CONFIG_INVALID, "SourceConfigInvalid", "source configuration is invalid")
    except ProviderReadError:
        output_path.unlink(missing_ok=True)
        return emit_summary(EXIT_ADAPTER_FAILURE, "AdapterUnavailable", "adapter provider failed unexpectedly")
    except Exception:
        output_path.unlink(missing_ok=True)
        return emit_summary(EXIT_ADAPTER_FAILURE, "AdapterUnavailable", "adapter failed unexpectedly")


def emit_summary(exit_code: int, status: str, message: str) -> int:
    print(
        AdapterRunSummary(
            exit_code=exit_code,
            status=status,
            error_code=status,
            message=message,
        ).to_json()
    )
    return exit_code


def validate_runtime_snapshot(snapshot: Dict[str, Any]) -> List[str]:
    errors: List[str] = []
    required = [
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
    ]
    for key in required:
        if key not in snapshot:
            errors.append(f"missing required field: {key}")

    if snapshot.get("schemaVersion") != "clawperch.agent-runtime-state.v2":
        errors.append("unsupported schemaVersion")
    if snapshot.get("mode") not in RUNTIME_MODES:
        errors.append("invalid mode")
    if not isinstance(snapshot.get("updatedAt"), str) or not snapshot["updatedAt"].strip():
        errors.append("updatedAt must be a non-empty string")
    if not isinstance(snapshot.get("refreshPolicy"), dict):
        errors.append("refreshPolicy must be an object")

    validate_privacy(snapshot.get("privacyMode"), errors)
    status_set = validate_status_definitions(snapshot.get("statusDefinitions"), errors)
    validate_source_health(snapshot.get("sourceHealth"), errors)
    validate_agents(snapshot.get("agents"), status_set, errors)
    validate_events(snapshot.get("events"), errors)
    validate_command_templates(snapshot.get("commandTemplates"), snapshot.get("mode"), errors)
    validate_cost_summary(snapshot.get("costSummary"), errors)
    for key in ("tasks", "governanceSignals"):
        if not isinstance(snapshot.get(key), list):
            errors.append(f"{key} must be an array")
    return errors


def validate_privacy(value: Any, errors: List[str]) -> None:
    if not isinstance(value, dict):
        errors.append("privacyMode must be an object")
        return
    for key in ("hideRawPrompt", "hideSecrets", "hideFullCommand"):
        if value.get(key) is not True:
            errors.append(f"privacyMode.{key} must be true")
    if value.get("visibleEvidence") != "summaries-only":
        errors.append("privacyMode.visibleEvidence must be summaries-only")


def validate_status_definitions(value: Any, errors: List[str]) -> set:
    status_set = set()
    if not isinstance(value, list) or not value:
        errors.append("statusDefinitions must be a non-empty array")
        return set(AGENT_STATUSES)
    for index, item in enumerate(value):
        if not isinstance(item, dict):
            errors.append(f"statusDefinitions[{index}] must be an object")
            continue
        status = item.get("status")
        if not isinstance(status, str) or not status:
            errors.append(f"statusDefinitions[{index}].status must be a non-empty string")
        else:
            status_set.add(status)
            if status not in AGENT_STATUSES:
                errors.append(f"statusDefinitions[{index}].status is not supported")
        if not isinstance(item.get("sortRank"), (int, float)):
            errors.append(f"statusDefinitions[{index}].sortRank must be a number")
    return status_set


def validate_source_health(value: Any, errors: List[str]) -> None:
    if not isinstance(value, dict):
        errors.append("sourceHealth must be an object")
        return
    for provider in SOURCE_PROVIDERS:
        health = value.get(provider)
        if not isinstance(health, dict):
            errors.append(f"sourceHealth.{provider} is required")
            continue
        if health.get("state") not in SOURCE_HEALTH_STATES:
            errors.append(f"sourceHealth.{provider}.state is invalid")
        if not isinstance(health.get("label"), str) or not health["label"].strip():
            errors.append(f"sourceHealth.{provider}.label must be a non-empty string")


def validate_agents(value: Any, status_set: set, errors: List[str]) -> None:
    if not isinstance(value, list) or not value:
        errors.append("agents must be a non-empty array")
        return
    for index, agent in enumerate(value):
        if not isinstance(agent, dict):
            errors.append(f"agents[{index}] must be an object")
            continue
        if not isinstance(agent.get("id"), str) or not agent["id"].strip():
            errors.append(f"agents[{index}].id must be a non-empty string")
        if not isinstance(agent.get("name"), str) or not agent["name"].strip():
            errors.append(f"agents[{index}].name must be a non-empty string")
        if agent.get("status") not in status_set:
            errors.append(f"agents[{index}].status is not defined in statusDefinitions")
        heartbeat = agent.get("heartbeat")
        if not isinstance(heartbeat, dict):
            errors.append(f"agents[{index}].heartbeat must be an object")
            continue
        if not isinstance(heartbeat.get("lastSeenAt"), str) or not heartbeat["lastSeenAt"].strip():
            errors.append(f"agents[{index}].heartbeat.lastSeenAt must be a non-empty string")
        if not isinstance(heartbeat.get("secondsAgo"), (int, float)):
            errors.append(f"agents[{index}].heartbeat.secondsAgo must be a number")
        if not isinstance(heartbeat.get("stale"), bool):
            errors.append(f"agents[{index}].heartbeat.stale must be boolean")
        if not isinstance(heartbeat.get("offline"), bool):
            errors.append(f"agents[{index}].heartbeat.offline must be boolean")


def validate_events(value: Any, errors: List[str]) -> None:
    if not isinstance(value, list):
        errors.append("events must be an array")
        return
    for index, event in enumerate(value):
        if not isinstance(event, dict):
            errors.append(f"events[{index}] must be an object")
            continue
        if not isinstance(event.get("id"), str) or not event["id"].strip():
            errors.append(f"events[{index}].id must be a non-empty string")
        if not isinstance(event.get("summary"), str) or not event["summary"].strip():
            errors.append(f"events[{index}].summary must be a non-empty string")


def validate_command_templates(value: Any, mode: Any, errors: List[str]) -> None:
    if not isinstance(value, list):
        errors.append("commandTemplates must be an array")
        return
    for index, command in enumerate(value):
        if not isinstance(command, dict):
            errors.append(f"commandTemplates[{index}] must be an object")
            continue
        if not isinstance(command.get("id"), str) or not command["id"].strip():
            errors.append(f"commandTemplates[{index}].id must be a non-empty string")
        if command.get("riskLevel") not in COMMAND_RISK_LEVELS:
            errors.append(f"commandTemplates[{index}].riskLevel is invalid")
        if not isinstance(command.get("requiresApproval"), bool):
            errors.append(f"commandTemplates[{index}].requiresApproval must be boolean")
        is_dangerous = command.get("riskLevel") == "dangerous"
        is_executable = command.get("enabled") is True or command.get("executable") is True or command.get("canExecute") is True
        if (mode is None or mode == "fixture") and is_dangerous and is_executable:
            errors.append(f"commandTemplates[{index}] dangerous command cannot be executable in fixture mode")


def validate_cost_summary(value: Any, errors: List[str]) -> None:
    if not isinstance(value, dict):
        errors.append("costSummary must be an object")
        return
    for key in ("tokensToday", "costUsdToday", "thresholdUsd"):
        if not isinstance(value.get(key), (int, float)):
            errors.append(f"costSummary.{key} must be a number")
    if value.get("thresholdState") not in COST_THRESHOLD_STATES:
        errors.append("costSummary.thresholdState is invalid")


if __name__ == "__main__":
    raise SystemExit(main())
