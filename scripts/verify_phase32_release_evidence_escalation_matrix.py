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
REVIEW_SEQUENCE = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-review-sequence.json"
ESCALATION_MATRIX = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-escalation-matrix.json"
ADR = ROOT / "docs" / "architecture" / "adr-0029-release-evidence-escalation-matrix.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-30-clawperch-v5-release-evidence-escalation-matrix-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-30-clawperch-v5-phase32-release-evidence-escalation-matrix.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase32_release_evidence_escalation_matrix.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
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

EXPECTED_SCRIPT = "python3 scripts/verify_phase32_release_evidence_escalation_matrix.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
    "pnpm verify:phase31-release-evidence-review-sequence-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_ESCALATION_ITEMS = [
    {
        "id": "runtime-evidence-escalation",
        "label": "Runtime evidence escalation",
        "reviewSequenceItemId": "runtime-evidence-review",
        "escalationOrder": 1,
        "escalationTrigger": "Runtime review stop condition is present in static evidence.",
        "safeResponse": "Pause evidence review and re-run the bounded release evidence gates before continuing.",
        "evidenceCommands": [
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
        ],
    },
    {
        "id": "scanner-evidence-escalation",
        "label": "Scanner evidence escalation",
        "reviewSequenceItemId": "scanner-evidence-review",
        "escalationOrder": 2,
        "escalationTrigger": "Scanner review stop condition is present in static evidence.",
        "safeResponse": "Pause scanner evidence review and confirm allowlist-only metadata evidence before continuing.",
        "evidenceCommands": [
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-evidence-escalation",
        "label": "Command evidence escalation",
        "reviewSequenceItemId": "command-evidence-review",
        "escalationOrder": 3,
        "escalationTrigger": "Command review stop condition is present in static evidence.",
        "safeResponse": "Pause command evidence review and confirm dangerous commands remain blocked before continuing.",
        "evidenceCommands": [
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-evidence-escalation",
        "label": "Privacy evidence escalation",
        "reviewSequenceItemId": "privacy-evidence-review",
        "escalationOrder": 4,
        "escalationTrigger": "Privacy review stop condition is present in static evidence.",
        "safeResponse": "Pause release evidence review and confirm sensitive markers stay redacted before continuing.",
        "evidenceCommands": [
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "pnpm verify:sensitive",
            "pnpm verify:phase31-release-evidence-review-sequence-gate",
        ],
    },
    {
        "id": "artifact-evidence-escalation",
        "label": "Artifact evidence escalation",
        "reviewSequenceItemId": "artifact-evidence-review",
        "escalationOrder": 5,
        "escalationTrigger": "Artifact review stop condition is present in static evidence.",
        "safeResponse": "Pause artifact evidence review and confirm checked-in release artifacts remain text-only.",
        "evidenceCommands": [
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    },
    {
        "id": "handoff-evidence-escalation",
        "label": "Handoff evidence escalation",
        "reviewSequenceItemId": "handoff-evidence-review",
        "escalationOrder": 6,
        "escalationTrigger": "Handoff review stop condition is present in static evidence.",
        "safeResponse": "Pause handoff evidence review and refresh startup status before continuing.",
        "evidenceCommands": [
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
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
    "reviewProgress",
    "escalationState",
    "escalationProgress",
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
PHASE32_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    ESCALATION_MATRIX,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 32 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 32 Release Evidence Escalation Matrix Checkpoint")
        end = text.index("\n## Phase 31", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 32: Release Evidence Escalation Matrix")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    if path == README:
        start = text.index("### Phase 32 Release Evidence Escalation Matrix")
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
        REVIEW_SEQUENCE,
        ESCALATION_MATRIX,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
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
    actual = package_json.get("scripts", {}).get("verify:phase32-release-evidence-escalation-matrix-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase32-release-evidence-escalation-matrix-gate")


def verify_escalation_matrix() -> None:
    index = load_json(INDEX)
    review_sequence = load_json(REVIEW_SEQUENCE)
    escalation_matrix = load_json(ESCALATION_MATRIX)

    if escalation_matrix.get("schemaVersion") != "clawperch.release-evidence-escalation-matrix.v1":
        raise AssertionError("Phase 32 escalation matrix schemaVersion mismatch")
    if escalation_matrix.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-review-sequence.json",
    ]:
        raise AssertionError("Phase 32 escalation matrix generatedFrom mismatch")
    for source in [index, review_sequence]:
        if escalation_matrix.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 32 escalation matrix blockedScopes must match upstream metadata")
        if escalation_matrix.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 32 escalation matrix redaction flags must match upstream metadata")
    if escalation_matrix.get("items") != EXPECTED_ESCALATION_ITEMS:
        raise AssertionError("Phase 32 escalation matrix items drifted from the expected matrix")

    review_ids = {
        item.get("id")
        for item in review_sequence.get("items", [])
        if isinstance(item, dict)
    }
    for expected_order, item in enumerate(escalation_matrix["items"], start=1):
        if item["reviewSequenceItemId"] not in review_ids:
            raise AssertionError(
                f"Phase 32 escalation matrix references unknown review id: {item['reviewSequenceItemId']}"
            )
        if item["escalationOrder"] != expected_order:
            raise AssertionError("Phase 32 escalation matrix escalationOrder must be contiguous and ordered")
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 32 escalation matrix commands must be pnpm verify labels")

    combined = json.dumps(escalation_matrix, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 32 escalation matrix contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 32 generated metadata",
        text,
        [
            "ReleaseReadinessEscalationMatrixItem",
            "escalationMatrixSchemaVersion",
            "escalationMatrixUpdatedAt",
            "escalationMatrixCountLabel",
            "escalationMatrixItems",
            "clawperch.release-evidence-escalation-matrix.v1",
            "升级矩阵 6 项",
            "Runtime evidence escalation",
            "Privacy evidence escalation",
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 32 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 32 rendering",
        text,
        [
            'aria-label="发布就绪证据升级矩阵"',
            "发布证据升级矩阵",
            "releaseReadiness.escalationMatrixCountLabel",
            "releaseReadiness.escalationMatrixItems",
        ],
    )
    forbidden = [
        "导出升级矩阵",
        "运行升级矩阵门禁",
        "记录升级状态",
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
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel escalation matrix must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 32 test",
        test_text,
        [
            "发布证据升级矩阵",
            "升级矩阵 6 项",
            "Runtime evidence escalation",
            "Privacy evidence escalation",
            "导出升级矩阵",
            "运行升级矩阵门禁",
            "记录升级状态",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 32 section",
        readme,
        [
            "### Phase 32 Release Evidence Escalation Matrix",
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "static release evidence escalation matrix",
            "does not enable logs ingestion",
            "review-state persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 32 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 32 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 32 planning docs", planning_combined, ["Release Evidence Escalation Matrix", "Phase 32"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 32 handoff docs", handoff_combined, ["Phase 32"])
    require_tokens(
        "Phase 32 handoff docs",
        handoff_combined,
        ["pnpm verify:phase32-release-evidence-escalation-matrix-gate"],
    )
    require_tokens("Phase 32 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 32 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE32_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase31_circularity() -> None:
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
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase32-release-evidence-escalation-matrix-gate",
            "phase32-release",
            "include-evidence-escalation-matrix",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 32: {', '.join(hits)}")


def verify_phase31_generator_independence() -> None:
    backup = ESCALATION_MATRIX.with_suffix(".json.phase32-verifier-backup")
    ESCALATION_MATRIX.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(ESCALATION_MATRIX)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_escalation_matrix()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase31_circularity()
    verify_phase31_generator_independence()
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
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase31-release-evidence-review-sequence-gate"])
    run(["git", "diff", "--check"])
    print("Phase 32 release evidence escalation matrix verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
