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
HISTORY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-history.json"
REVIEW = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-review.json"
BOUNDARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-boundary-matrix.json"
HANDOFF = ROOT / "docs" / "release" / "clawperch-v5-release-handoff-packet.json"
RISK = ROOT / "docs" / "release" / "clawperch-v5-release-risk-register.json"
DECISION = ROOT / "docs" / "release" / "clawperch-v5-release-decision-summary.json"
RUNBOOK = ROOT / "docs" / "release" / "clawperch-v5-release-operator-runbook.json"
TROUBLESHOOTING = ROOT / "docs" / "release" / "clawperch-v5-release-troubleshooting-index.json"
RELEASE_NOTES = ROOT / "docs" / "release" / "clawperch-v5-mvp-release-notes.md"
QA = ROOT / "docs" / "release" / "clawperch-v5-mvp-qa.md"
ADR = ROOT / "docs" / "architecture" / "adr-0023-release-troubleshooting-index.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-28-clawperch-v5-release-troubleshooting-index-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-28-clawperch-v5-phase26-release-troubleshooting-index.md"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase26_release_troubleshooting_index.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE25_VERIFIER = ROOT / "scripts" / "verify_phase25_release_operator_runbook.py"
PHASE24_VERIFIER = ROOT / "scripts" / "verify_phase24_release_decision_summary.py"
PHASE23_VERIFIER = ROOT / "scripts" / "verify_phase23_release_risk_register.py"
PHASE22_VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase26_release_troubleshooting_index.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase26-release-troubleshooting-index-gate",
    "pnpm verify:phase25-release-operator-runbook-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
    "pnpm verify:v5-release",
]
EXPECTED_TROUBLESHOOTING_ITEMS = [
    {
        "id": "gate-chain-failure",
        "label": "Gate chain failure",
        "symptom": "A release-readiness gate reports a failed upstream gate label.",
        "safeCheck": "Start from the highest Phase 25 gate and identify the existing pnpm verify label that failed.",
        "recoveryHint": "Rerun only existing documented gates from the terminal and keep raw output out of checked-in metadata.",
        "evidenceCommand": "pnpm verify:phase25-release-operator-runbook-gate",
    },
    {
        "id": "metadata-drift-failure",
        "label": "Metadata drift failure",
        "symptom": "Settings release metadata differs from the checked-in release JSON sources.",
        "safeCheck": "Use the full static metadata generator check through the Phase 25 gate before editing generated files.",
        "recoveryHint": "Regenerate deterministic Settings metadata from checked-in JSON only; do not paste command output into metadata.",
        "evidenceCommand": "pnpm verify:phase25-release-operator-runbook-gate",
    },
    {
        "id": "sensitive-boundary-failure",
        "label": "Sensitive boundary failure",
        "symptom": "Sensitive-marker scanning reports raw payload, prompt, log, local path, or scanner-content leakage.",
        "safeCheck": "Inspect only the sanitized marker category and the existing sensitive gate label.",
        "recoveryHint": "Remove leaked raw content from checked-in artifacts and keep future evidence to sanitized labels.",
        "evidenceCommand": "pnpm verify:sensitive",
    },
    {
        "id": "handoff-freshness-failure",
        "label": "Handoff freshness failure",
        "symptom": "Startup status, latest handoff, or checkpoint instructions are stale.",
        "safeCheck": "Compare status docs against the current branch and latest handoff commit label.",
        "recoveryHint": "Refresh status docs and next-startup prompt without adding runtime, source, export, or archive behavior.",
        "evidenceCommand": "pnpm verify:phase15-safety-handoff-gate",
    },
    {
        "id": "release-candidate-smoke-failure",
        "label": "Release candidate smoke failure",
        "symptom": "The release candidate gate reports a bounded package, fixture, QA, or smoke verification failure.",
        "safeCheck": "Use the checked-in V5 release gate label and release QA checklist to identify the failing bounded surface.",
        "recoveryHint": "Fix the bounded release artifact or fixture regression; do not add raw logs, uploads, exports, or archives.",
        "evidenceCommand": "pnpm verify:v5-release",
    },
    {
        "id": "operator-sequence-gap",
        "label": "Operator sequence gap",
        "symptom": "The operator runbook omits a safe release review step or evidence label.",
        "safeCheck": "Review the Phase 25 operator runbook before changing the troubleshooting taxonomy.",
        "recoveryHint": "Update only checked-in static metadata and keep earlier generator include modes independent.",
        "evidenceCommand": "pnpm verify:phase25-release-operator-runbook-gate",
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
    "execute_shell_command",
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
PHASE26_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    TROUBLESHOOTING,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 26 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def forbidden_hits(path: Path, text: str) -> list[str]:
    allowed = FORBIDDEN_MARKER_ALLOWLIST.get(path, [])
    return [marker for marker in FORBIDDEN_MARKERS if marker in text and marker not in allowed]


def scan_text(path: Path) -> str:
    text = read_text(path)
    if path == TODO:
        start = text.index("## Phase 26 Release Troubleshooting Index Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 26: Release Troubleshooting Index")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    return text


def verify_no_forbidden_markers(path: Path) -> None:
    hits = forbidden_hits(path, scan_text(path))
    if hits:
        raise AssertionError(f"{path.relative_to(ROOT)} contains forbidden marker(s): {', '.join(hits)}")


def verify_required_files() -> None:
    for path in [
        PACKAGE_JSON,
        README,
        TODO,
        CHECKLIST,
        NEXT_STARTUP,
        INDEX,
        HISTORY,
        REVIEW,
        BOUNDARY,
        HANDOFF,
        RISK,
        DECISION,
        RUNBOOK,
        TROUBLESHOOTING,
        RELEASE_NOTES,
        QA,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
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
    actual = package_json.get("scripts", {}).get("verify:phase26-release-troubleshooting-index-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase26-release-troubleshooting-index-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_troubleshooting() -> None:
    sources = [load_json(path) for path in [INDEX, HISTORY, REVIEW, BOUNDARY, HANDOFF, RISK, DECISION, RUNBOOK]]
    troubleshooting = load_json(TROUBLESHOOTING)
    if troubleshooting.get("schemaVersion") != "clawperch.release-troubleshooting-index.v1":
        raise AssertionError("Phase 26 troubleshooting index schemaVersion mismatch")
    if troubleshooting.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-release-operator-runbook.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Phase 26 troubleshooting index generatedFrom mismatch")
    for source in sources:
        if troubleshooting.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 26 troubleshooting blockedScopes must match upstream metadata")
        if troubleshooting.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 26 troubleshooting redaction flags must match upstream metadata")
    if troubleshooting.get("items") != EXPECTED_TROUBLESHOOTING_ITEMS:
        raise AssertionError("Phase 26 troubleshooting items drifted from the expected issue sequence")

    combined = json.dumps(troubleshooting, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 26 troubleshooting index contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 26 generated metadata",
        text,
        [
            "ReleaseReadinessTroubleshootingItem",
            "troubleshootingSchemaVersion",
            "troubleshootingUpdatedAt",
            "troubleshootingCountLabel",
            "troubleshootingItems",
            "clawperch.release-troubleshooting-index.v1",
            "排障索引 6 项",
            "Gate chain failure",
            "Operator sequence gap",
            "pnpm verify:phase25-release-operator-runbook-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 26 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 26 rendering",
        text,
        [
            'aria-label="发布就绪排障索引"',
            "发布排障索引",
            "releaseReadiness.troubleshootingCountLabel",
            "releaseReadiness.troubleshootingItems",
        ],
    )
    forbidden = [
        "导出排障索引",
        "运行排障门禁",
        "运行操作手册门禁",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel troubleshooting index must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 26 test",
        test_text,
        [
            "发布排障索引",
            "排障索引 6 项",
            "Gate chain failure",
            "Operator sequence gap",
            "导出排障索引",
            "运行排障门禁",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 26 section",
        readme,
        [
            "### Phase 26 Release Troubleshooting Index",
            "pnpm verify:phase26-release-troubleshooting-index-gate",
            "static release troubleshooting index",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 26 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 26 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 26 planning docs", planning_combined, ["Release Troubleshooting Index", "Phase 26"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 26 handoff docs", handoff_combined, ["Phase 26"])
    require_tokens("Phase 26 handoff docs", handoff_combined, ["pnpm verify:phase26-release-troubleshooting-index-gate"])
    require_tokens("Phase 26 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 26 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE26_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase25_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
        ("Phase 21", PHASE21_VERIFIER),
        ("Phase 22", PHASE22_VERIFIER),
        ("Phase 23", PHASE23_VERIFIER),
        ("Phase 24", PHASE24_VERIFIER),
        ("Phase 25", PHASE25_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase26-release-troubleshooting-index-gate",
            "phase26-release",
            "include-troubleshooting",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 26: {', '.join(hits)}")


def verify_phase25_generator_independence() -> None:
    backup = TROUBLESHOOTING.with_suffix(".json.phase26-verifier-backup")
    TROUBLESHOOTING.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(TROUBLESHOOTING)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_troubleshooting()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase25_circularity()
    verify_phase25_generator_independence()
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
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase25-release-operator-runbook-gate"])
    run(["git", "diff", "--check"])
    print("Phase 26 release troubleshooting index verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
