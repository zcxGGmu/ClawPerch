#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
WORKFLOW = ROOT / ".github" / "workflows" / "release-gates.yml"
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"
ADR = ROOT / "docs" / "architecture" / "adr-0011-safety-gate-chain-evidence-alignment.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-safety-gate-chain-evidence-alignment-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase14-safety-gate-chain-evidence-alignment.md"
)
README = ROOT / "README.md"

EXPECTED_SCRIPT = "python3 scripts/verify_phase14_safety_gate_chain.py"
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
FORBIDDEN_MARKERS = [
    "actions/upload-artifact",
    "pnpm verify:v5-release",
    "execute_shell_command",
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "RAW_PROVIDER_PAYLOAD",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "/Users/",
    "/home/",
    "adapter stdout",
    "adapter stderr",
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 14 file: {path.relative_to(ROOT)}")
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
    actual = package_json.get("scripts", {}).get("verify:phase14-safety-chain-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase14-safety-chain-gate")


def verify_docs() -> None:
    for path in [ADR, SPEC, PLAN, README]:
        text = read_text(path)
        missing = [command for command in EXPECTED_COMMANDS if command not in text]
        if missing:
            raise AssertionError(f"{path.relative_to(ROOT)} is missing gate labels: {', '.join(missing)}")

    combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    blocked_scope_tokens = [
        "logs ingestion",
        "local-guarded",
        "dangerous command",
        "broad scanner access",
        "new retention behavior",
        "raw provider payload",
    ]
    missing_scopes = [token for token in blocked_scope_tokens if token not in combined]
    if missing_scopes:
        raise AssertionError(f"Phase 14 docs are missing blocked-scope language: {', '.join(missing_scopes)}")


def verify_manifest() -> None:
    with tempfile.TemporaryDirectory(prefix="clawperch-phase14-") as temp_dir:
        output_dir = Path(temp_dir) / "safety-gates"
        run(
            [
                "python3",
                str(GENERATOR.relative_to(ROOT)),
                "--dry-run",
                "--output-dir",
                str(output_dir),
            ]
        )
        manifest = json.loads(read_text(output_dir / "safety-gate-manifest.json"))
        markdown = read_text(output_dir / "safety-gate-manifest.md")

    gates = manifest.get("gates")
    if not isinstance(gates, list):
        raise AssertionError("Phase 14 manifest gates must be a list")

    actual_gate_ids = [gate.get("id") for gate in gates if isinstance(gate, dict)]
    if actual_gate_ids != EXPECTED_GATE_IDS:
        raise AssertionError(f"Phase 14 manifest gate order mismatch: {actual_gate_ids}")

    actual_commands = [gate.get("command") for gate in gates if isinstance(gate, dict)]
    if actual_commands != EXPECTED_COMMANDS:
        raise AssertionError(f"Phase 14 manifest command labels mismatch: {actual_commands}")

    blocked_scopes = manifest.get("blockedScopes")
    if not isinstance(blocked_scopes, dict):
        raise AssertionError("Phase 14 manifest blockedScopes must be an object")
    if set(blocked_scopes) != EXPECTED_BLOCKED_SCOPES:
        raise AssertionError(f"Phase 14 blocked scope keys mismatch: {sorted(blocked_scopes)}")
    non_blocked = [scope for scope, status in blocked_scopes.items() if status != "blocked"]
    if non_blocked:
        raise AssertionError(f"Phase 14 blocked scopes must all be blocked: {', '.join(non_blocked)}")

    redaction = manifest.get("redaction")
    if not isinstance(redaction, dict):
        raise AssertionError("Phase 14 manifest redaction must be an object")
    missing_flags = sorted(EXPECTED_REDACTION_FLAGS - set(redaction))
    if missing_flags:
        raise AssertionError(f"Phase 14 redaction flags missing: {', '.join(missing_flags)}")
    retained = [flag for flag in EXPECTED_REDACTION_FLAGS if redaction.get(flag) is not False]
    if retained:
        raise AssertionError(f"Phase 14 redaction flags must all be false: {', '.join(retained)}")

    combined = json.dumps(manifest, ensure_ascii=True) + "\n" + markdown
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 14 manifest artifacts contain forbidden markers: {', '.join(leaks)}")


def verify_workflow() -> None:
    workflow = read_text(WORKFLOW)
    phase9_index = workflow.index("pnpm verify:phase9-diagnostics-gate")
    phase11_index = workflow.index("pnpm verify:phase11-age-retention-gate")
    phase12_index = workflow.index("pnpm verify:phase12-safety-manifest-gate")
    if not phase9_index < phase11_index < phase12_index:
        raise AssertionError("Fast CI gate must run Phase 9 before Phase 11 before Phase 12")

    phase8_index = workflow.index("pnpm verify:phase8-release-gate")
    condition_index = workflow.index("github.event_name == 'workflow_dispatch' || github.ref == 'refs/heads/main'")
    if condition_index > phase8_index:
        raise AssertionError("Phase 8 CI gate must remain limited to main/manual workflow runs")

    forbidden = [marker for marker in FORBIDDEN_MARKERS[:3] if marker in workflow]
    if forbidden:
        raise AssertionError(f"release-gates workflow contains forbidden tokens: {', '.join(forbidden)}")


def main() -> int:
    verify_root_script()
    verify_docs()
    verify_manifest()
    verify_workflow()
    run(["git", "diff", "--check"])
    print("Phase 14 safety gate chain verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
