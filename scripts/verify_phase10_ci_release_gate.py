#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
WORKFLOW = ROOT / ".github" / "workflows" / "release-gates.yml"
ADR = ROOT / "docs" / "architecture" / "adr-0007-ci-release-gate-hardening.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-26-clawperch-v5-ci-release-gate-hardening-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-26-clawperch-v5-phase10-ci-release-gate-hardening.md"

REQUIRED_DOC_TOKENS = [
    "CI",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "logs ingestion",
    "local-guarded mutations",
    "dangerous command execution",
    "broad scanner access",
    "age-based retention",
    "raw provider payload persistence",
]

REQUIRED_WORKFLOW_TOKENS = [
    "pull_request:",
    "push:",
    "workflow_dispatch:",
    "pnpm install --frozen-lockfile",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "playwright install --with-deps chromium",
    "contents: read",
]


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 10 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    expected = "python3 scripts/verify_phase10_ci_release_gate.py"
    actual = package_json.get("scripts", {}).get("verify:phase10-ci-gate")
    if actual != expected:
        raise AssertionError("package.json must expose verify:phase10-ci-gate")


def verify_docs() -> None:
    combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN])
    missing = [token for token in REQUIRED_DOC_TOKENS if token not in combined]
    if missing:
        raise AssertionError(f"Phase 10 docs are missing required tokens: {', '.join(missing)}")

    if "GitHub Actions" not in combined:
        raise AssertionError("Phase 10 docs must name the GitHub Actions CI boundary")


def verify_workflow() -> None:
    workflow = read_text(WORKFLOW)
    missing = [token for token in REQUIRED_WORKFLOW_TOKENS if token not in workflow]
    if missing:
        raise AssertionError(f"release-gates workflow is missing required tokens: {', '.join(missing)}")

    phase8_index = workflow.index("pnpm verify:phase8-release-gate")
    playwright_index = workflow.index("playwright install --with-deps chromium")
    if playwright_index > phase8_index:
        raise AssertionError("Phase 8 CI gate must install Playwright Chromium before running the gate")

    if "pnpm verify:v5-release" in workflow:
        raise AssertionError("Phase 10 CI must not run packaged release smoke on every release-gates workflow")

    if "execute_shell_command" in workflow:
        raise AssertionError("CI workflow must not introduce dangerous command execution markers")


def main() -> int:
    verify_root_script()
    verify_docs()
    verify_workflow()
    run(["git", "diff", "--check"])
    print("Phase 10 CI release gate verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
