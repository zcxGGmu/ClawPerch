#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs" / "release" / "clawperch-v5-safety-gate-index.json"
OUTPUT = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"

GENERATED_BY = "scripts/generate_phase18_release_readiness_metadata.py"
SYNC_MODE_LABEL = "静态同步版本 clawperch.release-readiness.generated.v1"

GATE_LABELS = {
    "phase16-safety-index": "Phase 16 / Safety gate index",
    "phase15-safety-handoff": "Phase 15 / Safety handoff freshness",
    "phase14-safety-chain": "Phase 14 / Safety evidence chain",
    "phase13-ci-safety-refresh": "Phase 13 / CI safety refresh",
    "phase12-safety-manifest": "Phase 12 / Safety manifest",
    "phase11-age-retention": "Phase 11 / Age retention",
    "phase10-ci-gate": "Phase 10 / CI gate",
    "phase9-diagnostics": "Phase 9 / Diagnostic retention",
    "phase8-release": "Phase 8 / Read-only real-source",
}

BLOCKED_SCOPE_LABELS = {
    "logsIngestion": "logs ingestion 阻止",
    "localGuardedMutations": "local-guarded mutations 阻止",
    "dangerousCommands": "dangerous commands 阻止",
    "broadScannerAccess": "broad scanner access 阻止",
    "newRetentionBehavior": "new retention behavior 阻止",
    "rawProviderPayloadPersistence": "raw provider payload persistence 阻止",
    "rawCommandOutputRetention": "raw command output retention 阻止",
    "ciArtifactUpload": "CI artifact upload 阻止",
}

REDACTION_LABELS = {
    "rawCommandOutputRetained": "raw command output 未保留",
    "rawProviderPayloadRetained": "raw provider payload 未保留",
    "localPathsRetained": "local paths 未保留",
    "promptsRetained": "prompts 未保留",
    "logsRetained": "logs 未保留",
    "adapterStdoutStderrRetained": "adapter stdout/stderr 未保留",
    "scannerFileContentsRetained": "scanner file contents 未保留",
}


def js(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def read_index() -> dict[str, Any]:
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    if not isinstance(index, dict):
        raise AssertionError("Safety gate index must be a JSON object")
    if index.get("schemaVersion") != "clawperch.safety-gate-index.v1":
        raise AssertionError("Safety gate index schema version mismatch")
    if not isinstance(index.get("updatedAt"), str):
        raise AssertionError("Safety gate index must include updatedAt")
    return index


def gate_rows(index: dict[str, Any]) -> list[dict[str, Any]]:
    gates = index.get("gates")
    if not isinstance(gates, list) or not gates:
        raise AssertionError("Safety gate index must include gates")

    rows: list[dict[str, Any]] = []
    for gate in gates:
        if not isinstance(gate, dict):
            raise AssertionError("Safety gate entries must be objects")
        gate_id = gate.get("id")
        if not isinstance(gate_id, str) or gate_id not in GATE_LABELS:
            raise AssertionError(f"Unknown safety gate id: {gate_id}")
        phase = gate.get("phase")
        command = gate.get("command")
        if not isinstance(phase, int):
            raise AssertionError(f"Safety gate {gate_id} must include integer phase")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError(f"Safety gate {gate_id} must include a safe pnpm verify command")
        rows.append({"phase": phase, "label": GATE_LABELS[gate_id], "command": command})
    return rows


def blocked_scope_labels(index: dict[str, Any]) -> list[str]:
    blocked_scopes = index.get("blockedScopes")
    if not isinstance(blocked_scopes, dict):
        raise AssertionError("Safety gate index must include blockedScopes")
    if set(blocked_scopes) != set(BLOCKED_SCOPE_LABELS):
        raise AssertionError("Safety gate index blockedScopes keys drifted")
    unblocked = [key for key, value in blocked_scopes.items() if value != "blocked"]
    if unblocked:
        raise AssertionError(f"Safety gate index contains unblocked high-risk scopes: {', '.join(unblocked)}")
    return [BLOCKED_SCOPE_LABELS[key] for key in blocked_scopes]


def redaction_labels(index: dict[str, Any]) -> list[str]:
    redaction = index.get("redaction")
    if not isinstance(redaction, dict):
        raise AssertionError("Safety gate index must include redaction")
    if set(redaction) != set(REDACTION_LABELS):
        raise AssertionError("Safety gate index redaction keys drifted")
    retained = [key for key, value in redaction.items() if value is not False]
    if retained:
        raise AssertionError(f"Safety gate index contains retained raw payload flags: {', '.join(retained)}")
    return [REDACTION_LABELS[key] for key in redaction]


def render_array(name: str, values: list[str]) -> list[str]:
    lines = [f"  {name}: ["]
    lines.extend(f"    {js(value)}," for value in values)
    lines.append("  ],")
    return lines


def render_gate_array(gates: list[dict[str, Any]]) -> list[str]:
    lines = ["  gates: ["]
    for gate in gates:
        lines.extend(
            [
                "    {",
                f"      phase: {gate['phase']},",
                f"      label: {js(str(gate['label']))},",
                f"      command: {js(str(gate['command']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_metadata(index: dict[str, Any]) -> str:
    gates = gate_rows(index)
    latest_phase = gates[0]["phase"]
    lines = [
        "// Generated by scripts/generate_phase18_release_readiness_metadata.py.",
        "// Source: docs/release/clawperch-v5-safety-gate-index.json.",
        "// Do not edit by hand; run `python3 scripts/generate_phase18_release_readiness_metadata.py`.",
        "",
        "export interface ReleaseReadinessGate {",
        "  phase: number;",
        "  label: string;",
        "  command: string;",
        "}",
        "",
        "export interface ReleaseReadinessStatus {",
        "  title: string;",
        "  body: string;",
        "  sourceLabel: string;",
        "  sourceSchemaVersion: string;",
        "  sourceUpdatedAt: string;",
        "  generatedBy: string;",
        "  syncModeLabel: string;",
        "  latestGateLabel: string;",
        "  gateCountLabel: string;",
        "  gates: ReleaseReadinessGate[];",
        "  blockedScopes: string[];",
        "  redactionFlags: string[];",
        "}",
        "",
        "export const releaseReadiness: ReleaseReadinessStatus = {",
        '  title: "发布就绪",',
        f"  body: {js(f'基于 Phase {latest_phase} 安全门禁索引的只读摘要；仅展示静态 checked-in metadata。')},",
        '  sourceLabel: "来源 docs/release/clawperch-v5-safety-gate-index.json",',
        f"  sourceSchemaVersion: {js(str(index['schemaVersion']))},",
        f"  sourceUpdatedAt: {js(str(index['updatedAt']))},",
        f"  generatedBy: {js(GENERATED_BY)},",
        f"  syncModeLabel: {js(SYNC_MODE_LABEL)},",
        f"  latestGateLabel: {js(f'最新门禁 Phase {latest_phase}')},",
        f"  gateCountLabel: {js(f'安全门禁 {len(gates)} 项')},",
        *render_gate_array(gates),
        *render_array("blockedScopes", blocked_scope_labels(index)),
        *render_array("redactionFlags", redaction_labels(index)),
        "};",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Settings release-readiness static metadata.")
    parser.add_argument("--check", action="store_true", help="Fail when generated metadata differs from the file.")
    args = parser.parse_args()

    rendered = render_metadata(read_index())
    if args.check:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.is_file() else ""
        if current != rendered:
            raise SystemExit("releaseReadiness.ts is out of sync; run the Phase 18 metadata generator.")
        print("Phase 18 release-readiness metadata is synchronized.")
        return 0

    OUTPUT.write_text(rendered, encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
