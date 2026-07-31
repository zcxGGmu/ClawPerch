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
RELEASE_NOTES = ROOT / "docs" / "release" / "clawperch-v5-mvp-release-notes.md"
QA = ROOT / "docs" / "release" / "clawperch-v5-mvp-qa.md"
ADR = ROOT / "docs" / "architecture" / "adr-0019-release-handoff-packet.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-28-clawperch-v5-release-handoff-packet-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-28-clawperch-v5-phase22-release-handoff-packet.md"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase22_release_handoff_packet.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase22_release_handoff_packet.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase22-release-handoff-packet-gate",
    "pnpm verify:phase21-release-boundary-matrix-gate",
    "pnpm verify:phase20-release-readiness-review-gate",
    "pnpm verify:phase19-release-readiness-history-gate",
    "pnpm verify:phase18-release-readiness-sync-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:v5-release",
]
EXPECTED_HANDOFF_ITEMS = [
    {
        "id": "release-notes",
        "label": "Release notes",
        "artifactPath": "docs/release/clawperch-v5-mvp-release-notes.md",
        "evidenceCommand": "pnpm verify:v5-release",
        "reviewFocus": "release scope and known limitations",
    },
    {
        "id": "manual-qa-checklist",
        "label": "Manual QA checklist",
        "artifactPath": "docs/release/clawperch-v5-mvp-qa.md",
        "evidenceCommand": "pnpm verify:v5-release",
        "reviewFocus": "manual smoke coverage and release decision",
    },
    {
        "id": "safety-gate-index",
        "label": "Safety gate index",
        "artifactPath": "docs/release/clawperch-v5-safety-gate-index.json",
        "evidenceCommand": "pnpm verify:phase16-safety-index-gate",
        "reviewFocus": "current safety gate order and blocked scopes",
    },
    {
        "id": "release-history",
        "label": "Release readiness history",
        "artifactPath": "docs/release/clawperch-v5-release-readiness-history.json",
        "evidenceCommand": "pnpm verify:phase19-release-readiness-history-gate",
        "reviewFocus": "sanitized phase history and gate evidence",
    },
    {
        "id": "release-review-checklist",
        "label": "Release readiness review checklist",
        "artifactPath": "docs/release/clawperch-v5-release-readiness-review.json",
        "evidenceCommand": "pnpm verify:phase20-release-readiness-review-gate",
        "reviewFocus": "reviewer checklist before handoff",
    },
    {
        "id": "boundary-matrix",
        "label": "Release readiness boundary matrix",
        "artifactPath": "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "evidenceCommand": "pnpm verify:phase21-release-boundary-matrix-gate",
        "reviewFocus": "allowed and blocked operating boundaries",
    },
    {
        "id": "startup-handoff",
        "label": "Next startup prompt",
        "artifactPath": "tasks/next-startup-prompt.md",
        "evidenceCommand": "pnpm verify:phase15-safety-handoff-gate",
        "reviewFocus": "restart instructions and unfinished scope",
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
PHASE22_PLANNING_CHECKPOINT = "cbbc4d4 docs: 规划 Phase 22 发布交接包"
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
PHASE22_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    HANDOFF,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 22 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 22 Release Handoff Packet Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 22: Release Handoff Packet")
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
        PHASE21_VERIFIER,
        PHASE20_VERIFIER,
        PHASE19_VERIFIER,
        PHASE18_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase22-release-handoff-packet-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase22-release-handoff-packet-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_handoff() -> None:
    index = load_json(INDEX)
    history = load_json(HISTORY)
    review = load_json(REVIEW)
    boundary = load_json(BOUNDARY)
    handoff = load_json(HANDOFF)
    if handoff.get("schemaVersion") != "clawperch.release-handoff-packet.v1":
        raise AssertionError("Phase 22 handoff packet schemaVersion mismatch")
    if handoff.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
        "tasks/next-startup-prompt.md",
    ]:
        raise AssertionError("Phase 22 handoff packet generatedFrom mismatch")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
    ]:
        if handoff.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Phase 22 handoff packet blockedScopes must match {label}")
        if handoff.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Phase 22 handoff packet redaction flags must match {label}")
    if handoff.get("items") != EXPECTED_HANDOFF_ITEMS:
        raise AssertionError("Phase 22 handoff packet items drifted from the expected release handoff packet")

    for item in EXPECTED_HANDOFF_ITEMS:
        artifact_path = item["artifactPath"]
        if artifact_path.startswith("/") or ".." in artifact_path:
            raise AssertionError("Phase 22 handoff packet artifact paths must be repository-relative")
        if not (ROOT / artifact_path).is_file():
            raise AssertionError(f"Phase 22 handoff artifact does not exist: {artifact_path}")

    combined = json.dumps(handoff, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 22 handoff packet contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 22 generated metadata",
        text,
        [
            "ReleaseReadinessHandoffItem",
            "handoffSchemaVersion",
            "handoffUpdatedAt",
            "handoffCountLabel",
            "handoffItems",
            "clawperch.release-handoff-packet.v1",
            "交接包 7 项",
            "Release notes",
            "Manual QA checklist",
            "Next startup prompt",
            "docs/release/clawperch-v5-mvp-release-notes.md",
            "tasks/next-startup-prompt.md",
            "pnpm verify:phase21-release-boundary-matrix-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 22 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 22 rendering",
        text,
        [
            'aria-label="发布就绪交接包"',
            "发布交接包",
            "releaseReadiness.handoffCountLabel",
            "releaseReadiness.handoffItems",
        ],
    )
    forbidden = [
        "导出交接包",
        "运行边界门禁",
        "运行核对门禁",
        "运行历史门禁",
        "运行安全门禁",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel handoff packet must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 22 test",
        test_text,
        ["发布交接包", "交接包 7 项", "Release notes", "Next startup prompt", "导出交接包"],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 22 section",
        readme,
        [
            "### Phase 22 Release Handoff Packet",
            "pnpm verify:phase22-release-handoff-packet-gate",
            "static release handoff packet",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 22 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 22 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 22 planning docs", planning_combined, ["Release Handoff Packet", "Phase 22"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 22 handoff docs", handoff_combined, ["Phase 22", PHASE22_PLANNING_CHECKPOINT])
    require_tokens("Phase 22 handoff docs", handoff_combined, ["pnpm verify:phase22-release-handoff-packet-gate"])
    require_tokens("Phase 22 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 22 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE22_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase21_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
        ("Phase 21", PHASE21_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = ["verify:phase22-release-handoff-packet-gate", "phase22-release", "include-handoff"]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 22: {', '.join(hits)}")


def verify_phase21_generator_independence() -> None:
    backup = HANDOFF.with_suffix(".json.phase22-verifier-backup")
    HANDOFF.rename(backup)
    try:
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
    finally:
        backup.rename(HANDOFF)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_handoff()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase21_circularity()
    verify_phase21_generator_independence()
    run(
        [
            "python3",
            "scripts/generate_phase18_release_readiness_metadata.py",
            "--include-history",
            "--include-review",
            "--include-boundary",
            "--include-handoff",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase21-release-boundary-matrix-gate"])
    run(["git", "diff", "--check"])
    print("Phase 22 release handoff packet verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
