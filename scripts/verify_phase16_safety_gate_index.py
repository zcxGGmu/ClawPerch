#!/usr/bin/env python3
from __future__ import annotations

import json
import subprocess
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]

PACKAGE_JSON = ROOT / "package.json"
README = ROOT / "README.md"
TODO = ROOT / "tasks" / "todo.md"
CHECKLIST = ROOT / "tasks" / "clawperch-v5-development-checklist.md"
NEXT_STARTUP = ROOT / "tasks" / "next-startup-prompt.md"
INDEX = ROOT / "docs" / "release" / "clawperch-v5-safety-gate-index.json"
GENERATOR = ROOT / "scripts" / "generate_phase12_safety_gate_manifest.py"
PHASE15_VERIFIER = ROOT / "scripts" / "verify_phase15_safety_handoff_freshness.py"
ADR = ROOT / "docs" / "architecture" / "adr-0013-safety-gate-index-consistency.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-26-clawperch-v5-safety-gate-index-consistency-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-26-clawperch-v5-phase16-safety-gate-index-consistency.md"
)

EXPECTED_SCRIPT = "python3 scripts/verify_phase16_safety_gate_index.py"
EXPECTED_GATE_IDS = [
    "phase16-safety-index",
    "phase15-safety-handoff",
    "phase14-safety-chain",
    "phase13-ci-safety-refresh",
    "phase12-safety-manifest",
    "phase11-age-retention",
    "phase10-ci-gate",
    "phase9-diagnostics",
    "phase8-release",
]
EXPECTED_COMMANDS = [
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
EXPECTED_SCRIPT_NAMES = [command.removeprefix("pnpm ") for command in EXPECTED_COMMANDS]
EXPECTED_SCRIPT_PATHS = [
    "scripts/verify_phase16_safety_gate_index.py",
    "scripts/verify_phase15_safety_handoff_freshness.py",
    "scripts/verify_phase14_safety_gate_chain.py",
    "scripts/verify_phase13_ci_safety_gate_refresh.py",
    "scripts/verify_phase12_safety_manifest_gate.py",
    "scripts/verify_phase11_age_retention_gate.py",
    "scripts/verify_phase10_ci_release_gate.py",
    "scripts/verify_phase9_diagnostic_retention_gate.py",
    "scripts/verify_phase8_real_source_release_gate.py",
]
EXPECTED_PHASES = list(range(16, 7, -1))
EXPECTED_BLOCKED_SCOPES = {
    "logsIngestion",
    "localGuardedMutations",
    "dangerousCommands",
    "broadScannerAccess",
    "newRetentionBehavior",
    "rawProviderPayloadPersistence",
    "rawCommandOutputRetention",
    "ciArtifactUpload",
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
PHASE16_PLANNING_CHECKPOINT = "4b35e1f docs: 规划 Phase 16 安全门禁索引一致性"
PHASE15_CHECKPOINTS = [
    "de77e00 docs: 规划 Phase 15 安全交接新鲜度门禁",
    "e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁",
    "bb5191c docs: 记录 Phase 15 安全交接新鲜度状态",
]
FORBIDDEN_INDEX_MARKERS = [
    "actions/upload-artifact",
    "execute_shell_command",
    "RAW_PROMPT_SHOULD_NOT_LEAK",
    "RAW_PROVIDER_PAYLOAD",
    "FULL_COMMAND_SHOULD_NOT_LEAK",
    "FULL_LOG_BODY_SHOULD_NOT_LEAK",
    "UNAUTHORIZED_FILE_CONTENT_SHOULD_NOT_LEAK",
    "/Users/",
    "/home/",
    "adapter stdout",
    "adapter stderr",
    "BEGIN PRIVATE KEY",
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
]
HANDOFF_DOCS = [TODO, CHECKLIST, NEXT_STARTUP]
PLANNING_DOCS = [ADR, SPEC, PLAN]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 16 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def load_package_scripts() -> dict[str, str]:
    package_json = json.loads(read_text(PACKAGE_JSON))
    scripts = package_json.get("scripts")
    if not isinstance(scripts, dict):
        raise AssertionError("package.json scripts must be an object")
    return {str(key): str(value) for key, value in scripts.items()}


def verify_root_script() -> None:
    scripts = load_package_scripts()
    actual = scripts.get("verify:phase16-safety-index-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase16-safety-index-gate")


def verify_required_files() -> None:
    for path in [PACKAGE_JSON, README, INDEX, GENERATOR, PHASE15_VERIFIER, *PLANNING_DOCS, *HANDOFF_DOCS]:
        read_text(path)


def load_index() -> dict[str, Any]:
    index = json.loads(read_text(INDEX))
    if not isinstance(index, dict):
        raise AssertionError("Phase 16 safety gate index must be a JSON object")
    return index


def verify_index() -> None:
    index = load_index()
    if index.get("schemaVersion") != "clawperch.safety-gate-index.v1":
        raise AssertionError("Phase 16 safety gate index schemaVersion mismatch")

    gates = index.get("gates")
    if not isinstance(gates, list):
        raise AssertionError("Phase 16 safety gate index gates must be a list")

    actual_gate_ids = [gate.get("id") for gate in gates if isinstance(gate, dict)]
    actual_phases = [gate.get("phase") for gate in gates if isinstance(gate, dict)]
    actual_commands = [gate.get("command") for gate in gates if isinstance(gate, dict)]
    actual_script_names = [gate.get("scriptName") for gate in gates if isinstance(gate, dict)]
    actual_script_paths = [gate.get("scriptPath") for gate in gates if isinstance(gate, dict)]

    if actual_gate_ids != EXPECTED_GATE_IDS:
        raise AssertionError(f"Phase 16 gate index order mismatch: {actual_gate_ids}")
    if actual_phases != EXPECTED_PHASES:
        raise AssertionError(f"Phase 16 gate phase order mismatch: {actual_phases}")
    if actual_commands != EXPECTED_COMMANDS:
        raise AssertionError(f"Phase 16 gate command labels mismatch: {actual_commands}")
    if actual_script_names != EXPECTED_SCRIPT_NAMES:
        raise AssertionError(f"Phase 16 script names mismatch: {actual_script_names}")
    if actual_script_paths != EXPECTED_SCRIPT_PATHS:
        raise AssertionError(f"Phase 16 script paths mismatch: {actual_script_paths}")

    scripts = load_package_scripts()
    missing_scripts = [name for name in EXPECTED_SCRIPT_NAMES if name not in scripts]
    if missing_scripts:
        raise AssertionError(f"package.json is missing safety gate script(s): {', '.join(missing_scripts)}")

    for script_name, script_path in zip(EXPECTED_SCRIPT_NAMES, EXPECTED_SCRIPT_PATHS):
        expected_value = f"python3 {script_path}"
        actual_value = scripts.get(script_name)
        if actual_value != expected_value:
            raise AssertionError(f"package.json script {script_name} must be `{expected_value}`")

    blocked_scopes = index.get("blockedScopes")
    if not isinstance(blocked_scopes, dict):
        raise AssertionError("Phase 16 blockedScopes must be an object")
    if set(blocked_scopes) != EXPECTED_BLOCKED_SCOPES:
        raise AssertionError(f"Phase 16 blocked scope keys mismatch: {sorted(blocked_scopes)}")
    non_blocked = [scope for scope, status in blocked_scopes.items() if status != "blocked"]
    if non_blocked:
        raise AssertionError(f"Phase 16 blocked scopes must all be blocked: {', '.join(non_blocked)}")

    redaction = index.get("redaction")
    if not isinstance(redaction, dict):
        raise AssertionError("Phase 16 redaction must be an object")
    missing_flags = sorted(EXPECTED_REDACTION_FLAGS - set(redaction))
    if missing_flags:
        raise AssertionError(f"Phase 16 redaction flags missing: {', '.join(missing_flags)}")
    retained = [flag for flag in EXPECTED_REDACTION_FLAGS if redaction.get(flag) is not False]
    if retained:
        raise AssertionError(f"Phase 16 redaction flags must all be false: {', '.join(retained)}")

    combined = json.dumps(index, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_INDEX_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 16 safety gate index contains forbidden marker(s): {', '.join(leaks)}")


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 16 section",
        readme,
        [
            "### Phase 16 Safety Gate Index Consistency",
            "pnpm verify:phase16-safety-index-gate",
            "docs/release/clawperch-v5-safety-gate-index.json",
            "does not enable logs ingestion",
        ],
    )
    require_tokens("README safety chain", readme, EXPECTED_COMMANDS[1:])

    planning_combined = "\n".join(read_text(path) for path in [*PLANNING_DOCS, README])
    require_tokens("Phase 16 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 16 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 16 planning docs", planning_combined, ["Safety Gate Index Consistency", "Phase 16"])

    handoff_combined = "\n".join(read_text(path) for path in HANDOFF_DOCS)
    require_tokens("Phase 16 handoff docs", handoff_combined, ["Phase 16", PHASE16_PLANNING_CHECKPOINT])
    require_tokens("Phase 16 handoff docs", handoff_combined, PHASE15_CHECKPOINTS)
    require_tokens("Phase 16 handoff docs", handoff_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 16 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 16 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in HANDOFF_DOCS:
        text = read_text(path)
        require_tokens(str(path.relative_to(ROOT)), text, ["Phase 16", "pnpm verify:phase16-safety-index-gate"])


def verify_phase12_generator_not_circular() -> None:
    with tempfile.TemporaryDirectory(prefix="clawperch-phase16-") as temp_dir:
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

    gates = manifest.get("gates")
    if not isinstance(gates, list):
        raise AssertionError("Phase 12 dry-run manifest gates must be a list")
    gate_ids = [gate.get("id") for gate in gates if isinstance(gate, dict)]
    expected_phase12_ids = EXPECTED_GATE_IDS[3:]
    if gate_ids != expected_phase12_ids:
        raise AssertionError(f"Phase 12 manifest defaults must stay Phase 13 through Phase 8: {gate_ids}")
    forbidden = {"phase16-safety-index", "phase15-safety-handoff"}
    if forbidden.intersection(gate_ids):
        raise AssertionError("Phase 12 manifest defaults must not call Phase 16 or Phase 15")


def verify_phase15_not_circular() -> None:
    text = read_text(PHASE15_VERIFIER)
    forbidden = ["verify:phase16-safety-index-gate", "phase16-safety-index"]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"Phase 15 verifier must not depend on Phase 16: {', '.join(hits)}")
    require_tokens("Phase 15 verifier", text, EXPECTED_COMMANDS[1:])


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_index()
    verify_docs()
    verify_phase12_generator_not_circular()
    verify_phase15_not_circular()
    run(["pnpm", "verify:phase15-safety-handoff-gate"])
    run(["git", "diff", "--check"])
    print("Phase 16 safety gate index verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
