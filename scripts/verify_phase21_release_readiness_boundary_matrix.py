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
ADR = ROOT / "docs" / "architecture" / "adr-0018-release-readiness-boundary-matrix.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-28-clawperch-v5-release-readiness-boundary-matrix-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-28-clawperch-v5-phase21-release-readiness-boundary-matrix.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase21_release_readiness_boundary_matrix.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase21_release_readiness_boundary_matrix.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase21-release-boundary-matrix-gate",
    "pnpm verify:phase20-release-readiness-review-gate",
    "pnpm verify:phase19-release-readiness-history-gate",
    "pnpm verify:phase18-release-readiness-sync-gate",
    "pnpm verify:phase17-release-readiness-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase14-safety-chain-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
]
EXPECTED_BOUNDARY_ITEMS = [
    {
        "id": "fixture-determinism",
        "label": "Fixture mode deterministic",
        "allowedState": "checked-in fixture metadata only",
        "blockedState": "real providers disabled by default",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "local-scanner-boundary",
        "label": "Local Scanner allowlist-only",
        "allowedState": "metadata/summaries-only",
        "blockedState": "broad scanner access blocked",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "command-broker-boundary",
        "label": "Command Broker dangerous commands blocked",
        "allowedState": "typed safe/guarded previews only",
        "blockedState": "dangerous commands blocked",
        "evidenceCommand": "pnpm verify:phase16-safety-index-gate",
    },
    {
        "id": "raw-payload-boundary",
        "label": "Raw payload retention blocked",
        "allowedState": "sanitized metadata only",
        "blockedState": "raw provider payload and raw command output blocked",
        "evidenceCommand": "pnpm verify:sensitive",
    },
    {
        "id": "release-metadata-boundary",
        "label": "Release readiness remains static",
        "allowedState": "checked-in JSON and generated TypeScript only",
        "blockedState": "runtime gate execution blocked",
        "evidenceCommand": "pnpm verify:phase20-release-readiness-review-gate",
    },
    {
        "id": "ci-artifact-boundary",
        "label": "CI artifact upload blocked",
        "allowedState": "local gate labels only",
        "blockedState": "CI artifact upload blocked",
        "evidenceCommand": "pnpm verify:phase13-ci-safety-refresh-gate",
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
PHASE21_PLANNING_CHECKPOINT = "e87917d docs: 规划 Phase 21 发布边界矩阵"
FORBIDDEN_MARKERS = [
    "@tauri-apps/api",
    "node:fs",
    "fs/promises",
    "child_process",
    "subprocess.Popen",
    "actions/upload-artifact",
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
PHASE21_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    BOUNDARY,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 21 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 21 Release Readiness Boundary Matrix Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 21: Release Readiness Boundary Matrix")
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
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE20_VERIFIER,
        PHASE19_VERIFIER,
        PHASE18_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase21-release-boundary-matrix-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase21-release-boundary-matrix-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_boundary() -> None:
    index = load_json(INDEX)
    history = load_json(HISTORY)
    review = load_json(REVIEW)
    boundary = load_json(BOUNDARY)
    if boundary.get("schemaVersion") != "clawperch.release-readiness-boundary-matrix.v1":
        raise AssertionError("Phase 21 boundary matrix schemaVersion mismatch")
    if boundary.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
    ]:
        raise AssertionError("Phase 21 boundary matrix generatedFrom mismatch")
    if boundary.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Phase 21 boundary matrix blockedScopes must match the safety index")
    if boundary.get("blockedScopes") != history.get("blockedScopes"):
        raise AssertionError("Phase 21 boundary matrix blockedScopes must match the history snapshot")
    if boundary.get("blockedScopes") != review.get("blockedScopes"):
        raise AssertionError("Phase 21 boundary matrix blockedScopes must match the review checklist")
    if boundary.get("redaction") != index.get("redaction"):
        raise AssertionError("Phase 21 boundary matrix redaction flags must match the safety index")
    if boundary.get("redaction") != history.get("redaction"):
        raise AssertionError("Phase 21 boundary matrix redaction flags must match the history snapshot")
    if boundary.get("redaction") != review.get("redaction"):
        raise AssertionError("Phase 21 boundary matrix redaction flags must match the review checklist")
    if boundary.get("items") != EXPECTED_BOUNDARY_ITEMS:
        raise AssertionError("Phase 21 boundary matrix items drifted from the expected release-readiness boundary matrix")

    combined = json.dumps(boundary, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 21 boundary matrix contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 21 generated metadata",
        text,
        [
            "ReleaseReadinessBoundaryItem",
            "boundarySchemaVersion",
            "boundaryUpdatedAt",
            "boundaryCountLabel",
            "boundaryItems",
            "clawperch.release-readiness-boundary-matrix.v1",
            "边界矩阵 6 项",
            "Fixture mode deterministic",
            "Command Broker dangerous commands blocked",
            "real providers disabled by default",
            "pnpm verify:phase20-release-readiness-review-gate",
            "pnpm verify:phase13-ci-safety-refresh-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 21 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 21 rendering",
        text,
        [
            'aria-label="发布就绪边界矩阵"',
            "发布边界矩阵",
            "releaseReadiness.boundaryCountLabel",
            "releaseReadiness.boundaryItems",
        ],
    )
    forbidden = ["运行边界门禁", "运行核对门禁", "运行历史门禁", "运行安全门禁", "invoke(", "exec(", "readFile", "upload-artifact"]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel boundary matrix must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 21 test",
        test_text,
        ["发布边界矩阵", "边界矩阵 6 项", "Fixture mode deterministic", "运行边界门禁"],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 21 section",
        readme,
        [
            "### Phase 21 Release Readiness Boundary Matrix",
            "pnpm verify:phase21-release-boundary-matrix-gate",
            "static release-readiness boundary matrix",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 21 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 21 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 21 planning docs", planning_combined, ["Release Readiness Boundary Matrix", "Phase 21"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 21 handoff docs", handoff_combined, ["Phase 21", PHASE21_PLANNING_CHECKPOINT])
    require_tokens("Phase 21 handoff docs", handoff_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 21 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 21 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE21_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_phase19_or_phase20_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = ["verify:phase21-release-boundary-matrix-gate", "phase21-release", "include-boundary"]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 21: {', '.join(hits)}")


def verify_phase20_generator_independence() -> None:
    backup = BOUNDARY.with_suffix(".json.phase21-verifier-backup")
    BOUNDARY.rename(backup)
    try:
        run(
            [
                "python3",
                "scripts/generate_phase18_release_readiness_metadata.py",
                "--include-history",
                "--include-review",
                "--check",
            ]
        )
    finally:
        backup.rename(BOUNDARY)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_boundary()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_phase19_or_phase20_circularity()
    verify_phase20_generator_independence()
    run(
        [
            "python3",
            "scripts/generate_phase18_release_readiness_metadata.py",
            "--include-history",
            "--include-review",
            "--include-boundary",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase20-release-readiness-review-gate"])
    run(["git", "diff", "--check"])
    print("Phase 21 release readiness boundary matrix verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
