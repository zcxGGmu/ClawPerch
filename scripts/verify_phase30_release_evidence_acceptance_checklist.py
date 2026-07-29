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
EVIDENCE_CATALOG = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-catalog.json"
COVERAGE_MATRIX = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-coverage-matrix.json"
ACCEPTANCE_CHECKLIST = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-acceptance-checklist.json"
)
ADR = ROOT / "docs" / "architecture" / "adr-0027-release-evidence-acceptance-checklist.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-29-clawperch-v5-release-evidence-acceptance-checklist-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-29-clawperch-v5-phase30-release-evidence-acceptance-checklist.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase30_release_evidence_acceptance_checklist.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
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

EXPECTED_SCRIPT = "python3 scripts/verify_phase30_release_evidence_acceptance_checklist.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
    "pnpm verify:phase29-release-evidence-coverage-matrix-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_ACCEPTANCE_ITEMS = [
    {
        "id": "runtime-evidence-acceptance",
        "label": "Runtime evidence acceptance",
        "coverageMatrixItemId": "runtime-boundary-coverage",
        "acceptanceCriteria": [
            "Fixture mode evidence is current and deterministic.",
            "Real provider evidence confirms disabled-by-default behavior.",
        ],
        "rejectionTriggers": [
            "Any checked-in evidence implies a runtime source read from Settings.",
        ],
        "evidenceCommands": [
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
            "pnpm verify:phase8-release-gate",
        ],
    },
    {
        "id": "scanner-evidence-acceptance",
        "label": "Scanner evidence acceptance",
        "coverageMatrixItemId": "scanner-boundary-coverage",
        "acceptanceCriteria": [
            "Local Scanner evidence names allowlist enforcement only.",
            "Evidence stays metadata/summaries-only and excludes file contents.",
        ],
        "rejectionTriggers": [
            "Any evidence stores scanner file contents or non-allowlisted local paths.",
        ],
        "evidenceCommands": [
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-evidence-acceptance",
        "label": "Command evidence acceptance",
        "coverageMatrixItemId": "command-boundary-coverage",
        "acceptanceCriteria": [
            "Command Broker evidence confirms dangerous commands remain blocked.",
            "Settings evidence stores command labels only.",
        ],
        "rejectionTriggers": [
            "Any acceptance item suggests shell execution or raw command output retention.",
        ],
        "evidenceCommands": [
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-evidence-acceptance",
        "label": "Privacy evidence acceptance",
        "coverageMatrixItemId": "privacy-redaction-coverage",
        "acceptanceCriteria": [
            "Sensitive marker scan stays green.",
            "Generated metadata contains sanitized labels and repository-relative artifact names only.",
        ],
        "rejectionTriggers": [
            "Any raw provider payload, prompt, full log body, or command output appears in checked-in metadata.",
        ],
        "evidenceCommands": [
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
            "pnpm verify:sensitive",
            "pnpm verify:phase29-release-evidence-coverage-matrix-gate",
        ],
    },
    {
        "id": "artifact-evidence-acceptance",
        "label": "Artifact evidence acceptance",
        "coverageMatrixItemId": "artifact-boundary-coverage",
        "acceptanceCriteria": [
            "Release evidence remains checked-in and repository-local.",
            "UI renders text only without export archive upload link or file-open actions.",
        ],
        "rejectionTriggers": [
            "Any UI action exports, archives, uploads, opens links, or opens local files.",
        ],
        "evidenceCommands": [
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    },
    {
        "id": "handoff-evidence-acceptance",
        "label": "Handoff evidence acceptance",
        "coverageMatrixItemId": "handoff-coverage",
        "acceptanceCriteria": [
            "Next-startup prompt names latest checkpoint and blocked scopes.",
            "Operator troubleshooting evidence stays aligned with handoff instructions.",
        ],
        "rejectionTriggers": [
            "Any handoff evidence omits latest git status and git log startup checks.",
        ],
        "evidenceCommands": [
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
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
PHASE30_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    ACCEPTANCE_CHECKLIST,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 30 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 30 Release Evidence Acceptance Checklist Checkpoint")
        end = text.index("\n## Phase 29", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 30: Release Evidence Acceptance Checklist")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    if path == README:
        start = text.index("### Phase 30 Release Evidence Acceptance Checklist")
        end = text.index("\n### Frontend Fixture Verification", start)
        return text[start:end]
    return text


def verify_no_forbidden_markers(path: Path) -> None:
    hits = forbidden_hits(path, scan_text(path))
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
        EVIDENCE_CATALOG,
        COVERAGE_MATRIX,
        ACCEPTANCE_CHECKLIST,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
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
    actual = package_json.get("scripts", {}).get("verify:phase30-release-evidence-acceptance-checklist-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase30-release-evidence-acceptance-checklist-gate")


def verify_acceptance_checklist() -> None:
    index = load_json(INDEX)
    evidence_catalog = load_json(EVIDENCE_CATALOG)
    coverage_matrix = load_json(COVERAGE_MATRIX)
    acceptance_checklist = load_json(ACCEPTANCE_CHECKLIST)

    if acceptance_checklist.get("schemaVersion") != "clawperch.release-evidence-acceptance-checklist.v1":
        raise AssertionError("Phase 30 acceptance checklist schemaVersion mismatch")
    if acceptance_checklist.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-catalog.json",
        "docs/release/clawperch-v5-release-evidence-coverage-matrix.json",
    ]:
        raise AssertionError("Phase 30 acceptance checklist generatedFrom mismatch")
    for source in [index, evidence_catalog, coverage_matrix]:
        if acceptance_checklist.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 30 acceptance checklist blockedScopes must match upstream metadata")
        if acceptance_checklist.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 30 acceptance checklist redaction flags must match upstream metadata")
    if acceptance_checklist.get("items") != EXPECTED_ACCEPTANCE_ITEMS:
        raise AssertionError("Phase 30 acceptance checklist items drifted from the expected sequence")

    coverage_ids = {
        item.get("id")
        for item in coverage_matrix.get("items", [])
        if isinstance(item, dict)
    }
    for item in acceptance_checklist["items"]:
        if item["coverageMatrixItemId"] not in coverage_ids:
            raise AssertionError(
                f"Phase 30 acceptance checklist references unknown coverage id: {item['coverageMatrixItemId']}"
            )
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 30 acceptance checklist commands must be pnpm verify labels")

    combined = json.dumps(acceptance_checklist, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 30 acceptance checklist contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 30 generated metadata",
        text,
        [
            "ReleaseReadinessAcceptanceChecklistItem",
            "acceptanceChecklistSchemaVersion",
            "acceptanceChecklistUpdatedAt",
            "acceptanceChecklistCountLabel",
            "acceptanceChecklistItems",
            "clawperch.release-evidence-acceptance-checklist.v1",
            "验收清单 6 项",
            "Runtime evidence acceptance",
            "Privacy evidence acceptance",
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 30 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 30 rendering",
        text,
        [
            'aria-label="发布就绪证据验收清单"',
            "发布证据验收清单",
            "releaseReadiness.acceptanceChecklistCountLabel",
            "releaseReadiness.acceptanceChecklistItems",
        ],
    )
    forbidden = [
        "导出验收清单",
        "运行验收门禁",
        "记录验收结果",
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
        "acceptanceState",
        "reviewState",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel acceptance checklist must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 30 test",
        test_text,
        [
            "发布证据验收清单",
            "验收清单 6 项",
            "Runtime evidence acceptance",
            "Privacy evidence acceptance",
            "导出验收清单",
            "运行验收门禁",
            "记录验收结果",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 30 section",
        readme,
        [
            "### Phase 30 Release Evidence Acceptance Checklist",
            "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
            "static release evidence acceptance checklist",
            "does not enable logs ingestion",
            "review-state persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 30 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 30 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 30 planning docs", planning_combined, ["Release Evidence Acceptance Checklist", "Phase 30"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 30 handoff docs", handoff_combined, ["Phase 30"])
    require_tokens(
        "Phase 30 handoff docs",
        handoff_combined,
        ["pnpm verify:phase30-release-evidence-acceptance-checklist-gate"],
    )
    require_tokens("Phase 30 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 30 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE30_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase29_circularity() -> None:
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
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase30-release-evidence-acceptance-checklist-gate",
            "phase30-release",
            "include-acceptance-checklist",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 30: {', '.join(hits)}")


def verify_phase29_generator_independence() -> None:
    backup = ACCEPTANCE_CHECKLIST.with_suffix(".json.phase30-verifier-backup")
    ACCEPTANCE_CHECKLIST.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(ACCEPTANCE_CHECKLIST)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_acceptance_checklist()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase29_circularity()
    verify_phase29_generator_independence()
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
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase29-release-evidence-coverage-matrix-gate"])
    run(["git", "diff", "--check"])
    print("Phase 30 release evidence acceptance checklist verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
