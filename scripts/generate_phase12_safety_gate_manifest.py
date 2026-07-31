#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUTPUT_DIR = ROOT / "apps" / "desktop" / "e2e" / ".artifacts" / "safety-gates"
SCHEMA_VERSION = "clawperch.safety-gate-manifest.v1"

GATES: dict[str, tuple[str, list[str]]] = {
    "phase13": ("phase13-ci-safety-refresh", ["pnpm", "verify:phase13-ci-safety-refresh-gate"]),
    "phase12": ("phase12-safety-manifest", ["pnpm", "verify:phase12-safety-manifest-gate"]),
    "phase11": ("phase11-age-retention", ["pnpm", "verify:phase11-age-retention-gate"]),
    "phase10": ("phase10-ci-gate", ["pnpm", "verify:phase10-ci-gate"]),
    "phase9": ("phase9-diagnostics", ["pnpm", "verify:phase9-diagnostics-gate"]),
    "phase8": ("phase8-release", ["pnpm", "verify:phase8-release-gate"]),
}

BLOCKED_SCOPES = {
    "logsIngestion": "blocked",
    "localGuardedMutations": "blocked",
    "dangerousCommands": "blocked",
    "broadScannerAccess": "blocked",
    "newRetentionBehavior": "blocked",
    "rawProviderPayloadPersistence": "blocked",
}

REDACTION = {
    "rawCommandOutputRetained": False,
    "rawProviderPayloadRetained": False,
    "localPathsRetained": False,
    "promptsRetained": False,
    "logsRetained": False,
    "adapterStdoutStderrRetained": False,
    "scannerFileContentsRetained": False,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a sanitized ClawPerch Phase 12 safety-gate evidence manifest."
    )
    parser.add_argument(
        "--gates",
        default="phase13,phase12,phase11,phase10,phase9,phase8",
        help="Comma-separated allowlisted gate IDs to include.",
    )
    parser.add_argument(
        "--output-dir",
        default=str(DEFAULT_OUTPUT_DIR.relative_to(ROOT)),
        help="Directory for generated JSON and Markdown artifacts.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Write a manifest with skipped gate statuses without running heavy gates.",
    )
    parser.add_argument(
        "--fail-fast",
        action="store_true",
        help="Stop after the first failed gate.",
    )
    return parser.parse_args()


def parse_gate_keys(raw_gates: str) -> list[str]:
    gate_keys = [gate.strip() for gate in raw_gates.split(",") if gate.strip()]
    if not gate_keys:
        raise SystemExit("At least one Phase 12 gate must be selected.")

    unknown = [gate for gate in gate_keys if gate not in GATES]
    if unknown:
        allowed = ", ".join(sorted(GATES))
        raise SystemExit(f"Unknown Phase 12 gate ID(s): {', '.join(unknown)}. Allowed: {allowed}")

    return gate_keys


def git_value(command: list[str], fallback: str) -> str:
    try:
        completed = subprocess.run(
            command,
            cwd=ROOT,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except subprocess.SubprocessError:
        return fallback

    value = completed.stdout.strip()
    return value or fallback


def command_label(command: list[str]) -> str:
    return " ".join(command)


def run_gate(gate_key: str, *, dry_run: bool) -> dict[str, object]:
    gate_id, command = GATES[gate_key]
    started = time.monotonic()

    if dry_run:
        return {
            "id": gate_id,
            "command": command_label(command),
            "status": "skipped",
            "durationMs": 0,
        }

    completed = subprocess.run(
        command,
        cwd=ROOT,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        check=False,
    )
    duration_ms = round((time.monotonic() - started) * 1000)
    status = "passed" if completed.returncode == 0 else "failed"
    return {
        "id": gate_id,
        "command": command_label(command),
        "status": status,
        "durationMs": duration_ms,
        "exitCode": completed.returncode,
    }


def build_manifest(gates: list[dict[str, object]]) -> dict[str, object]:
    return {
        "schemaVersion": SCHEMA_VERSION,
        "generatedAt": datetime.now(timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z"),
        "repository": {
            "branch": git_value(["git", "branch", "--show-current"], "detached"),
            "commit": git_value(["git", "rev-parse", "--short", "HEAD"], "unknown"),
        },
        "gates": gates,
        "blockedScopes": BLOCKED_SCOPES,
        "redaction": REDACTION,
        "artifacts": {
            "json": "safety-gate-manifest.json",
            "markdown": "safety-gate-manifest.md",
        },
    }


def markdown_report(manifest: dict[str, object]) -> str:
    repository = manifest["repository"]
    assert isinstance(repository, dict)
    gates = manifest["gates"]
    assert isinstance(gates, list)
    blocked_scopes = manifest["blockedScopes"]
    assert isinstance(blocked_scopes, dict)
    redaction = manifest["redaction"]
    assert isinstance(redaction, dict)

    lines = [
        "# ClawPerch Phase 12 Safety Gate Evidence Manifest",
        "",
        f"- Schema version: `{manifest['schemaVersion']}`",
        f"- Generated at: `{manifest['generatedAt']}`",
        f"- Branch: `{repository['branch']}`",
        f"- Commit: `{repository['commit']}`",
        "",
        "## Gate Outcomes",
        "",
        "| Gate | Command label | Status | Duration ms |",
        "| --- | --- | --- | ---: |",
    ]

    for gate in gates:
        assert isinstance(gate, dict)
        lines.append(
            f"| `{gate['id']}` | `{gate['command']}` | `{gate['status']}` | {gate['durationMs']} |"
        )

    lines.extend(
        [
            "",
            "## Blocked Scopes",
            "",
        ]
    )
    for scope, status in blocked_scopes.items():
        lines.append(f"- `{scope}`: `{status}`")

    lines.extend(
        [
            "",
            "## Redaction",
            "",
            f"- Raw command output retained: {str(redaction['rawCommandOutputRetained']).lower()}",
            f"- Raw provider payload retained: {str(redaction['rawProviderPayloadRetained']).lower()}",
            f"- Local paths retained: {str(redaction['localPathsRetained']).lower()}",
            f"- Prompts retained: {str(redaction['promptsRetained']).lower()}",
            f"- Logs retained: {str(redaction['logsRetained']).lower()}",
            f"- Adapter stdout/stderr retained: {str(redaction['adapterStdoutStderrRetained']).lower()}",
            f"- Scanner file contents retained: {str(redaction['scannerFileContentsRetained']).lower()}",
            "",
        ]
    )
    return "\n".join(lines)


def write_manifest(output_dir: Path, manifest: dict[str, object]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "safety-gate-manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=True, indent=2) + "\n",
        encoding="utf-8",
    )
    (output_dir / "safety-gate-manifest.md").write_text(markdown_report(manifest), encoding="utf-8")


def main() -> int:
    args = parse_args()
    gate_keys = parse_gate_keys(args.gates)
    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = ROOT / output_dir

    gates: list[dict[str, object]] = []
    failed = False
    for gate_key in gate_keys:
        gate = run_gate(gate_key, dry_run=args.dry_run)
        gates.append(gate)
        if gate["status"] == "failed":
            failed = True
            if args.fail_fast:
                break

    manifest = build_manifest(gates)
    write_manifest(output_dir, manifest)

    if failed:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
