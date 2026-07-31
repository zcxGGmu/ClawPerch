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
ADR = ROOT / "docs" / "architecture" / "adr-0017-release-readiness-review-checklist.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-27-clawperch-v5-release-readiness-review-checklist-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-27-clawperch-v5-phase20-release-readiness-review-checklist.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase20_release_readiness_review_checklist.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase20_release_readiness_review_checklist.py"
EXPECTED_COMMANDS = [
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
EXPECTED_REVIEW_ITEMS = [
    {
        "id": "current-gate-chain",
        "label": "确认当前安全门禁链仍然同步",
        "category": "gate-chain",
        "evidenceCommand": "pnpm verify:phase19-release-readiness-history-gate",
        "requiredStatus": "passed",
    },
    {
        "id": "metadata-sync",
        "label": "确认 Settings 静态元数据仍由离线生成器同步",
        "category": "metadata-sync",
        "evidenceCommand": "pnpm verify:phase18-release-readiness-sync-gate",
        "requiredStatus": "passed",
    },
    {
        "id": "history-snapshot",
        "label": "确认发布历史快照仍然脱敏且完整",
        "category": "history-snapshot",
        "evidenceCommand": "pnpm verify:phase19-release-readiness-history-gate",
        "requiredStatus": "passed",
    },
    {
        "id": "blocked-scope-review",
        "label": "确认高风险范围仍保持阻止",
        "category": "blocked-scope-review",
        "evidenceCommand": "pnpm verify:phase16-safety-index-gate",
        "requiredStatus": "passed",
    },
    {
        "id": "handoff-freshness",
        "label": "确认状态交接和启动提示保持最新",
        "category": "handoff-freshness",
        "evidenceCommand": "pnpm verify:phase15-safety-handoff-gate",
        "requiredStatus": "passed",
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
PHASE20_PLANNING_CHECKPOINT = "063fee8 docs: 规划 Phase 20 发布就绪核对清单"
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
PHASE20_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    REVIEW,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 20 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 20 Release Readiness Review Checklist Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 20: Release Readiness Review Checklist")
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
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE19_VERIFIER,
        PHASE18_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase20-release-readiness-review-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase20-release-readiness-review-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_review() -> None:
    index = load_json(INDEX)
    history = load_json(HISTORY)
    review = load_json(REVIEW)
    if review.get("schemaVersion") != "clawperch.release-readiness-review.v1":
        raise AssertionError("Phase 20 review schemaVersion mismatch")
    if review.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
    ]:
        raise AssertionError("Phase 20 review generatedFrom mismatch")
    if review.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Phase 20 review blockedScopes must match the safety index")
    if review.get("blockedScopes") != history.get("blockedScopes"):
        raise AssertionError("Phase 20 review blockedScopes must match the history snapshot")
    if review.get("redaction") != index.get("redaction"):
        raise AssertionError("Phase 20 review redaction flags must match the safety index")
    if review.get("redaction") != history.get("redaction"):
        raise AssertionError("Phase 20 review redaction flags must match the history snapshot")
    if review.get("items") != EXPECTED_REVIEW_ITEMS:
        raise AssertionError("Phase 20 review items drifted from the expected release-readiness checklist")

    combined = json.dumps(review, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 20 review checklist contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 20 generated metadata",
        text,
        [
            "ReleaseReadinessReviewItem",
            "reviewSchemaVersion",
            "reviewUpdatedAt",
            "reviewCountLabel",
            "reviewItems",
            "clawperch.release-readiness-review.v1",
            "发布核对 5 项",
            "确认当前安全门禁链仍然同步",
            "确认状态交接和启动提示保持最新",
            "pnpm verify:phase19-release-readiness-history-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 20 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 20 rendering",
        text,
        [
            'aria-label="发布就绪核对清单"',
            "发布核对清单",
            "releaseReadiness.reviewCountLabel",
            "releaseReadiness.reviewItems",
        ],
    )
    forbidden = ["运行核对门禁", "运行历史门禁", "运行安全门禁", "invoke(", "exec(", "readFile", "upload-artifact"]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel review checklist must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 20 test",
        test_text,
        ["发布核对清单", "发布核对 5 项", "确认当前安全门禁链仍然同步", "运行核对门禁"],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 20 section",
        readme,
        [
            "### Phase 20 Release Readiness Review Checklist",
            "pnpm verify:phase20-release-readiness-review-gate",
            "static release-readiness review checklist",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 20 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 20 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 20 planning docs", planning_combined, ["Release Readiness Review Checklist", "Phase 20"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 20 handoff docs", handoff_combined, ["Phase 20", PHASE20_PLANNING_CHECKPOINT])
    require_tokens("Phase 20 handoff docs", handoff_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 20 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 20 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE20_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_or_phase19_circularity() -> None:
    for label, path in [("Phase 18", PHASE18_VERIFIER), ("Phase 19", PHASE19_VERIFIER)]:
        text = read_text(path)
        forbidden = ["verify:phase20-release-readiness-review-gate", "phase20-release-readiness"]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 20: {', '.join(hits)}")


def verify_phase19_generator_independence() -> None:
    backup = REVIEW.with_suffix(".json.phase20-verifier-backup")
    REVIEW.rename(backup)
    try:
        run(["python3", "scripts/generate_phase18_release_readiness_metadata.py", "--include-history", "--check"])
    finally:
        backup.rename(REVIEW)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_review()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_or_phase19_circularity()
    verify_phase19_generator_independence()
    run(["python3", "scripts/generate_phase18_release_readiness_metadata.py", "--include-history", "--include-review", "--check"])
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase19-release-readiness-history-gate"])
    run(["git", "diff", "--check"])
    print("Phase 20 release readiness review checklist verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
