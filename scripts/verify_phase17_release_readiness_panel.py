#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
README = ROOT / "README.md"
TODO = ROOT / "tasks" / "todo.md"
CHECKLIST = ROOT / "tasks" / "clawperch-v5-development-checklist.md"
NEXT_STARTUP = ROOT / "tasks" / "next-startup-prompt.md"
ADR = ROOT / "docs" / "architecture" / "adr-0014-settings-release-readiness-panel.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-settings-release-readiness-panel-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase17-settings-release-readiness-panel.md"
)
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PYTEST_FILE = ROOT / "scripts" / "tests" / "test_phase17_release_readiness_panel.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase17_release_readiness_panel.py"
EXPECTED_COMMANDS = [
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
EXPECTED_METADATA_TOKENS = [
    "发布就绪",
    "安全门禁 9 项",
    "最新门禁 Phase 16",
    "Phase 8 / Read-only real-source",
    *EXPECTED_COMMANDS[1:],
    "logs ingestion 阻止",
    "local-guarded mutations 阻止",
    "dangerous commands 阻止",
    "broad scanner access 阻止",
    "new retention behavior 阻止",
    "raw provider payload persistence 阻止",
    "raw command output retention 阻止",
    "CI artifact upload 阻止",
    "raw command output 未保留",
    "raw provider payload 未保留",
    "local paths 未保留",
    "prompts 未保留",
    "logs 未保留",
    "adapter stdout/stderr 未保留",
    "scanner file contents 未保留",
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
PHASE17_PLANNING_CHECKPOINT = "f214391 docs: 规划 Phase 17 发布就绪面板"
FORBIDDEN_MARKERS = [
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


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 17 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def verify_required_files() -> None:
    for path in [
        PACKAGE_JSON,
        README,
        TODO,
        CHECKLIST,
        NEXT_STARTUP,
        ADR,
        SPEC,
        PLAN,
        METADATA,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PYTEST_FILE,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase17-release-readiness-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase17-release-readiness-gate")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens("Phase 17 release readiness metadata", text, EXPECTED_METADATA_TOKENS)
    require_tokens("Phase 17 release readiness metadata", text, ["releaseReadiness", "gates", "blockedScopes", "redactionFlags"])

    forbidden_imports = ["@tauri-apps/api", "node:fs", "fs/promises", "child_process", "subprocess"]
    hits = [token for token in forbidden_imports if token in text]
    if hits:
        raise AssertionError(f"Phase 17 metadata must stay static and local: {', '.join(hits)}")

    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 17 metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 17 rendering",
        text,
        [
            'from "./releaseReadiness"',
            'aria-label="发布就绪"',
            "releaseReadiness.gates",
            "releaseReadiness.blockedScopes",
            "releaseReadiness.redactionFlags",
        ],
    )
    forbidden = ["运行安全门禁", "invoke(", "exec(", "readFile", "upload-artifact"]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel release readiness must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens("SettingsPanel Phase 17 test", test_text, EXPECTED_METADATA_TOKENS[:5])
    require_tokens("SettingsPanel Phase 17 test", test_text, ["运行安全门禁"])


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 17 section",
        readme,
        [
            "### Phase 17 Settings Release Readiness Panel",
            "pnpm verify:phase17-release-readiness-gate",
            "static checked-in metadata",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 17 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 17 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 17 planning docs", planning_combined, ["Settings Release Readiness", "Phase 17"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 17 handoff docs", handoff_combined, ["Phase 17", PHASE17_PLANNING_CHECKPOINT])
    require_tokens("Phase 17 handoff docs", handoff_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 17 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 17 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "SettingsPanel"])
    run(["pnpm", "verify:phase16-safety-index-gate"])
    run(["git", "diff", "--check"])
    print("Phase 17 release readiness panel verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
