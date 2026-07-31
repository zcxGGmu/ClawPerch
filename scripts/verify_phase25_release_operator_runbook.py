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
RELEASE_NOTES = ROOT / "docs" / "release" / "clawperch-v5-mvp-release-notes.md"
QA = ROOT / "docs" / "release" / "clawperch-v5-mvp-qa.md"
ADR = ROOT / "docs" / "architecture" / "adr-0022-release-operator-runbook.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-28-clawperch-v5-release-operator-runbook-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-28-clawperch-v5-phase25-release-operator-runbook.md"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase25_release_operator_runbook.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE24_VERIFIER = ROOT / "scripts" / "verify_phase24_release_decision_summary.py"
PHASE23_VERIFIER = ROOT / "scripts" / "verify_phase23_release_risk_register.py"
PHASE22_VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase25_release_operator_runbook.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase25-release-operator-runbook-gate",
    "pnpm verify:phase24-release-decision-summary-gate",
    "pnpm verify:phase23-release-risk-register-gate",
    "pnpm verify:phase22-release-handoff-packet-gate",
    "pnpm verify:phase21-release-boundary-matrix-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
    "pnpm verify:v5-release",
]
EXPECTED_RUNBOOK_ITEMS = [
    {
        "id": "confirm-startup-state",
        "label": "Confirm startup state",
        "operatorAction": "Confirm branch, status, and latest handoff before reviewing the release candidate.",
        "expectedResult": "Reviewer starts from the newest Phase 24 handoff and a clean working tree.",
        "evidenceCommand": "pnpm verify:phase15-safety-handoff-gate",
    },
    {
        "id": "review-decision-summary",
        "label": "Review decision summary",
        "operatorAction": "Read the static release decision summary and confirm each decision condition maps to safe evidence.",
        "expectedResult": "Decision remains release-candidate-ready-for-review with bounded evidence labels only.",
        "evidenceCommand": "pnpm verify:phase24-release-decision-summary-gate",
    },
    {
        "id": "review-risk-register",
        "label": "Review risk register",
        "operatorAction": "Review known release risks and confirm mitigations remain tied to checked-in gate evidence.",
        "expectedResult": "Known risks stay visible without enabling runtime, source, command, retention, export, or archive behavior.",
        "evidenceCommand": "pnpm verify:phase23-release-risk-register-gate",
    },
    {
        "id": "review-handoff-packet",
        "label": "Review handoff packet",
        "operatorAction": "Review release notes, manual QA, safety metadata, and startup handoff paths as repository-relative artifacts.",
        "expectedResult": "Handoff artifacts remain checked in, sanitized, and ready for operator review.",
        "evidenceCommand": "pnpm verify:phase22-release-handoff-packet-gate",
    },
    {
        "id": "run-release-candidate-gate",
        "label": "Run release candidate gate",
        "operatorAction": "Run the release candidate gate from the terminal after reviewing static readiness metadata.",
        "expectedResult": "Release verification stays bounded to checked-in QA, fixture behavior, packaging smoke, and sensitive-marker scans.",
        "evidenceCommand": "pnpm verify:v5-release",
    },
    {
        "id": "confirm-sensitive-boundary",
        "label": "Confirm sensitive boundary",
        "operatorAction": "Confirm sensitive-marker scanning still blocks raw payload, prompt, log, and local path leakage.",
        "expectedResult": "No raw provider payload, raw command output, logs, prompts, scanner contents, or adapter stdout/stderr are retained.",
        "evidenceCommand": "pnpm verify:sensitive",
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
PHASE25_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    RUNBOOK,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 25 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 25 Release Operator Runbook Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 25: Release Operator Runbook")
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
    actual = package_json.get("scripts", {}).get("verify:phase25-release-operator-runbook-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase25-release-operator-runbook-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_runbook() -> None:
    sources = [load_json(path) for path in [INDEX, HISTORY, REVIEW, BOUNDARY, HANDOFF, RISK, DECISION]]
    runbook = load_json(RUNBOOK)
    if runbook.get("schemaVersion") != "clawperch.release-operator-runbook.v1":
        raise AssertionError("Phase 25 operator runbook schemaVersion mismatch")
    if runbook.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Phase 25 operator runbook generatedFrom mismatch")
    for source in sources:
        if runbook.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 25 runbook blockedScopes must match upstream metadata")
        if runbook.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 25 runbook redaction flags must match upstream metadata")
    if runbook.get("items") != EXPECTED_RUNBOOK_ITEMS:
        raise AssertionError("Phase 25 runbook items drifted from the expected operator sequence")

    combined = json.dumps(runbook, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 25 operator runbook contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 25 generated metadata",
        text,
        [
            "ReleaseReadinessRunbookItem",
            "runbookSchemaVersion",
            "runbookUpdatedAt",
            "runbookCountLabel",
            "runbookItems",
            "clawperch.release-operator-runbook.v1",
            "操作手册 6 项",
            "Confirm startup state",
            "Confirm sensitive boundary",
            "pnpm verify:phase24-release-decision-summary-gate",
            "pnpm verify:sensitive",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 25 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 25 rendering",
        text,
        [
            'aria-label="发布就绪操作手册"',
            "发布操作手册",
            "releaseReadiness.runbookCountLabel",
            "releaseReadiness.runbookItems",
        ],
    )
    forbidden = [
        "导出操作手册",
        "运行操作手册门禁",
        "运行决策门禁",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel operator runbook must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 25 test",
        test_text,
        [
            "发布操作手册",
            "操作手册 6 项",
            "Confirm startup state",
            "Confirm sensitive boundary",
            "导出操作手册",
            "运行操作手册门禁",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 25 section",
        readme,
        [
            "### Phase 25 Release Operator Runbook",
            "pnpm verify:phase25-release-operator-runbook-gate",
            "static release operator runbook",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 25 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 25 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 25 planning docs", planning_combined, ["Release Operator Runbook", "Phase 25"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 25 handoff docs", handoff_combined, ["Phase 25"])
    require_tokens("Phase 25 handoff docs", handoff_combined, ["pnpm verify:phase25-release-operator-runbook-gate"])
    require_tokens("Phase 25 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 25 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE25_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase24_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
        ("Phase 21", PHASE21_VERIFIER),
        ("Phase 22", PHASE22_VERIFIER),
        ("Phase 23", PHASE23_VERIFIER),
        ("Phase 24", PHASE24_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = ["verify:phase25-release-operator-runbook-gate", "phase25-release", "include-runbook"]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 25: {', '.join(hits)}")


def verify_phase24_generator_independence() -> None:
    backup = RUNBOOK.with_suffix(".json.phase25-verifier-backup")
    RUNBOOK.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(RUNBOOK)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_runbook()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase24_circularity()
    verify_phase24_generator_independence()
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
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase24-release-decision-summary-gate"])
    run(["git", "diff", "--check"])
    print("Phase 25 release operator runbook verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
