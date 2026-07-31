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
DRILL_SCRIPT = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-drill-script.json"
DEPENDENCY_MAP = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-dependency-map.json"
ADR = ROOT / "docs" / "architecture" / "adr-0031-release-evidence-gate-dependency-map.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-30-clawperch-v5-release-evidence-gate-dependency-map-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-30-clawperch-v5-phase34-release-evidence-gate-dependency-map.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase34_release_evidence_gate_dependency_map.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE33_VERIFIER = ROOT / "scripts" / "verify_phase33_release_evidence_drill_script.py"
PHASE32_VERIFIER = ROOT / "scripts" / "verify_phase32_release_evidence_escalation_matrix.py"
PHASE18_TO_PHASE33_VERIFIERS = [
    ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py",
    ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py",
    ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py",
    ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py",
    ROOT / "scripts" / "verify_phase22_release_handoff_packet.py",
    ROOT / "scripts" / "verify_phase23_release_risk_register.py",
    ROOT / "scripts" / "verify_phase24_release_decision_summary.py",
    ROOT / "scripts" / "verify_phase25_release_operator_runbook.py",
    ROOT / "scripts" / "verify_phase26_release_troubleshooting_index.py",
    ROOT / "scripts" / "verify_phase27_release_readiness_glossary.py",
    ROOT / "scripts" / "verify_phase28_release_evidence_catalog.py",
    ROOT / "scripts" / "verify_phase29_release_evidence_coverage_matrix.py",
    ROOT / "scripts" / "verify_phase30_release_evidence_acceptance_checklist.py",
    ROOT / "scripts" / "verify_phase31_release_evidence_review_sequence.py",
    PHASE32_VERIFIER,
    PHASE33_VERIFIER,
]

EXPECTED_SCRIPT = "python3 scripts/verify_phase34_release_evidence_gate_dependency_map.py"
EXPECTED_ITEMS = [
    {
        "id": "runtime-gate-dependency",
        "label": "Runtime gate dependency",
        "drillScriptItemId": "runtime-evidence-drill",
        "gateOrder": 1,
        "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "upstreamGateCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
            "pnpm verify:phase8-release-gate",
        ],
        "dependencyCheck": (
            "Confirm runtime drill evidence is protected by static drill, escalation, "
            "and read-only real-source gates."
        ),
        "isolationBoundary": "Settings shows command labels only and does not run gates or store output.",
    },
    {
        "id": "scanner-gate-dependency",
        "label": "Scanner gate dependency",
        "drillScriptItemId": "scanner-evidence-drill",
        "gateOrder": 2,
        "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "upstreamGateCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
        "dependencyCheck": "Confirm scanner drill evidence is protected by allowlist and sensitive-marker gates.",
        "isolationBoundary": "Settings shows metadata-only scanner evidence and never opens local roots.",
    },
    {
        "id": "command-gate-dependency",
        "label": "Command gate dependency",
        "drillScriptItemId": "command-evidence-drill",
        "gateOrder": 3,
        "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "upstreamGateCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
        "dependencyCheck": "Confirm command drill evidence is protected by the dangerous-command block gate.",
        "isolationBoundary": "Settings shows command labels only and never builds shell strings.",
    },
    {
        "id": "privacy-gate-dependency",
        "label": "Privacy gate dependency",
        "drillScriptItemId": "privacy-evidence-drill",
        "gateOrder": 4,
        "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "upstreamGateCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:sensitive",
            "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        ],
        "dependencyCheck": "Confirm privacy drill evidence is protected by sensitive-marker and escalation gates.",
        "isolationBoundary": (
            "Settings shows redaction labels only and never retains raw payloads, "
            "paths, prompts, logs, or output."
        ),
    },
    {
        "id": "artifact-gate-dependency",
        "label": "Artifact gate dependency",
        "drillScriptItemId": "artifact-evidence-drill",
        "gateOrder": 5,
        "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "upstreamGateCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
        "dependencyCheck": "Confirm artifact drill evidence is protected by static handoff artifact gates.",
        "isolationBoundary": (
            "Settings does not export files, create archives, upload artifacts, "
            "open links, or open local files."
        ),
    },
    {
        "id": "handoff-gate-dependency",
        "label": "Handoff gate dependency",
        "drillScriptItemId": "handoff-evidence-drill",
        "gateOrder": 6,
        "primaryGateCommand": "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "upstreamGateCommands": [
            "pnpm verify:phase33-release-evidence-drill-script-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
        "dependencyCheck": "Confirm handoff drill evidence is protected by startup and freshness gates.",
        "isolationBoundary": (
            "Settings shows restart guidance labels only and does not store dependency state, "
            "review state, or drill progress."
        ),
    },
]
EXPECTED_COMMANDS = [
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
    "pnpm verify:phase33-release-evidence-drill-script-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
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
FORBIDDEN_MARKERS = [
    "@tauri-apps/api",
    "node:fs",
    "fs/promises",
    "child_process",
    "subprocess.Popen",
    "actions/upload-artifact",
    "zipfile",
    "tarfile",
    "shutil.make_archive",
    "createObjectURL",
    "download=",
    "href=",
    "target=",
    "openPath",
    "openExternal",
    "execute_shell_command",
    "localStorage.setItem",
    "sessionStorage.setItem",
    "reviewState",
    "reviewProgress",
    "escalationState",
    "escalationProgress",
    "drillState",
    "drillProgress",
    "dependencyState",
    "dependencyProgress",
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
PHASE34_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    DEPENDENCY_MAP,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 34 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def scan_text(path: Path) -> str:
    text = read_text(path)
    if path == TODO:
        start = text.index("## Phase 34 Release Evidence Gate Dependency Map Checkpoint")
        end = text.index("\n## Phase 33", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 34: Release Evidence Gate Dependency Map")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    if path == README:
        start = text.index("### Phase 34 Release Evidence Gate Dependency Map")
        end = text.index("\n### Frontend Fixture Verification", start)
        return text[start:end]
    return text


def verify_no_forbidden_markers(path: Path) -> None:
    text = scan_text(path)
    hits = [marker for marker in FORBIDDEN_MARKERS if marker in text]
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
        DRILL_SCRIPT,
        DEPENDENCY_MAP,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE33_VERIFIER,
        PHASE32_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase34-release-evidence-gate-dependency-map-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase34-release-evidence-gate-dependency-map-gate")


def verify_dependency_map() -> None:
    index = load_json(INDEX)
    drill_script = load_json(DRILL_SCRIPT)
    dependency_map = load_json(DEPENDENCY_MAP)

    if dependency_map.get("schemaVersion") != "clawperch.release-evidence-gate-dependency-map.v1":
        raise AssertionError("Phase 34 dependency map schemaVersion mismatch")
    if dependency_map.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-drill-script.json",
    ]:
        raise AssertionError("Phase 34 dependency map generatedFrom mismatch")
    for source in [index, drill_script]:
        if dependency_map.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 34 dependency map blockedScopes must match upstream metadata")
        if dependency_map.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 34 dependency map redaction flags must match upstream metadata")
    if dependency_map.get("items") != EXPECTED_ITEMS:
        raise AssertionError("Phase 34 dependency map items drifted from the expected map")

    drill_ids = {
        item.get("id")
        for item in drill_script.get("items", [])
        if isinstance(item, dict)
    }
    for expected_order, item in enumerate(dependency_map["items"], start=1):
        if item["drillScriptItemId"] not in drill_ids:
            raise AssertionError(
                "Phase 34 dependency map references unknown drill script id: "
                f"{item['drillScriptItemId']}"
            )
        if item["gateOrder"] != expected_order:
            raise AssertionError("Phase 34 dependency map gateOrder must be contiguous and ordered")
        if not item["primaryGateCommand"].startswith("pnpm verify:"):
            raise AssertionError("Phase 34 dependency map primary command must be a pnpm verify label")
        for command in item["upstreamGateCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 34 dependency map upstream commands must be pnpm verify labels")

    combined = json.dumps(dependency_map, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 34 dependency map contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 34 generated metadata",
        text,
        [
            "ReleaseReadinessGateDependencyMapItem",
            "gateDependencyMapSchemaVersion",
            "gateDependencyMapUpdatedAt",
            "gateDependencyMapCountLabel",
            "gateDependencyMapItems",
            "clawperch.release-evidence-gate-dependency-map.v1",
            "门禁依赖 6 项",
            "Runtime gate dependency",
            "Privacy gate dependency",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 34 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 34 rendering",
        text,
        [
            'aria-label="发布就绪证据门禁依赖图"',
            "发布证据门禁依赖图",
            "releaseReadiness.gateDependencyMapCountLabel",
            "releaseReadiness.gateDependencyMapItems",
        ],
    )
    forbidden = [
        "导出依赖图",
        "运行依赖门禁",
        "记录依赖状态",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
        "href=",
        "target=",
        "openPath",
        "openExternal",
        "dependencyState",
        "dependencyProgress",
        "drillState",
        "drillProgress",
        "reviewState",
        "reviewProgress",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel dependency map must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 34 test",
        test_text,
        [
            "发布证据门禁依赖图",
            "门禁依赖 6 项",
            "Runtime gate dependency",
            "Privacy gate dependency",
            "导出依赖图",
            "运行依赖门禁",
            "记录依赖状态",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 34 section",
        readme,
        [
            "### Phase 34 Release Evidence Gate Dependency Map",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "static release evidence gate dependency map",
            "does not enable logs ingestion",
            "dependency-state persistence",
            "drill-progress persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 34 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 34 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 34 planning docs", planning_combined, ["Release Evidence Gate Dependency Map", "Phase 34"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 34 handoff docs", handoff_combined, ["Phase 34"])
    require_tokens(
        "Phase 34 handoff docs",
        handoff_combined,
        ["pnpm verify:phase34-release-evidence-gate-dependency-map-gate"],
    )
    require_tokens("Phase 34 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 34 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE34_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase33_circularity() -> None:
    forbidden = [
        "verify:phase34-release-evidence-gate-dependency-map-gate",
        "phase34-release",
        "include-evidence-gate-dependency-map",
    ]
    for path in PHASE18_TO_PHASE33_VERIFIERS:
        text = read_text(path)
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{path.relative_to(ROOT)} must not depend on Phase 34: {', '.join(hits)}")


def verify_phase33_generator_independence() -> None:
    backup = DEPENDENCY_MAP.with_suffix(".json.phase34-verifier-backup")
    DEPENDENCY_MAP.rename(backup)
    try:
        run(
            [
                "python3",
                "scripts/generate_phase18_release_readiness_metadata.py",
                "--include-history",
                "--include-review",
                "--include-boundary",
                "--include-handoff",
                "--include-risk",
                "--include-decision",
                "--include-runbook",
                "--include-troubleshooting",
                "--include-glossary",
                "--include-evidence-catalog",
                "--include-coverage-matrix",
                "--include-acceptance-checklist",
                "--include-evidence-review-sequence",
                "--include-evidence-escalation-matrix",
                "--include-evidence-drill-script",
                "--check",
            ]
        )
    finally:
        backup.rename(DEPENDENCY_MAP)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_dependency_map()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase33_circularity()
    verify_phase33_generator_independence()
    run(
        [
            "python3",
            "scripts/generate_phase18_release_readiness_metadata.py",
            "--include-history",
            "--include-review",
            "--include-boundary",
            "--include-handoff",
            "--include-risk",
            "--include-decision",
            "--include-runbook",
            "--include-troubleshooting",
            "--include-glossary",
            "--include-evidence-catalog",
            "--include-coverage-matrix",
            "--include-acceptance-checklist",
            "--include-evidence-review-sequence",
            "--include-evidence-escalation-matrix",
            "--include-evidence-drill-script",
            "--include-evidence-gate-dependency-map",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase33-release-evidence-drill-script-gate"])
    run(["git", "diff", "--check"])
    print("Phase 34 release evidence gate dependency map verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
