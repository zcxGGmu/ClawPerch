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
BOUNDARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-boundary-matrix.json"
GLOSSARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-glossary.json"
EVIDENCE_CATALOG = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-catalog.json"
COVERAGE_MATRIX = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-coverage-matrix.json"
ADR = ROOT / "docs" / "architecture" / "adr-0026-release-evidence-coverage-matrix.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-29-clawperch-v5-release-evidence-coverage-matrix-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-29-clawperch-v5-phase29-release-evidence-coverage-matrix.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase29_release_evidence_coverage_matrix.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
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

EXPECTED_SCRIPT = "python3 scripts/verify_phase29_release_evidence_coverage_matrix.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase29-release-evidence-coverage-matrix-gate",
    "pnpm verify:phase28-release-evidence-catalog-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_COVERAGE_ITEMS = [
    {
        "id": "runtime-boundary-coverage",
        "label": "Runtime boundary coverage",
        "coveredBoundary": "fixture default and disabled real providers",
        "evidenceItemIds": ["gate-chain-evidence", "static-metadata-evidence"],
        "gateCommands": [
            "pnpm verify:phase8-release-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
        "reviewerCheck": "Confirm fixture mode remains deterministic and real providers stay disabled by default.",
    },
    {
        "id": "scanner-boundary-coverage",
        "label": "Scanner boundary coverage",
        "coveredBoundary": "Local Scanner allowlist-only and metadata summaries only",
        "evidenceItemIds": ["gate-chain-evidence", "sensitive-boundary-evidence"],
        "gateCommands": [
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
        "reviewerCheck": "Confirm scanner coverage stays tied to allowlisted roots and never records file contents.",
    },
    {
        "id": "command-boundary-coverage",
        "label": "Command boundary coverage",
        "coveredBoundary": "Command Broker dangerous command block",
        "evidenceItemIds": ["gate-chain-evidence", "troubleshooting-evidence"],
        "gateCommands": [
            "pnpm verify:phase16-safety-index-gate",
            "pnpm verify:phase26-release-troubleshooting-index-gate",
        ],
        "reviewerCheck": "Confirm command evidence stays as labels only and dangerous execution remains blocked.",
    },
    {
        "id": "privacy-redaction-coverage",
        "label": "Privacy redaction coverage",
        "coveredBoundary": "raw payload and raw command output redaction",
        "evidenceItemIds": ["sensitive-boundary-evidence", "static-metadata-evidence"],
        "gateCommands": [
            "pnpm verify:sensitive",
            "pnpm verify:phase28-release-evidence-catalog-gate",
        ],
        "reviewerCheck": (
            "Confirm checked-in metadata contains only sanitized labels, counts, and "
            "repository-relative artifact names."
        ),
    },
    {
        "id": "artifact-boundary-coverage",
        "label": "Artifact boundary coverage",
        "coveredBoundary": "export archive upload external link and local file-open blocked",
        "evidenceItemIds": ["handoff-evidence", "release-candidate-evidence"],
        "gateCommands": [
            "pnpm verify:phase22-release-handoff-packet-gate",
            "pnpm verify:v5-release",
        ],
        "reviewerCheck": (
            "Confirm release evidence remains checked-in and does not create downloads, "
            "archives, uploads, or link actions."
        ),
    },
    {
        "id": "handoff-coverage",
        "label": "Handoff coverage",
        "coveredBoundary": "restart handoff and operator troubleshooting continuity",
        "evidenceItemIds": ["handoff-evidence", "troubleshooting-evidence"],
        "gateCommands": [
            "pnpm verify:phase15-safety-handoff-gate",
            "pnpm verify:phase26-release-troubleshooting-index-gate",
        ],
        "reviewerCheck": "Confirm restart instructions and safe failure response stay synchronized with the latest checkpoint.",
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
PHASE29_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    COVERAGE_MATRIX,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 29 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 29 Release Evidence Coverage Matrix Checkpoint")
        end = text.index("\n## Phase 28", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 29: Release Evidence Coverage Matrix")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    if path == README:
        start = text.index("### Phase 29 Release Evidence Coverage Matrix")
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
        BOUNDARY,
        GLOSSARY,
        EVIDENCE_CATALOG,
        COVERAGE_MATRIX,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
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
    actual = package_json.get("scripts", {}).get("verify:phase29-release-evidence-coverage-matrix-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase29-release-evidence-coverage-matrix-gate")


def verify_coverage_matrix() -> None:
    index = load_json(INDEX)
    boundary = load_json(BOUNDARY)
    glossary = load_json(GLOSSARY)
    evidence_catalog = load_json(EVIDENCE_CATALOG)
    coverage_matrix = load_json(COVERAGE_MATRIX)

    if coverage_matrix.get("schemaVersion") != "clawperch.release-evidence-coverage-matrix.v1":
        raise AssertionError("Phase 29 coverage matrix schemaVersion mismatch")
    if coverage_matrix.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-readiness-glossary.json",
        "docs/release/clawperch-v5-release-evidence-catalog.json",
    ]:
        raise AssertionError("Phase 29 coverage matrix generatedFrom mismatch")
    for source in [index, boundary, glossary, evidence_catalog]:
        if coverage_matrix.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 29 coverage matrix blockedScopes must match upstream metadata")
        if coverage_matrix.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 29 coverage matrix redaction flags must match upstream metadata")
    if coverage_matrix.get("items") != EXPECTED_COVERAGE_ITEMS:
        raise AssertionError("Phase 29 coverage matrix items drifted from the expected sequence")

    catalog_ids = {
        item.get("id")
        for item in evidence_catalog.get("items", [])
        if isinstance(item, dict)
    }
    for item in coverage_matrix["items"]:
        for evidence_id in item["evidenceItemIds"]:
            if evidence_id not in catalog_ids:
                raise AssertionError(f"Phase 29 coverage matrix references unknown evidence id: {evidence_id}")
        for command in item["gateCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 29 coverage matrix commands must be pnpm verify labels")

    combined = json.dumps(coverage_matrix, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 29 coverage matrix contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 29 generated metadata",
        text,
        [
            "ReleaseReadinessCoverageMatrixItem",
            "coverageMatrixSchemaVersion",
            "coverageMatrixUpdatedAt",
            "coverageMatrixCountLabel",
            "coverageMatrixItems",
            "clawperch.release-evidence-coverage-matrix.v1",
            "覆盖矩阵 6 项",
            "Runtime boundary coverage",
            "Privacy redaction coverage",
            "pnpm verify:phase28-release-evidence-catalog-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 29 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 29 rendering",
        text,
        [
            'aria-label="发布就绪证据覆盖矩阵"',
            "发布证据覆盖矩阵",
            "releaseReadiness.coverageMatrixCountLabel",
            "releaseReadiness.coverageMatrixItems",
        ],
    )
    forbidden = [
        "导出覆盖矩阵",
        "运行覆盖矩阵门禁",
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
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel coverage matrix must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 29 test",
        test_text,
        [
            "发布证据覆盖矩阵",
            "覆盖矩阵 6 项",
            "Runtime boundary coverage",
            "Privacy redaction coverage",
            "导出覆盖矩阵",
            "运行覆盖矩阵门禁",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 29 section",
        readme,
        [
            "### Phase 29 Release Evidence Coverage Matrix",
            "pnpm verify:phase29-release-evidence-coverage-matrix-gate",
            "static release evidence coverage matrix",
            "does not enable logs ingestion",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 29 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 29 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 29 planning docs", planning_combined, ["Release Evidence Coverage Matrix", "Phase 29"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 29 handoff docs", handoff_combined, ["Phase 29"])
    require_tokens(
        "Phase 29 handoff docs",
        handoff_combined,
        ["pnpm verify:phase29-release-evidence-coverage-matrix-gate"],
    )
    require_tokens("Phase 29 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 29 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE29_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase28_circularity() -> None:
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
    ]:
        text = read_text(path)
        forbidden = [
            "verify:phase29-release-evidence-coverage-matrix-gate",
            "phase29-release",
            "include-coverage-matrix",
        ]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 29: {', '.join(hits)}")


def verify_phase28_generator_independence() -> None:
    backup = COVERAGE_MATRIX.with_suffix(".json.phase29-verifier-backup")
    COVERAGE_MATRIX.rename(backup)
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
                "--check",
            ]
        )
    finally:
        backup.rename(COVERAGE_MATRIX)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_coverage_matrix()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase28_circularity()
    verify_phase28_generator_independence()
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
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase28-release-evidence-catalog-gate"])
    run(["git", "diff", "--check"])
    print("Phase 29 release evidence coverage matrix verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
