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
DEPENDENCY_MAP = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-dependency-map.json"
TRIAGE = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-failure-triage.json"
ADR = ROOT / "docs" / "architecture" / "adr-0032-release-evidence-gate-failure-triage.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-30-clawperch-v5-release-evidence-gate-failure-triage-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-30-clawperch-v5-phase35-release-evidence-gate-failure-triage.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase35_release_evidence_gate_failure_triage.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE34_VERIFIER = ROOT / "scripts" / "verify_phase34_release_evidence_gate_dependency_map.py"
PHASE33_VERIFIER = ROOT / "scripts" / "verify_phase33_release_evidence_drill_script.py"
PHASE18_TO_PHASE34_VERIFIERS = [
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
    ROOT / "scripts" / "verify_phase32_release_evidence_escalation_matrix.py",
    PHASE33_VERIFIER,
    PHASE34_VERIFIER,
]

EXPECTED_SCRIPT = "python3 scripts/verify_phase35_release_evidence_gate_failure_triage.py"
EXPECTED_ITEMS = [
    {
        "id": "runtime-gate-triage",
        "label": "Runtime gate triage",
        "gateDependencyMapItemId": "runtime-gate-dependency",
        "triageOrder": 1,
        "failureSymptom": "Runtime evidence gate dependency reports static metadata drift.",
        "firstSafeCheck": "Compare the Phase 34 dependency row and Phase 8 gate label without reading runtime payloads.",
        "escalationCue": "Escalate with the dependency row id and sanitized gate label only.",
        "blockedResponse": "Do not run runtime providers, read raw payloads, or store gate output.",
        "evidenceCommands": [
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "pnpm verify:phase8-release-gate",
        ],
    },
    {
        "id": "scanner-gate-triage",
        "label": "Scanner gate triage",
        "gateDependencyMapItemId": "scanner-gate-dependency",
        "triageOrder": 2,
        "failureSymptom": "Scanner evidence gate dependency reports allowlist or redaction drift.",
        "firstSafeCheck": "Compare the Phase 34 scanner row with Phase 8 and sensitive-marker gate labels only.",
        "escalationCue": "Escalate with the scanner dependency row id and sanitized command labels.",
        "blockedResponse": "Do not open local roots, broaden scanner access, or retain scanner file contents.",
        "evidenceCommands": [
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-gate-triage",
        "label": "Command gate triage",
        "gateDependencyMapItemId": "command-gate-dependency",
        "triageOrder": 3,
        "failureSymptom": "Command evidence gate dependency reports dangerous-command boundary drift.",
        "firstSafeCheck": "Compare the Phase 34 command row with the Phase 16 safety index gate label.",
        "escalationCue": "Escalate with the command dependency row id and blocked command-boundary label.",
        "blockedResponse": "Do not build shell strings, execute commands, or retain raw command output.",
        "evidenceCommands": [
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-gate-triage",
        "label": "Privacy gate triage",
        "gateDependencyMapItemId": "privacy-gate-dependency",
        "triageOrder": 4,
        "failureSymptom": "Privacy evidence gate dependency reports sensitive-marker or redaction drift.",
        "firstSafeCheck": "Compare the Phase 34 privacy row with sensitive-marker and escalation gate labels.",
        "escalationCue": "Escalate with the privacy dependency row id and sanitized redaction label.",
        "blockedResponse": "Do not retain raw payloads, paths, prompts, logs, adapter output, or scanner contents.",
        "evidenceCommands": [
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "artifact-gate-triage",
        "label": "Artifact gate triage",
        "gateDependencyMapItemId": "artifact-gate-dependency",
        "triageOrder": 5,
        "failureSymptom": "Artifact evidence gate dependency reports release handoff artifact drift.",
        "firstSafeCheck": "Compare the Phase 34 artifact row with the Phase 22 handoff packet gate label.",
        "escalationCue": "Escalate with the artifact dependency row id and static handoff label.",
        "blockedResponse": "Do not export files, create archives, upload artifacts, open links, or open local files.",
        "evidenceCommands": [
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    },
    {
        "id": "handoff-gate-triage",
        "label": "Handoff gate triage",
        "gateDependencyMapItemId": "handoff-gate-dependency",
        "triageOrder": 6,
        "failureSymptom": "Handoff evidence gate dependency reports startup or freshness drift.",
        "firstSafeCheck": "Compare the Phase 34 handoff row with the Phase 15 handoff freshness gate label.",
        "escalationCue": "Escalate with the handoff dependency row id and next-startup label only.",
        "blockedResponse": "Do not store review state, drill progress, dependency state, or failure state.",
        "evidenceCommands": [
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
    },
]
EXPECTED_COMMANDS = [
    "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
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
    "failure-state",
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
    "failureState",
    "failureProgress",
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
PHASE35_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    TRIAGE,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 35 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 35 Release Evidence Gate Failure Triage Checkpoint")
        end = text.index("\n## Phase 34", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 35: Release Evidence Gate Failure Triage")
        end = text.index("\n## Phase 34", start)
        return text[start:end]
    if path == README:
        start = text.index("### Phase 35 Release Evidence Gate Failure Triage")
        end = text.index("\n### Phase 34", start)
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
        DEPENDENCY_MAP,
        TRIAGE,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE34_VERIFIER,
        PHASE33_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase35-release-evidence-gate-failure-triage-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase35-release-evidence-gate-failure-triage-gate")


def verify_triage() -> None:
    index = load_json(INDEX)
    dependency_map = load_json(DEPENDENCY_MAP)
    triage = load_json(TRIAGE)

    if triage.get("schemaVersion") != "clawperch.release-evidence-gate-failure-triage.v1":
        raise AssertionError("Phase 35 triage schemaVersion mismatch")
    if triage.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-gate-dependency-map.json",
    ]:
        raise AssertionError("Phase 35 triage generatedFrom mismatch")
    for source in [index, dependency_map]:
        if triage.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 35 triage blockedScopes must match upstream metadata")
        if triage.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 35 triage redaction flags must match upstream metadata")
    if triage.get("items") != EXPECTED_ITEMS:
        raise AssertionError("Phase 35 triage items drifted from the expected guide")

    dependency_ids = {
        item.get("id")
        for item in dependency_map.get("items", [])
        if isinstance(item, dict)
    }
    for expected_order, item in enumerate(triage["items"], start=1):
        if item["gateDependencyMapItemId"] not in dependency_ids:
            raise AssertionError(
                "Phase 35 triage references unknown dependency map id: "
                f"{item['gateDependencyMapItemId']}"
            )
        if item["triageOrder"] != expected_order:
            raise AssertionError("Phase 35 triage triageOrder must be contiguous and ordered")
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 35 triage evidence commands must be pnpm verify labels")

    combined = json.dumps(triage, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 35 triage contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 35 generated metadata",
        text,
        [
            "ReleaseReadinessGateFailureTriageItem",
            "gateFailureTriageSchemaVersion",
            "gateFailureTriageUpdatedAt",
            "gateFailureTriageCountLabel",
            "gateFailureTriageItems",
            "clawperch.release-evidence-gate-failure-triage.v1",
            "失败分诊 6 项",
            "Runtime gate triage",
            "Privacy gate triage",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 35 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 35 rendering",
        text,
        [
            'aria-label="发布就绪证据门禁失败分诊"',
            "发布证据门禁失败分诊",
            "releaseReadiness.gateFailureTriageCountLabel",
            "releaseReadiness.gateFailureTriageItems",
        ],
    )
    forbidden = [
        "导出失败分诊",
        "运行失败分诊门禁",
        "记录失败状态",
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
        "failureState",
        "failureProgress",
        "dependencyState",
        "dependencyProgress",
        "drillState",
        "drillProgress",
        "reviewState",
        "reviewProgress",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel failure triage must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 35 test",
        test_text,
        [
            "发布证据门禁失败分诊",
            "失败分诊 6 项",
            "Runtime gate triage",
            "Privacy gate triage",
            "导出失败分诊",
            "运行失败分诊门禁",
            "记录失败状态",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 35 section",
        readme,
        [
            "### Phase 35 Release Evidence Gate Failure Triage",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "static release evidence gate failure triage",
            "does not enable logs ingestion",
            "failure-state persistence",
            "dependency-state persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 35 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 35 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 35 planning docs", planning_combined, ["Release Evidence Gate Failure Triage", "Phase 35"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 35 handoff docs", handoff_combined, ["Phase 35"])
    require_tokens(
        "Phase 35 handoff docs",
        handoff_combined,
        ["pnpm verify:phase35-release-evidence-gate-failure-triage-gate"],
    )
    require_tokens("Phase 35 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 35 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE35_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase34_circularity() -> None:
    forbidden = [
        "verify:phase35-release-evidence-gate-failure-triage-gate",
        "phase35-release",
        "include-evidence-gate-failure-triage",
    ]
    for path in PHASE18_TO_PHASE34_VERIFIERS:
        text = read_text(path)
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{path.relative_to(ROOT)} must not depend on Phase 35: {', '.join(hits)}")


def verify_phase34_generator_independence() -> None:
    backup = TRIAGE.with_suffix(".json.phase35-verifier-backup")
    TRIAGE.rename(backup)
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
                "--include-evidence-gate-dependency-map",
                "--check",
            ]
        )
    finally:
        backup.rename(TRIAGE)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_triage()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase34_circularity()
    verify_phase34_generator_independence()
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
            "--include-evidence-gate-failure-triage",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase34-release-evidence-gate-dependency-map-gate"])
    run(["git", "diff", "--check"])
    print("Phase 35 release evidence gate failure triage verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
