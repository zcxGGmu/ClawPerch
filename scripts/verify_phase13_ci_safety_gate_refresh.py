#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
WORKFLOW = ROOT / ".github" / "workflows" / "release-gates.yml"
ADR = ROOT / "docs" / "architecture" / "adr-0010-ci-safety-gate-refresh.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-ci-safety-gate-refresh-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase13-ci-safety-gate-refresh.md"
)

REQUIRED_DOC_TOKENS = [
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase8-release-gate",
    "logs ingestion",
    "local-guarded",
    "dangerous command execution",
    "broad scanner access",
    "new retention behavior",
    "raw provider payload persistence",
    "CI artifact upload",
]

REQUIRED_WORKFLOW_TOKENS = [
    "pull_request:",
    "push:",
    "workflow_dispatch:",
    "pnpm install --frozen-lockfile",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase8-release-gate",
    "playwright install --with-deps chromium",
    "contents: read",
]

FORBIDDEN_WORKFLOW_TOKENS = [
    "pnpm verify:v5-release",
    "actions/upload-artifact",
    "execute_shell_command",
]


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 13 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    expected = "python3 scripts/verify_phase13_ci_safety_gate_refresh.py"
    actual = package_json.get("scripts", {}).get("verify:phase13-ci-safety-refresh-gate")
    if actual != expected:
        raise AssertionError("package.json must expose verify:phase13-ci-safety-refresh-gate")


def verify_docs() -> None:
    combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN])
    missing = [token for token in REQUIRED_DOC_TOKENS if token not in combined]
    if missing:
        raise AssertionError(f"Phase 13 docs are missing required tokens: {', '.join(missing)}")

    if "GitHub Actions" not in combined:
        raise AssertionError("Phase 13 docs must name the GitHub Actions CI boundary")


def verify_workflow() -> None:
    workflow = read_text(WORKFLOW)
    missing = [token for token in REQUIRED_WORKFLOW_TOKENS if token not in workflow]
    if missing:
        raise AssertionError(f"release-gates workflow is missing required tokens: {', '.join(missing)}")

    forbidden = [token for token in FORBIDDEN_WORKFLOW_TOKENS if token in workflow]
    if forbidden:
        raise AssertionError(f"release-gates workflow contains forbidden tokens: {', '.join(forbidden)}")

    phase9_index = workflow.index("pnpm verify:phase9-diagnostics-gate")
    phase11_index = workflow.index("pnpm verify:phase11-age-retention-gate")
    phase12_index = workflow.index("pnpm verify:phase12-safety-manifest-gate")
    if not phase9_index < phase11_index < phase12_index:
        raise AssertionError("Fast CI gate must run Phase 9 before Phase 11 before Phase 12")

    phase8_index = workflow.index("pnpm verify:phase8-release-gate")
    playwright_index = workflow.index("playwright install --with-deps chromium")
    if playwright_index > phase8_index:
        raise AssertionError("Phase 8 CI gate must install Playwright Chromium before running the gate")


def main() -> int:
    verify_root_script()
    verify_docs()
    verify_workflow()
    run(["git", "diff", "--check"])
    print("Phase 13 CI safety gate refresh verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
