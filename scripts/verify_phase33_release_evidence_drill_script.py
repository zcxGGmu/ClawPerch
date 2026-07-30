#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
README = ROOT / "README.md"
TODO = ROOT / "tasks" / "todo.md"
CHECKLIST = ROOT / "tasks" / "clawperch-v5-development-checklist.md"
NEXT_STARTUP = ROOT / "tasks" / "next-startup-prompt.md"
INDEX = ROOT / "docs" / "release" / "clawperch-v5-safety-gate-index.json"
ESCALATION_MATRIX = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-escalation-matrix.json"
DRILL_SCRIPT = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-drill-script.json"
ADR = ROOT / "docs" / "architecture" / "adr-0030-release-evidence-drill-script.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-30-clawperch-v5-release-evidence-drill-script-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-30-clawperch-v5-phase33-release-evidence-drill-script.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase33_release_evidence_drill_script.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE32_VERIFIER = ROOT / "scripts" / "verify_phase32_release_evidence_escalation_matrix.py"
PHASE31_VERIFIER = ROOT / "scripts" / "verify_phase31_release_evidence_review_sequence.py"
PHASE30_VERIFIER = ROOT / "scripts" / "verify_phase30_release_evidence_acceptance_checklist.py"
PHASE29_VERIFIER = ROOT / "scripts" / "verify_phase29_release_evidence_coverage_matrix.py"
PHASE28_VERIFIER = ROOT / "scripts" / "verify_phase28_release_evidence_catalog.py"
PHASE27_VERIFIER = ROOT / "scripts" / "verify_phase27_release_readiness_glossary.py"
PHASE26_VERIFIER = ROOT / "scripts" / "verify_phase26_release_troubleshooting_index.py"
PHASE25_VERIFIER = ROOT / "scripts" / "verify_phase25_release_operator_runbook.py"
PHASE24_VERIFIER = ROOT / "scripts" / "verify_phase24_release_decision_summary.py"
PHASE23_VERIFIER = ROOT / "scripts" / "verify_phase23_release_risk_register.py"
PHASE22_VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase33_release_evidence_drill_script.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase33-release-evidence-drill-script-gate",
    "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_DRILL_ITEMS = [
    {
        "id": "runtime-evidence-drill",
        "label": "Runtime evidence drill",
        "escalationMatrixItemId": "runtime-evidence-escalation",
        "drillOrder": 1,
        "drillCue": "Read the runtime escalation row and confirm the bounded gate labels before review continues.",
        "expectedOutcome": "Reviewer can explain that runtime evidence stays static and fixture-safe.",
        "evidenceCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        ],
    },
    {
        "id": "scanner-evidence-drill",
        "label": "Scanner evidence drill",
        "escalationMatrixItemId": "scanner-evidence-escalation",
        "drillOrder": 2,
        "drillCue": "Read the scanner escalation row and confirm the allowlist-only evidence labels.",
        "expectedOutcome": "Reviewer can explain that scanner evidence remains metadata-only and sanitized.",
        "evidenceCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-evidence-drill",
        "label": "Command evidence drill",
        "escalationMatrixItemId": "command-evidence-escalation",
        "drillOrder": 3,
        "drillCue": "Read the command escalation row and confirm the dangerous-command block evidence labels.",
        "expectedOutcome": "Reviewer can explain that command evidence proves shell execution remains blocked.",
        "evidenceCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-evidence-drill",
        "label": "Privacy evidence drill",
        "escalationMatrixItemId": "privacy-evidence-escalation",
        "drillOrder": 4,
        "drillCue": "Read the privacy escalation row and confirm the redaction evidence labels.",
        "expectedOutcome": "Reviewer can explain that raw payloads, paths, logs, and command output stay absent.",
        "evidenceCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:sensitive",
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        ],
    },
    {
        "id": "artifact-evidence-drill",
        "label": "Artifact evidence drill",
        "escalationMatrixItemId": "artifact-evidence-escalation",
        "drillOrder": 5,
        "drillCue": "Read the artifact escalation row and confirm checked-in evidence remains text-only.",
        "expectedOutcome": "Reviewer can explain that export, archive, upload, link, and file-open behavior remain blocked.",
        "evidenceCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    },
    {
        "id": "handoff-evidence-drill",
        "label": "Handoff evidence drill",
        "escalationMatrixItemId": "handoff-evidence-escalation",
        "drillOrder": 6,
        "drillCue": "Read the handoff escalation row and confirm startup status evidence before closing review.",
        "expectedOutcome": "Reviewer can explain the current startup prompt and status docs without storing review progress.",
        "evidenceCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
    },
]
BLOCKED_SCOPE_TOKENS = [
    "logs ingestion",
    "local-guarded",
    "dangerous command",
    "broad scanner access",
    "new retention behavior",
    "raw provider payload",
    "raw command output",
    "CI artifact upload",
]
STARTUP_COMMANDS = [
    "git status --short --branch",
    "git branch --show-current",
    "git log -1 --oneline",
]
FORBIDDEN_MARKERS = [
    "@tauri-apps/api",
    "node:fs",
    "fs/promises",
    "child_process",
    "subprocess.Popen",
    "actions/upload-artifact",
    "zipfile",
    "tarfile",
    "shutil.make_archive",
    "createObjectURL",
    "download=",
    "href=",
    "target=",
    "openPath",
    "openExternal",
    "execute_shell_command",
    "localStorage.setItem",
    "sessionStorage.setItem",
    "reviewState",
    "reviewProgress",
    "escalationState",
    "escalationProgress",
    "drillState",
    "drillProgress",
    "ticketState",
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "RAW_PROVIDER_PAYLOAD",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    "/Users/",
    "/home/",
    "BEGIN PRIVATE KEY",
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
]
PHASE33_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    DRILL_SCRIPT,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 33 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def scan_text(path: Path) -> str:
    text = read_text(path)
    if path == TODO:
        start = text.index("## Phase 33 Release Evidence Drill Script Checkpoint")
        end = text.index("\n## Phase 32", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 33: Release Evidence Drill Script")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    if path == README:
        start = text.index("### Phase 33 Release Evidence Drill Script")
        end = text.index("\n### Frontend Fixture Verification", start)
        return text[start:end]
    return text


def verify_no_forbidden_markers(path: Path) -> None:
    text = scan_text(path)
    hits = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if hits:
        raise AssertionError(f"{path.relative_to(ROOT)} contains forbidden marker(s): {', '.join(hits)}")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_required_files() -> None:
    for path in [
        PACKAGE_JSON,
        README,
        TODO,
        CHECKLIST,
        NEXT_STARTUP,
        INDEX,
        ESCALATION_MATRIX,
        DRILL_SCRIPT,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE32_VERIFIER,
        PHASE31_VERIFIER,
        PHASE30_VERIFIER,
        PHASE29_VERIFIER,
        PHASE28_VERIFIER,
        PHASE27_VERIFIER,
        PHASE26_VERIFIER,
        PHASE25_VERIFIER,
        PHASE24_VERIFIER,
        PHASE23_VERIFIER,
        PHASE22_VERIFIER,
        PHASE21_VERIFIER,
        PHASE20_VERIFIER,
        PHASE19_VERIFIER,
        PHASE18_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase33-release-evidence-drill-script-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase33-release-evidence-drill-script-gate")


def verify_drill_script() -> None:
    index = load_json(INDEX)
    escalation_matrix = load_json(ESCALATION_MATRIX)
    drill_script = load_json(DRILL_SCRIPT)

    if drill_script.get("schemaVersion") != "clawperch.release-evidence-drill-script.v1":
        raise AssertionError("Phase 33 drill script schemaVersion mismatch")
    if drill_script.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-escalation-matrix.json",
    ]:
        raise AssertionError("Phase 33 drill script generatedFrom mismatch")
    for source in [index, escalation_matrix]:
        if drill_script.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 33 drill script blockedScopes must match upstream metadata")
        if drill_script.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 33 drill script redaction flags must match upstream metadata")
    if drill_script.get("items") != EXPECTED_DRILL_ITEMS:
        raise AssertionError("Phase 33 drill script items drifted from the expected script")

    escalation_ids = {
        item.get("id")
        for item in escalation_matrix.get("items", [])
        if isinstance(item, dict)
    }
    for expected_order, item in enumerate(drill_script["items"], start=1):
        if item["escalationMatrixItemId"] not in escalation_ids:
            raise AssertionError(
                "Phase 33 drill script references unknown escalation id: "
                f"{item['escalationMatrixItemId']}"
            )
        if item["drillOrder"] != expected_order:
            raise AssertionError("Phase 33 drill script drillOrder must be contiguous and ordered")
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 33 drill script commands must be pnpm verify labels")

    combined = json.dumps(drill_script, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 33 drill script contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 33 generated metadata",
        text,
        [
            "ReleaseReadinessDrillScriptItem",
            "drillScriptSchemaVersion",
            "drillScriptUpdatedAt",
            "drillScriptCountLabel",
            "drillScriptItems",
            "clawperch.release-evidence-drill-script.v1",
            "演练脚本 6 项",
            "Runtime evidence drill",
            "Privacy evidence drill",
            "pnpm verify:phase33-release-evidence-drill-script-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 33 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 33 rendering",
        text,
        [
            'aria-label="发布就绪证据演练脚本"',
            "发布证据演练脚本",
            "releaseReadiness.drillScriptCountLabel",
            "releaseReadiness.drillScriptItems",
        ],
    )
    forbidden = [
        "导出演练脚本",
        "运行演练门禁",
        "记录演练进度",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
        "href=",
        "target=",
        "openPath",
        "openExternal",
        "reviewState",
        "reviewProgress",
        "escalationState",
        "escalationProgress",
        "drillState",
        "drillProgress",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel drill script must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 33 test",
        test_text,
        [
            "发布证据演练脚本",
            "演练脚本 6 项",
            "Runtime evidence drill",
            "Privacy evidence drill",
            "导出演练脚本",
            "运行演练门禁",
            "记录演练进度",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 33 section",
        readme,
        [
            "### Phase 33 Release Evidence Drill Script",
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "static release evidence drill script",
            "does not enable logs ingestion",
            "review-state persistence",
            "drill-progress persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 33 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 33 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 33 planning docs", planning_combined, ["Release Evidence Drill Script", "Phase 33"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 33 handoff docs", handoff_combined, ["Phase 33"])
    require_tokens(
        "Phase 33 handoff docs",
        handoff_combined,
        ["pnpm verify:phase33-release-evidence-drill-script-gate"],
    )
    require_tokens("Phase 33 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 33 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE33_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase32_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
        ("Phase 21", PHASE21_VERIFIER),
        ("Phase 22", PHASE22_VERIFIER),
        ("Phase 23", PHASE23_VERIFIER),
        ("Phase 24", PHASE24_VERIFIER),
        ("Phase 25", PHASE25_VERIFIER),
        ("Phase 26", PHASE26_VERIFIER),
        ("Phase 27", PHASE27_VERIFIER),
        ("Phase 28", PHASE28_VERIFIER),
        ("Phase 29", PHASE29_VERIFIER),
        ("Phase 30", PHASE30_VERIFIER),
        ("Phase 31", PHASE31_VERIFIER),
        ("Phase 32", PHASE32_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase33-release-evidence-drill-script-gate",
            "phase33-release",
            "include-evidence-drill-script",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 33: {', '.join(hits)}")


def verify_phase32_generator_independence() -> None:
    backup = DRILL_SCRIPT.with_suffix(".json.phase33-verifier-backup")
    DRILL_SCRIPT.rename(backup)
    try:
        run(
            [
                "python3",
                "scripts/generate_phase18_release_readiness_metadata.py",
                "--include-history",
                "--include-review",
                "--include-boundary",
                "--include-handoff",
                "--include-risk",
                "--include-decision",
                "--include-runbook",
                "--include-troubleshooting",
                "--include-glossary",
                "--include-evidence-catalog",
                "--include-coverage-matrix",
                "--include-acceptance-checklist",
                "--include-evidence-review-sequence",
                "--include-evidence-escalation-matrix",
                "--check",
            ]
        )
    finally:
        backup.rename(DRILL_SCRIPT)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_drill_script()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase32_circularity()
    verify_phase32_generator_independence()
    run(
        [
            "python3",
            "scripts/generate_phase18_release_readiness_metadata.py",
            "--include-history",
            "--include-review",
            "--include-boundary",
            "--include-handoff",
            "--include-risk",
            "--include-decision",
            "--include-runbook",
            "--include-troubleshooting",
            "--include-glossary",
            "--include-evidence-catalog",
            "--include-coverage-matrix",
            "--include-acceptance-checklist",
            "--include-evidence-review-sequence",
            "--include-evidence-escalation-matrix",
            "--include-evidence-drill-script",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase32-release-evidence-escalation-matrix-gate"])
    run(["git", "diff", "--check"])
    print("Phase 33 release evidence drill script verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
