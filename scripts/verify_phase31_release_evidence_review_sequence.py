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
ACCEPTANCE_CHECKLIST = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-acceptance-checklist.json"
)
REVIEW_SEQUENCE = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-review-sequence.json"
ADR = ROOT / "docs" / "architecture" / "adr-0028-release-evidence-review-sequence.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-29-clawperch-v5-release-evidence-review-sequence-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-29-clawperch-v5-phase31-release-evidence-review-sequence.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase31_release_evidence_review_sequence.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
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

EXPECTED_SCRIPT = "python3 scripts/verify_phase31_release_evidence_review_sequence.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase31-release-evidence-review-sequence-gate",
    "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_REVIEW_ITEMS = [
    {
        "id": "runtime-evidence-review",
        "label": "Runtime evidence review",
        "acceptanceChecklistItemId": "runtime-evidence-acceptance",
        "reviewOrder": 1,
        "reviewAction": "Confirm runtime evidence before reviewing other release evidence.",
        "stopCondition": "Stop if Settings evidence implies runtime source reads or provider enablement.",
        "evidenceCommands": [
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        ],
    },
    {
        "id": "scanner-evidence-review",
        "label": "Scanner evidence review",
        "acceptanceChecklistItemId": "scanner-evidence-acceptance",
        "reviewOrder": 2,
        "reviewAction": "Confirm scanner evidence stays allowlist-only and metadata-only.",
        "stopCondition": "Stop if evidence includes scanner file contents or non-allowlisted local paths.",
        "evidenceCommands": [
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-evidence-review",
        "label": "Command evidence review",
        "acceptanceChecklistItemId": "command-evidence-acceptance",
        "reviewOrder": 3,
        "reviewAction": "Confirm command evidence proves dangerous commands remain blocked.",
        "stopCondition": "Stop if evidence suggests shell execution or raw command output retention.",
        "evidenceCommands": [
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-evidence-review",
        "label": "Privacy evidence review",
        "acceptanceChecklistItemId": "privacy-evidence-acceptance",
        "reviewOrder": 4,
        "reviewAction": "Confirm privacy evidence stays sanitized before artifact review.",
        "stopCondition": "Stop if raw provider payloads prompts logs paths or command output appear.",
        "evidenceCommands": [
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
            "pnpm verify:sensitive",
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        ],
    },
    {
        "id": "artifact-evidence-review",
        "label": "Artifact evidence review",
        "acceptanceChecklistItemId": "artifact-evidence-acceptance",
        "reviewOrder": 5,
        "reviewAction": "Confirm release artifacts remain checked-in repository text only.",
        "stopCondition": "Stop if the UI or metadata implies export archive upload link or file-open behavior.",
        "evidenceCommands": [
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    },
    {
        "id": "handoff-evidence-review",
        "label": "Handoff evidence review",
        "acceptanceChecklistItemId": "handoff-evidence-acceptance",
        "reviewOrder": 6,
        "reviewAction": "Confirm handoff evidence names latest checkpoints and unchanged blocked scopes.",
        "stopCondition": "Stop if startup evidence omits git status branch or latest commit checks.",
        "evidenceCommands": [
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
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
    "reviewState",
    "acceptanceState",
    "reviewProgress",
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
PHASE31_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    REVIEW_SEQUENCE,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 31 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 31 Release Evidence Review Sequence Checkpoint")
        end = text.index("\n## Phase 30", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 31: Release Evidence Review Sequence")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    if path == README:
        start = text.index("### Phase 31 Release Evidence Review Sequence")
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
        ACCEPTANCE_CHECKLIST,
        REVIEW_SEQUENCE,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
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
    actual = package_json.get("scripts", {}).get("verify:phase31-release-evidence-review-sequence-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase31-release-evidence-review-sequence-gate")


def verify_review_sequence() -> None:
    index = load_json(INDEX)
    acceptance_checklist = load_json(ACCEPTANCE_CHECKLIST)
    review_sequence = load_json(REVIEW_SEQUENCE)

    if review_sequence.get("schemaVersion") != "clawperch.release-evidence-review-sequence.v1":
        raise AssertionError("Phase 31 review sequence schemaVersion mismatch")
    if review_sequence.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-acceptance-checklist.json",
    ]:
        raise AssertionError("Phase 31 review sequence generatedFrom mismatch")
    for source in [index, acceptance_checklist]:
        if review_sequence.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 31 review sequence blockedScopes must match upstream metadata")
        if review_sequence.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 31 review sequence redaction flags must match upstream metadata")
    if review_sequence.get("items") != EXPECTED_REVIEW_ITEMS:
        raise AssertionError("Phase 31 review sequence items drifted from the expected sequence")

    acceptance_ids = {
        item.get("id")
        for item in acceptance_checklist.get("items", [])
        if isinstance(item, dict)
    }
    for expected_order, item in enumerate(review_sequence["items"], start=1):
        if item["acceptanceChecklistItemId"] not in acceptance_ids:
            raise AssertionError(
                f"Phase 31 review sequence references unknown acceptance id: {item['acceptanceChecklistItemId']}"
            )
        if item["reviewOrder"] != expected_order:
            raise AssertionError("Phase 31 review sequence reviewOrder must be contiguous and ordered")
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 31 review sequence commands must be pnpm verify labels")

    combined = json.dumps(review_sequence, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 31 review sequence contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 31 generated metadata",
        text,
        [
            "ReleaseReadinessReviewSequenceItem",
            "reviewSequenceSchemaVersion",
            "reviewSequenceUpdatedAt",
            "reviewSequenceCountLabel",
            "reviewSequenceItems",
            "clawperch.release-evidence-review-sequence.v1",
            "评审顺序 6 项",
            "Runtime evidence review",
            "Privacy evidence review",
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 31 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 31 rendering",
        text,
        [
            'aria-label="发布就绪证据评审顺序"',
            "发布证据评审顺序",
            "releaseReadiness.reviewSequenceCountLabel",
            "releaseReadiness.reviewSequenceItems",
        ],
    )
    forbidden = [
        "导出评审顺序",
        "运行评审顺序门禁",
        "记录评审进度",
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
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel review sequence must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 31 test",
        test_text,
        [
            "发布证据评审顺序",
            "评审顺序 6 项",
            "Runtime evidence review",
            "Privacy evidence review",
            "导出评审顺序",
            "运行评审顺序门禁",
            "记录评审进度",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 31 section",
        readme,
        [
            "### Phase 31 Release Evidence Review Sequence",
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
            "static release evidence review sequence",
            "does not enable logs ingestion",
            "review-state persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 31 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 31 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 31 planning docs", planning_combined, ["Release Evidence Review Sequence", "Phase 31"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 31 handoff docs", handoff_combined, ["Phase 31"])
    require_tokens(
        "Phase 31 handoff docs",
        handoff_combined,
        ["pnpm verify:phase31-release-evidence-review-sequence-gate"],
    )
    require_tokens("Phase 31 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 31 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE31_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase30_circularity() -> None:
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
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase31-release-evidence-review-sequence-gate",
            "phase31-release",
            "include-evidence-review-sequence",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 31: {', '.join(hits)}")


def verify_phase30_generator_independence() -> None:
    backup = REVIEW_SEQUENCE.with_suffix(".json.phase31-verifier-backup")
    REVIEW_SEQUENCE.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(REVIEW_SEQUENCE)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_review_sequence()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase30_circularity()
    verify_phase30_generator_independence()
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
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase30-release-evidence-acceptance-checklist-gate"])
    run(["git", "diff", "--check"])
    print("Phase 31 release evidence review sequence verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
