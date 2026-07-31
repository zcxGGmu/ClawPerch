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
ADR = ROOT / "docs" / "architecture" / "adr-0016-release-readiness-history-snapshot.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-27-clawperch-v5-release-readiness-history-snapshot-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-27-clawperch-v5-phase19-release-readiness-history-snapshot.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase19_release_readiness_history_snapshot.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase19_release_readiness_history_snapshot.py"
EXPECTED_PHASES = list(range(18, 7, -1))
EXPECTED_COMMANDS = [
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
EXPECTED_HISTORY_COMMANDS = EXPECTED_COMMANDS[1:]
EXPECTED_HISTORY_ENTRIES = [
    {
        "phase": 18,
        "label": "Phase 18 / Release readiness metadata sync",
        "category": "static-metadata-sync",
        "checkpoint": "222c145 feat: 同步 Phase 18 发布就绪元数据",
        "gateCommand": "pnpm verify:phase18-release-readiness-sync-gate",
        "status": "complete",
    },
    {
        "phase": 17,
        "label": "Phase 17 / Settings release readiness panel",
        "category": "read-only-settings-ui",
        "checkpoint": "368fa65 feat: 添加 Phase 17 发布就绪面板",
        "gateCommand": "pnpm verify:phase17-release-readiness-gate",
        "status": "complete",
    },
    {
        "phase": 16,
        "label": "Phase 16 / Safety gate index",
        "category": "release-hardening",
        "checkpoint": "32e40ae test: 添加 Phase 16 安全门禁索引一致性",
        "gateCommand": "pnpm verify:phase16-safety-index-gate",
        "status": "complete",
    },
    {
        "phase": 15,
        "label": "Phase 15 / Safety handoff freshness",
        "category": "handoff-freshness",
        "checkpoint": "e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁",
        "gateCommand": "pnpm verify:phase15-safety-handoff-gate",
        "status": "complete",
    },
    {
        "phase": 14,
        "label": "Phase 14 / Safety evidence chain",
        "category": "evidence-chain",
        "checkpoint": "a55581c test: 对齐 Phase 14 安全门禁证据链",
        "gateCommand": "pnpm verify:phase14-safety-chain-gate",
        "status": "complete",
    },
    {
        "phase": 13,
        "label": "Phase 13 / CI safety refresh",
        "category": "ci-wiring",
        "checkpoint": "c1ba964 ci: 刷新 Phase 13 安全门禁链路",
        "gateCommand": "pnpm verify:phase13-ci-safety-refresh-gate",
        "status": "complete",
    },
    {
        "phase": 12,
        "label": "Phase 12 / Safety manifest",
        "category": "sanitized-evidence",
        "checkpoint": "1a7f71d feat: 添加 Phase 12 安全门禁证据清单",
        "gateCommand": "pnpm verify:phase12-safety-manifest-gate",
        "status": "complete",
    },
    {
        "phase": 11,
        "label": "Phase 11 / Age retention",
        "category": "diagnostic-retention",
        "checkpoint": "533dcf9 feat: 添加 Phase 11 诊断年龄保留策略",
        "gateCommand": "pnpm verify:phase11-age-retention-gate",
        "status": "complete",
    },
    {
        "phase": 10,
        "label": "Phase 10 / CI gate",
        "category": "ci-release-gate",
        "checkpoint": "81ba141 ci: 添加 Phase 10 发布门禁自动化",
        "gateCommand": "pnpm verify:phase10-ci-gate",
        "status": "complete",
    },
    {
        "phase": 9,
        "label": "Phase 9 / Diagnostic retention",
        "category": "diagnostic-status",
        "checkpoint": "ff51673 feat: 添加诊断保留发布门禁",
        "gateCommand": "pnpm verify:phase9-diagnostics-gate",
        "status": "complete",
    },
    {
        "phase": 8,
        "label": "Phase 8 / Read-only real-source release gate",
        "category": "read-only-real-source",
        "checkpoint": "493a086 test: 巩固 Phase 8 真实来源发布门禁",
        "gateCommand": "pnpm verify:phase8-release-gate",
        "status": "complete",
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
PHASE19_PLANNING_CHECKPOINT = "c6b4cfd docs: 规划 Phase 19 发布就绪历史快照"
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
PHASE19_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 19 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 19 Release Readiness History Snapshot Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 19: Release Readiness History Snapshot")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    return text


def verify_no_forbidden_markers(path: Path) -> None:
    text = scan_text(path)
    hits = forbidden_hits(path, text)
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
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE18_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase19-release-readiness-history-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase19-release-readiness-history-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_history() -> None:
    index = load_json(INDEX)
    history = load_json(HISTORY)
    if history.get("schemaVersion") != "clawperch.release-readiness-history.v1":
        raise AssertionError("Phase 19 history schemaVersion mismatch")
    if history.get("generatedFrom") != "docs/release/clawperch-v5-safety-gate-index.json":
        raise AssertionError("Phase 19 history generatedFrom mismatch")
    if history.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Phase 19 history blockedScopes must match the safety index")
    if history.get("redaction") != index.get("redaction"):
        raise AssertionError("Phase 19 history redaction flags must match the safety index")

    entries = history.get("entries")
    if not isinstance(entries, list):
        raise AssertionError("Phase 19 history entries must be a list")
    if entries != EXPECTED_HISTORY_ENTRIES:
        raise AssertionError("Phase 19 history entries drifted from the expected release-readiness records")
    phases = [entry.get("phase") for entry in entries if isinstance(entry, dict)]
    commands = [entry.get("gateCommand") for entry in entries if isinstance(entry, dict)]
    if phases != EXPECTED_PHASES:
        raise AssertionError(f"Phase 19 history phase order mismatch: {phases}")
    if commands != EXPECTED_HISTORY_COMMANDS:
        raise AssertionError(f"Phase 19 history gate commands mismatch: {commands}")
    for entry in entries:
        if not isinstance(entry, dict):
            raise AssertionError("Phase 19 history entries must be objects")
        require_tokens("Phase 19 history entry", "\n".join(str(entry.get(key, "")) for key in entry), ["Phase", "complete"])
        if entry.get("status") != "complete":
            raise AssertionError("Phase 19 history entries must stay complete")

    combined = json.dumps(history, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 19 history contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 19 generated metadata",
        text,
        [
            "ReleaseReadinessHistoryEntry",
            "historySchemaVersion",
            "historyUpdatedAt",
            "historyCountLabel",
            "historyEntries",
            "clawperch.release-readiness-history.v1",
            "发布历史 11 项",
            "Phase 18 / Release readiness metadata sync",
            "Phase 8 / Read-only real-source release gate",
            "222c145 feat: 同步 Phase 18 发布就绪元数据",
            *EXPECTED_HISTORY_COMMANDS,
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 19 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 19 rendering",
        text,
        [
            'aria-label="发布就绪历史"',
            "发布历史",
            "releaseReadiness.historyCountLabel",
            "releaseReadiness.historyEntries",
        ],
    )
    forbidden = ["运行历史门禁", "运行安全门禁", "invoke(", "exec(", "readFile", "upload-artifact"]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel history must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 19 test",
        test_text,
        ["发布历史", "发布历史 11 项", "Phase 18 / Release readiness metadata sync", "运行历史门禁"],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 19 section",
        readme,
        [
            "### Phase 19 Release Readiness History Snapshot",
            "pnpm verify:phase19-release-readiness-history-gate",
            "sanitized release-readiness history",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 19 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 19 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 19 planning docs", planning_combined, ["Release Readiness History Snapshot", "Phase 19"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 19 handoff docs", handoff_combined, ["Phase 19", PHASE19_PLANNING_CHECKPOINT])
    require_tokens("Phase 19 handoff docs", handoff_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 19 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 19 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE19_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_circularity() -> None:
    phase18_text = read_text(PHASE18_VERIFIER)
    forbidden = ["verify:phase19-release-readiness-history-gate", "phase19-release-readiness"]
    hits = [token for token in forbidden if token in phase18_text]
    if hits:
        raise AssertionError(f"Phase 18 verifier must not depend on Phase 19: {', '.join(hits)}")


def verify_phase18_generator_independence() -> None:
    backup = HISTORY.with_suffix(".json.phase19-verifier-backup")
    HISTORY.rename(backup)
    try:
        run(["python3", "scripts/generate_phase18_release_readiness_metadata.py", "--check"])
    finally:
        backup.rename(HISTORY)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_history()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_circularity()
    verify_phase18_generator_independence()
    run(["python3", "scripts/generate_phase18_release_readiness_metadata.py", "--include-history", "--check"])
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase18-release-readiness-sync-gate"])
    run(["git", "diff", "--check"])
    print("Phase 19 release readiness history snapshot verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
