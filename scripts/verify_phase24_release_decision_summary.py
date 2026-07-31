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
RELEASE_NOTES = ROOT / "docs" / "release" / "clawperch-v5-mvp-release-notes.md"
QA = ROOT / "docs" / "release" / "clawperch-v5-mvp-qa.md"
ADR = ROOT / "docs" / "architecture" / "adr-0021-release-decision-summary.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-28-clawperch-v5-release-decision-summary-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-28-clawperch-v5-phase24-release-decision-summary.md"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase24_release_decision_summary.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE23_VERIFIER = ROOT / "scripts" / "verify_phase23_release_risk_register.py"
PHASE22_VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase24_release_decision_summary.py"
EXPECTED_COMMANDS = [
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
EXPECTED_DECISION_ITEMS = [
    {
        "id": "gate-chain-green",
        "label": "Safety gate chain remains green",
        "status": "ready",
        "rationale": "The current Phase 23 gate covers Phase 22 through Phase 14 upstream gates and explicit Phase 13 through Phase 8 gates.",
        "evidenceCommand": "pnpm verify:phase23-release-risk-register-gate",
    },
    {
        "id": "risk-register-reviewed",
        "label": "Release risk register reviewed",
        "status": "ready",
        "rationale": "Known release risks remain visible as sanitized checked-in metadata and are mapped to safe evidence labels.",
        "evidenceCommand": "pnpm verify:phase23-release-risk-register-gate",
    },
    {
        "id": "handoff-artifacts-ready",
        "label": "Handoff artifacts remain ready",
        "status": "ready",
        "rationale": "Release notes, manual QA, gate index, history, review, boundary, and startup handoff paths remain checked in and repository-relative.",
        "evidenceCommand": "pnpm verify:phase22-release-handoff-packet-gate",
    },
    {
        "id": "blocked-scopes-unchanged",
        "label": "Blocked scopes remain unchanged",
        "status": "bounded",
        "rationale": "Runtime, source, command, scanner, retention, CI artifact, export, and archive boundaries remain blocked or read-only.",
        "evidenceCommand": "pnpm verify:phase21-release-boundary-matrix-gate",
    },
    {
        "id": "manual-qa-bounded",
        "label": "Manual QA remains bounded",
        "status": "bounded",
        "rationale": "MVP release verification remains bounded to checked-in QA, fixture behavior, packaging smoke, and sensitive-marker scans.",
        "evidenceCommand": "pnpm verify:v5-release",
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
PHASE24_PLANNING_TOKEN = "Phase 24"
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
PHASE24_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    DECISION,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 24 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 24 Release Decision Summary Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 24: Release Decision Summary")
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
    actual = package_json.get("scripts", {}).get("verify:phase24-release-decision-summary-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase24-release-decision-summary-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_decision_summary() -> None:
    sources = [load_json(path) for path in [INDEX, HISTORY, REVIEW, BOUNDARY, HANDOFF, RISK]]
    decision = load_json(DECISION)
    if decision.get("schemaVersion") != "clawperch.release-decision-summary.v1":
        raise AssertionError("Phase 24 decision summary schemaVersion mismatch")
    if decision.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Phase 24 decision summary generatedFrom mismatch")
    if decision.get("decision") != "release-candidate-ready-for-review":
        raise AssertionError("Phase 24 decision value mismatch")
    for source in sources:
        if decision.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 24 decision blockedScopes must match upstream metadata")
        if decision.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 24 decision redaction flags must match upstream metadata")
    if decision.get("items") != EXPECTED_DECISION_ITEMS:
        raise AssertionError("Phase 24 decision items drifted from the expected decision list")

    combined = json.dumps(decision, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 24 decision summary contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 24 generated metadata",
        text,
        [
            "ReleaseReadinessDecisionItem",
            "decisionSchemaVersion",
            "decisionUpdatedAt",
            "decisionLabel",
            "decisionCountLabel",
            "decisionItems",
            "clawperch.release-decision-summary.v1",
            "release-candidate-ready-for-review",
            "决策摘要 5 项",
            "Safety gate chain remains green",
            "Manual QA remains bounded",
            "pnpm verify:phase23-release-risk-register-gate",
            "pnpm verify:v5-release",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 24 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 24 rendering",
        text,
        [
            'aria-label="发布就绪决策摘要"',
            "发布决策摘要",
            "releaseReadiness.decisionCountLabel",
            "releaseReadiness.decisionItems",
        ],
    )
    forbidden = [
        "导出决策摘要",
        "运行决策门禁",
        "运行风险门禁",
        "运行安全门禁",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel decision summary must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 24 test",
        test_text,
        [
            "发布决策摘要",
            "决策摘要 5 项",
            "Safety gate chain remains green",
            "Manual QA remains bounded",
            "导出决策摘要",
            "运行决策门禁",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 24 section",
        readme,
        [
            "### Phase 24 Release Decision Summary",
            "pnpm verify:phase24-release-decision-summary-gate",
            "static release decision summary",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 24 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 24 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 24 planning docs", planning_combined, ["Release Decision Summary", "Phase 24"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 24 handoff docs", handoff_combined, [PHASE24_PLANNING_TOKEN])
    require_tokens("Phase 24 handoff docs", handoff_combined, ["pnpm verify:phase24-release-decision-summary-gate"])
    require_tokens("Phase 24 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 24 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE24_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase23_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
        ("Phase 21", PHASE21_VERIFIER),
        ("Phase 22", PHASE22_VERIFIER),
        ("Phase 23", PHASE23_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = ["verify:phase24-release-decision-summary-gate", "phase24-release", "include-decision"]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 24: {', '.join(hits)}")


def verify_phase23_generator_independence() -> None:
    backup = DECISION.with_suffix(".json.phase24-verifier-backup")
    DECISION.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(DECISION)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_decision_summary()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase23_circularity()
    verify_phase23_generator_independence()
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
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase23-release-risk-register-gate"])
    run(["git", "diff", "--check"])
    print("Phase 24 release decision summary verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
