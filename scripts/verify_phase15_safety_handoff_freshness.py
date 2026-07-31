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
ADR = ROOT / "docs" / "architecture" / "adr-0012-safety-handoff-freshness-gate.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-safety-handoff-freshness-gate-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase15-safety-handoff-freshness-gate.md"
)

EXPECTED_SCRIPT = "python3 scripts/verify_phase15_safety_handoff_freshness.py"
EXPECTED_GATES = [
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase14-safety-chain-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
]
STARTUP_COMMANDS = [
    "git status --short --branch",
    "git branch --show-current",
    "git log -1 --oneline",
]
PHASE14_CHECKPOINTS = [
    "a55581c test: 对齐 Phase 14 安全门禁证据链",
    "b9a76fb docs: 记录 Phase 14 安全门禁证据链状态",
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
HANDOFF_DOCS = [TODO, CHECKLIST, NEXT_STARTUP]
PLANNING_DOCS = [ADR, SPEC, PLAN]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 15 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase15-safety-handoff-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase15-safety-handoff-gate")


def verify_required_files() -> None:
    for path in [README, TODO, CHECKLIST, NEXT_STARTUP, *PLANNING_DOCS]:
        read_text(path)


def verify_planning_docs() -> None:
    combined = "\n".join(read_text(path) for path in [*PLANNING_DOCS, README])
    require_tokens("Phase 15 planning docs", combined, [*EXPECTED_GATES[:2], *BLOCKED_SCOPE_TOKENS])
    require_tokens("Phase 15 planning docs", combined, ["Safety Handoff Freshness", "Phase 15"])


def verify_handoff_docs() -> None:
    combined = "\n".join(read_text(path) for path in HANDOFF_DOCS)
    require_tokens("Phase 15 handoff docs", combined, ["Phase 15", *STARTUP_COMMANDS])
    require_tokens("Phase 15 handoff docs", combined, PHASE14_CHECKPOINTS)
    require_tokens("Phase 15 handoff docs", combined, EXPECTED_GATES)
    require_tokens("Phase 15 handoff docs", combined, BLOCKED_SCOPE_TOKENS)

    for path in HANDOFF_DOCS:
        text = read_text(path)
        require_tokens(str(path.relative_to(ROOT)), text, ["Phase 15"])


def verify_readme() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 15 section",
        readme,
        [
            "### Phase 15 Safety Handoff Freshness Gate",
            "pnpm verify:phase15-safety-handoff-gate",
            "Phase 14/13/12/11/10/9/8 safety chain",
            "does not enable logs ingestion",
        ],
    )


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_planning_docs()
    verify_handoff_docs()
    verify_readme()
    run(["pnpm", "verify:phase14-safety-chain-gate"])
    run(["git", "diff", "--check"])
    print("Phase 15 safety handoff freshness verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
