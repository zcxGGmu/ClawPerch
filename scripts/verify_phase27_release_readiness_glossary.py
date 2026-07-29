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
GLOSSARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-glossary.json"
ADR = ROOT / "docs" / "architecture" / "adr-0024-release-readiness-glossary.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-29-clawperch-v5-release-readiness-glossary-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-29-clawperch-v5-phase27-release-readiness-glossary.md"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase27_release_readiness_glossary.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE26_VERIFIER = ROOT / "scripts" / "verify_phase26_release_troubleshooting_index.py"
PHASE25_VERIFIER = ROOT / "scripts" / "verify_phase25_release_operator_runbook.py"
PHASE24_VERIFIER = ROOT / "scripts" / "verify_phase24_release_decision_summary.py"
PHASE23_VERIFIER = ROOT / "scripts" / "verify_phase23_release_risk_register.py"
PHASE22_VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase27_release_readiness_glossary.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase27-release-readiness-glossary-gate",
    "pnpm verify:phase26-release-troubleshooting-index-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_GLOSSARY_ITEMS = [
    {
        "id": "fixture-mode",
        "term": "Fixture mode",
        "meaning": "The deterministic default runtime path that uses checked-in fixture snapshots instead of live provider reads.",
        "safeUse": "Use it as the baseline review mode unless a future ADR explicitly approves broader runtime access.",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "local-readonly-provider",
        "term": "Local-readonly provider",
        "meaning": "A real-source provider mode that remains disabled by default and maps only sanitized provider summaries into release checks.",
        "safeUse": "Review provider evidence through existing gates; do not treat it as approval for live ingestion or mutation.",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "local-scanner-allowlist",
        "term": "Local Scanner allowlist",
        "meaning": "The scanner boundary that limits local inspection to explicitly allowed roots and metadata or summaries only.",
        "safeUse": "Keep scanner review tied to allowlist evidence and never add broad filesystem access in release metadata.",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "command-broker-dangerous-block",
        "term": "Command Broker dangerous block",
        "meaning": "The safety boundary that prevents dangerous command execution and keeps UI command labels behind the broker model.",
        "safeUse": "Use existing broker evidence labels to confirm dangerous commands remain blocked before release review.",
        "evidenceCommand": "pnpm verify:phase16-safety-index-gate",
    },
    {
        "id": "raw-payload-redaction",
        "term": "Raw payload redaction",
        "meaning": "The rule that raw provider payloads, command output, prompts, logs, local paths, scanner contents, and adapter stdout or stderr are not retained.",
        "safeUse": "Use sanitized labels and counts only; remove raw evidence text from checked-in metadata.",
        "evidenceCommand": "pnpm verify:sensitive",
    },
    {
        "id": "static-release-metadata",
        "term": "Static release metadata",
        "meaning": "Checked-in JSON and generated TypeScript release-readiness metadata that Settings renders without runtime reads.",
        "safeUse": "Regenerate from checked-in release JSON only and keep earlier generator include modes independent.",
        "evidenceCommand": "pnpm verify:phase26-release-troubleshooting-index-gate",
    },
    {
        "id": "handoff-freshness",
        "term": "Handoff freshness",
        "meaning": "The requirement that task status, checklist progress, and next-startup instructions match the latest checkpoint.",
        "safeUse": "Confirm startup state with the documented git commands before choosing or reviewing a new phase.",
        "evidenceCommand": "pnpm verify:phase15-safety-handoff-gate",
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
PHASE27_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    GLOSSARY,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 27 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 27 Release Readiness Glossary Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 27: Release Readiness Glossary")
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
        GLOSSARY,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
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
    actual = package_json.get("scripts", {}).get("verify:phase27-release-readiness-glossary-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase27-release-readiness-glossary-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_glossary() -> None:
    sources = [
        load_json(path)
        for path in [INDEX, HISTORY, REVIEW, BOUNDARY, HANDOFF, RISK, DECISION, RUNBOOK, TROUBLESHOOTING]
    ]
    glossary = load_json(GLOSSARY)
    if glossary.get("schemaVersion") != "clawperch.release-readiness-glossary.v1":
        raise AssertionError("Phase 27 glossary schemaVersion mismatch")
    if glossary.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-release-operator-runbook.json",
        "docs/release/clawperch-v5-release-troubleshooting-index.json",
    ]:
        raise AssertionError("Phase 27 glossary generatedFrom mismatch")
    for source in sources:
        if glossary.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 27 glossary blockedScopes must match upstream metadata")
        if glossary.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 27 glossary redaction flags must match upstream metadata")
    if glossary.get("items") != EXPECTED_GLOSSARY_ITEMS:
        raise AssertionError("Phase 27 glossary items drifted from the expected term sequence")

    combined = json.dumps(glossary, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 27 glossary contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 27 generated metadata",
        text,
        [
            "ReleaseReadinessGlossaryItem",
            "glossarySchemaVersion",
            "glossaryUpdatedAt",
            "glossaryCountLabel",
            "glossaryItems",
            "clawperch.release-readiness-glossary.v1",
            "术语表 7 项",
            "Fixture mode",
            "Raw payload redaction",
            "pnpm verify:phase26-release-troubleshooting-index-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 27 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 27 rendering",
        text,
        [
            'aria-label="发布就绪术语表"',
            "发布术语表",
            "releaseReadiness.glossaryCountLabel",
            "releaseReadiness.glossaryItems",
        ],
    )
    forbidden = [
        "导出术语表",
        "运行术语门禁",
        "运行排障门禁",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
        "href=",
        "target=",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel glossary must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 27 test",
        test_text,
        [
            "发布术语表",
            "术语表 7 项",
            "Fixture mode",
            "Raw payload redaction",
            "导出术语表",
            "运行术语门禁",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 27 section",
        readme,
        [
            "### Phase 27 Release Readiness Glossary",
            "pnpm verify:phase27-release-readiness-glossary-gate",
            "static release readiness glossary",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 27 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 27 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 27 planning docs", planning_combined, ["Release Readiness Glossary", "Phase 27"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 27 handoff docs", handoff_combined, ["Phase 27"])
    require_tokens("Phase 27 handoff docs", handoff_combined, ["pnpm verify:phase27-release-readiness-glossary-gate"])
    require_tokens("Phase 27 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 27 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE27_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase26_circularity() -> None:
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
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase27-release-readiness-glossary-gate",
            "phase27-release",
            "include-glossary",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 27: {', '.join(hits)}")


def verify_phase26_generator_independence() -> None:
    backup = GLOSSARY.with_suffix(".json.phase27-verifier-backup")
    GLOSSARY.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(GLOSSARY)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_glossary()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase26_circularity()
    verify_phase26_generator_independence()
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
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase26-release-troubleshooting-index-gate"])
    run(["git", "diff", "--check"])
    print("Phase 27 release readiness glossary verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
