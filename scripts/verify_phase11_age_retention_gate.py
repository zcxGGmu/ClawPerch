#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
ADR = ROOT / "docs" / "architecture" / "adr-0008-age-based-diagnostic-retention.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-age-based-diagnostic-retention-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase11-age-based-diagnostic-retention.md"
)

REQUIRED_DOC_TOKENS = [
    "count-and-age",
    "diagnosticRetentionMaxAgeDays",
    "oldestRetainedSnapshotAt",
    "oldestRetainedAdapterRunAt",
    "rawPayloadRetention",
    "blocked",
    "logs ingestion",
    "local-guarded mutations",
    "dangerous command execution",
    "broad scanner access",
    "raw provider payload",
]

COMMANDS = [
    (
        "Phase 11 Rust age-retention tests",
        [
            "cargo",
            "test",
            "--manifest-path",
            "apps/desktop/src-tauri/Cargo.toml",
            "--test",
            "diagnostic_retention",
        ],
    ),
    (
        "Phase 11 frontend diagnostics/settings tests",
        [
            "pnpm",
            "--filter",
            "@clawperch/desktop",
            "test",
            "--",
            "--run",
            "diagnosticsService",
            "SettingsPanel",
            "settingsService",
        ],
    ),
    ("Phase 9 upstream diagnostic safety gate", ["pnpm", "verify:phase9-diagnostics-gate"]),
    ("sensitive marker scan", ["python3", "scripts/verify_sensitive_markers.py"]),
    ("whitespace check", ["git", "diff", "--check"]),
]


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 11 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    expected = "python3 scripts/verify_phase11_age_retention_gate.py"
    actual = package_json.get("scripts", {}).get("verify:phase11-age-retention-gate")
    if actual != expected:
        raise AssertionError("package.json must expose verify:phase11-age-retention-gate")


def verify_docs() -> None:
    combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN])
    missing = [token for token in REQUIRED_DOC_TOKENS if token not in combined]
    if missing:
        raise AssertionError(f"Phase 11 docs are missing required tokens: {', '.join(missing)}")

    if "get_diagnostic_retention_status" not in combined:
        raise AssertionError("Phase 11 docs must keep the diagnostic retention status boundary visible")

    if "pnpm verify:phase9-diagnostics-gate" not in combined:
        raise AssertionError("Phase 11 docs must keep the Phase 9 upstream gate visible")


def main() -> int:
    verify_root_script()
    verify_docs()

    for _label, command in COMMANDS:
        run(command)

    print("Phase 11 age-based diagnostic retention gate passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
