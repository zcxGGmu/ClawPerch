#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"
OUTPUT_DIR = ROOT / "apps" / "desktop" / "e2e" / ".artifacts" / "safety-gates"
GITIGNORE = ROOT / ".gitignore"
ADR = ROOT / "docs" / "architecture" / "adr-0009-safety-gate-evidence-manifest.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-safety-gate-evidence-manifest-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase12-safety-gate-evidence-manifest.md"
)

REQUIRED_DOC_TOKENS = [
    "clawperch.safety-gate-manifest.v1",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "logs ingestion",
    "local-guarded mutations",
    "dangerous command execution",
    "broad scanner access",
    "raw provider payload",
]

EXPECTED_GATE_IDS = [
    "phase13-ci-safety-refresh",
    "phase12-safety-manifest",
    "phase11-age-retention",
    "phase10-ci-gate",
    "phase9-diagnostics",
    "phase8-release",
]

EXPECTED_COMMANDS = [
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
]

EXPECTED_BLOCKED_SCOPES = {
    "logsIngestion",
    "localGuardedMutations",
    "dangerousCommands",
    "broadScannerAccess",
    "newRetentionBehavior",
    "rawProviderPayloadPersistence",
}

EXPECTED_REDACTION_FLAGS = {
    "rawCommandOutputRetained",
    "rawProviderPayloadRetained",
    "localPathsRetained",
    "promptsRetained",
    "logsRetained",
    "adapterStdoutStderrRetained",
    "scannerFileContentsRetained",
}

FORBIDDEN_ARTIFACT_MARKERS = [
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "SECRET_VALUE_SHOULD_NOT_LEAK",
    "API_KEY_SHOULD_NOT_LEAK",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    "RAW_PROVIDER_PAYLOAD",
    "/Users/",
    "/home/",
    "BEGIN PRIVATE KEY",
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 12 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    print(f"$ {' '.join(command)}", flush=True)
    return subprocess.run(
        command,
        cwd=ROOT,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    expected = "python3 scripts/verify_phase12_safety_manifest_gate.py"
    actual = package_json.get("scripts", {}).get("verify:phase12-safety-manifest-gate")
    if actual != expected:
        raise AssertionError("package.json must expose verify:phase12-safety-manifest-gate")


def verify_required_files() -> None:
    for path in [ADR, SPEC, PLAN, GENERATOR]:
        read_text(path)


def verify_docs() -> None:
    combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN])
    missing = [token for token in REQUIRED_DOC_TOKENS if token not in combined]
    if missing:
        raise AssertionError(f"Phase 12 docs are missing required tokens: {', '.join(missing)}")

    blocked_scopes = [
        "logs ingestion",
        "local-guarded mutations",
        "dangerous command execution",
        "broad scanner access",
        "new retention behavior",
        "raw provider payload persistence",
    ]
    missing_scopes = [scope for scope in blocked_scopes if scope not in combined]
    if missing_scopes:
        raise AssertionError(f"Phase 12 docs are missing blocked scopes: {', '.join(missing_scopes)}")


def verify_dry_run_manifest() -> None:
    run(
        [
            "python3",
            "scripts/generate_phase12_safety_gate_manifest.py",
            "--dry-run",
            "--output-dir",
            str(OUTPUT_DIR.relative_to(ROOT)),
        ]
    )

    json_path = OUTPUT_DIR / "safety-gate-manifest.json"
    markdown_path = OUTPUT_DIR / "safety-gate-manifest.md"
    manifest = json.loads(read_text(json_path))
    markdown = read_text(markdown_path)

    if manifest.get("schemaVersion") != "clawperch.safety-gate-manifest.v1":
        raise AssertionError("Phase 12 manifest schemaVersion mismatch")

    gates = manifest.get("gates")
    if not isinstance(gates, list):
        raise AssertionError("Phase 12 manifest gates must be a list")

    actual_gate_ids = [gate.get("id") for gate in gates if isinstance(gate, dict)]
    if actual_gate_ids != EXPECTED_GATE_IDS:
        raise AssertionError(f"Phase 12 manifest gate order mismatch: {actual_gate_ids}")

    actual_commands = [gate.get("command") for gate in gates if isinstance(gate, dict)]
    if actual_commands != EXPECTED_COMMANDS:
        raise AssertionError(f"Phase 12 manifest command labels mismatch: {actual_commands}")

    for gate in gates:
        if not isinstance(gate, dict):
            raise AssertionError("Phase 12 manifest gate entries must be objects")
        if gate.get("status") != "skipped":
            raise AssertionError("Phase 12 dry-run gate status must be skipped")
        duration = gate.get("durationMs")
        if not isinstance(duration, int) or duration < 0:
            raise AssertionError("Phase 12 gate durationMs must be a non-negative integer")

    blocked_scopes = manifest.get("blockedScopes")
    if not isinstance(blocked_scopes, dict):
        raise AssertionError("Phase 12 manifest blockedScopes must be an object")
    if set(blocked_scopes) != EXPECTED_BLOCKED_SCOPES:
        raise AssertionError(f"Phase 12 blocked scope keys mismatch: {sorted(blocked_scopes)}")
    non_blocked = [scope for scope, status in blocked_scopes.items() if status != "blocked"]
    if non_blocked:
        raise AssertionError(f"Phase 12 blocked scopes must all be blocked: {', '.join(non_blocked)}")

    redaction = manifest.get("redaction")
    if not isinstance(redaction, dict):
        raise AssertionError("Phase 12 manifest redaction must be an object")
    missing_flags = sorted(EXPECTED_REDACTION_FLAGS - set(redaction))
    if missing_flags:
        raise AssertionError(f"Phase 12 manifest redaction flags missing: {', '.join(missing_flags)}")
    retained = [flag for flag in EXPECTED_REDACTION_FLAGS if redaction.get(flag) is not False]
    if retained:
        raise AssertionError(f"Phase 12 redaction flags must all be false: {', '.join(retained)}")

    combined = json.dumps(manifest, ensure_ascii=True) + "\n" + markdown
    leaks = [marker for marker in FORBIDDEN_ARTIFACT_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 12 manifest artifacts contain forbidden markers: {', '.join(leaks)}")

    if "Raw command output retained: false" not in markdown:
        raise AssertionError("Phase 12 Markdown report must state raw command output is not retained")


def verify_ignored_artifact_path() -> None:
    gitignore = read_text(GITIGNORE)
    if "apps/*/e2e/.artifacts/" not in gitignore:
        raise AssertionError(".gitignore must ignore apps/*/e2e/.artifacts/")

    run(["git", "check-ignore", str(OUTPUT_DIR.relative_to(ROOT))])
    status = run(["git", "status", "--short", "--", str(OUTPUT_DIR.relative_to(ROOT))], capture=True)
    if status.stdout.strip():
        raise AssertionError("Phase 12 safety-gate artifacts must stay ignored and untracked")


def main() -> int:
    verify_root_script()
    verify_required_files()
    verify_docs()
    verify_dry_run_manifest()
    verify_ignored_artifact_path()
    run(["git", "diff", "--check"])
    print("Phase 12 safety manifest gate passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
