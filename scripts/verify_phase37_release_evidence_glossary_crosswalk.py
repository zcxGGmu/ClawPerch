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
GLOSSARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-glossary.json"
EVIDENCE_CATALOG = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-catalog.json"
CROSSWALK = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-glossary-crosswalk.json"
ADR = ROOT / "docs" / "architecture" / "adr-0034-release-evidence-glossary-crosswalk.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-31-clawperch-v5-release-evidence-glossary-crosswalk-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-31-clawperch-v5-phase37-release-evidence-glossary-crosswalk.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase37_release_evidence_glossary_crosswalk.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE28_VERIFIER = ROOT / "scripts" / "verify_phase28_release_evidence_catalog.py"
PHASE27_VERIFIER = ROOT / "scripts" / "verify_phase27_release_readiness_glossary.py"
PHASE18_TO_PHASE36_VERIFIERS = [
    ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py",
    ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py",
    ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py",
    ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py",
    ROOT / "scripts" / "verify_phase22_release_handoff_packet.py",
    ROOT / "scripts" / "verify_phase23_release_risk_register.py",
    ROOT / "scripts" / "verify_phase24_release_decision_summary.py",
    ROOT / "scripts" / "verify_phase25_release_operator_runbook.py",
    ROOT / "scripts" / "verify_phase26_release_troubleshooting_index.py",
    PHASE27_VERIFIER,
    PHASE28_VERIFIER,
    ROOT / "scripts" / "verify_phase29_release_evidence_coverage_matrix.py",
    ROOT / "scripts" / "verify_phase30_release_evidence_acceptance_checklist.py",
    ROOT / "scripts" / "verify_phase31_release_evidence_review_sequence.py",
    ROOT / "scripts" / "verify_phase32_release_evidence_escalation_matrix.py",
    ROOT / "scripts" / "verify_phase33_release_evidence_drill_script.py",
    ROOT / "scripts" / "verify_phase34_release_evidence_gate_dependency_map.py",
    ROOT / "scripts" / "verify_phase35_release_evidence_gate_failure_triage.py",
    ROOT / "scripts" / "verify_phase36_release_evidence_gate_reviewer_faq.py",
]

EXPECTED_SCRIPT = "python3 scripts/verify_phase37_release_evidence_glossary_crosswalk.py"
EXPECTED_ITEMS = [
    {
        "id": "runtime-term-crosswalk",
        "label": "Runtime evidence term crosswalk",
        "glossaryTermId": "fixture-mode",
        "evidenceCatalogItemId": "gate-chain-evidence",
        "crosswalkOrder": 1,
        "safeInterpretation": "Fixture mode remains the deterministic release baseline.",
        "evidenceSurface": "Use the checked-in gate chain evidence label only.",
        "blockedMisread": "Do not treat the term as approval for live provider reads.",
        "evidenceCommands": [
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "pnpm verify:phase28-release-evidence-catalog-gate",
        ],
    },
    {
        "id": "scanner-term-crosswalk",
        "label": "Scanner evidence term crosswalk",
        "glossaryTermId": "local-scanner-allowlist",
        "evidenceCatalogItemId": "sensitive-boundary-evidence",
        "crosswalkOrder": 2,
        "safeInterpretation": "Scanner review remains allowlist-only and metadata-only.",
        "evidenceSurface": "Use sensitive-boundary evidence labels without opening local roots.",
        "blockedMisread": "Do not treat the term as approval for broad scanner access.",
        "evidenceCommands": [
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "pnpm verify:phase28-release-evidence-catalog-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-term-crosswalk",
        "label": "Command evidence term crosswalk",
        "glossaryTermId": "command-broker-dangerous-block",
        "evidenceCatalogItemId": "troubleshooting-evidence",
        "crosswalkOrder": 3,
        "safeInterpretation": "Command Broker review remains tied to static blocked-command labels.",
        "evidenceSurface": "Use troubleshooting evidence labels and existing safety gate names only.",
        "blockedMisread": "Do not treat the term as approval to execute shell commands.",
        "evidenceCommands": [
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "pnpm verify:phase28-release-evidence-catalog-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-term-crosswalk",
        "label": "Privacy evidence term crosswalk",
        "glossaryTermId": "raw-payload-redaction",
        "evidenceCatalogItemId": "sensitive-boundary-evidence",
        "crosswalkOrder": 4,
        "safeInterpretation": "Privacy review remains sanitized and excludes raw payload retention.",
        "evidenceSurface": "Use sensitive-boundary evidence labels and redaction gate names only.",
        "blockedMisread": "Do not treat the term as approval to retain raw payloads or command output.",
        "evidenceCommands": [
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "pnpm verify:phase28-release-evidence-catalog-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "metadata-term-crosswalk",
        "label": "Metadata evidence term crosswalk",
        "glossaryTermId": "static-release-metadata",
        "evidenceCatalogItemId": "static-metadata-evidence",
        "crosswalkOrder": 5,
        "safeInterpretation": "Release metadata remains generated from checked-in JSON only.",
        "evidenceSurface": "Use the static generated metadata evidence label only.",
        "blockedMisread": "Do not treat the term as approval for runtime source reads.",
        "evidenceCommands": [
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "pnpm verify:phase28-release-evidence-catalog-gate",
            "pnpm verify:phase18-release-readiness-sync-gate",
        ],
    },
    {
        "id": "handoff-term-crosswalk",
        "label": "Handoff evidence term crosswalk",
        "glossaryTermId": "handoff-freshness",
        "evidenceCatalogItemId": "handoff-evidence",
        "crosswalkOrder": 6,
        "safeInterpretation": "Handoff review remains a static startup-status freshness check.",
        "evidenceSurface": "Use the checked-in next-startup prompt evidence label only.",
        "blockedMisread": "Do not treat the term as approval to persist reviewer state.",
        "evidenceCommands": [
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "pnpm verify:phase28-release-evidence-catalog-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
    },
]
EXPECTED_COMMANDS = [
    "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
    "pnpm verify:phase28-release-evidence-catalog-gate",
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
    "export/archive behavior",
    "external-link behavior",
    "local file-open behavior",
    "FAQ-state",
    "review-state",
    "drill-progress",
    "dependency-state",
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
    "faqState",
    "faqProgress",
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
PHASE37_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    CROSSWALK,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 37 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 37 Release Evidence Glossary Crosswalk Checkpoint")
        end = text.index("\n## Phase 36", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 37: Release Evidence Glossary Crosswalk")
        end = text.index("\n## Phase 36", start)
        return text[start:end]
    if path == README:
        start = text.index("### Phase 37 Release Evidence Glossary Crosswalk")
        end = text.index("\n### Phase 36", start)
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
        GLOSSARY,
        EVIDENCE_CATALOG,
        CROSSWALK,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE28_VERIFIER,
        PHASE27_VERIFIER,
    ]:
        read_text(path)
    for path in PHASE18_TO_PHASE36_VERIFIERS:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase37-release-evidence-glossary-crosswalk-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase37-release-evidence-glossary-crosswalk-gate")


def verify_crosswalk() -> None:
    index = load_json(INDEX)
    glossary = load_json(GLOSSARY)
    catalog = load_json(EVIDENCE_CATALOG)
    crosswalk = load_json(CROSSWALK)

    if crosswalk.get("schemaVersion") != "clawperch.release-evidence-glossary-crosswalk.v1":
        raise AssertionError("Phase 37 glossary crosswalk schemaVersion mismatch")
    if crosswalk.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-glossary.json",
        "docs/release/clawperch-v5-release-evidence-catalog.json",
    ]:
        raise AssertionError("Phase 37 glossary crosswalk generatedFrom mismatch")
    for source in [index, glossary, catalog]:
        if crosswalk.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 37 glossary crosswalk blockedScopes must match upstream metadata")
        if crosswalk.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 37 glossary crosswalk redaction flags must match upstream metadata")
    if crosswalk.get("items") != EXPECTED_ITEMS:
        raise AssertionError("Phase 37 glossary crosswalk items drifted from the expected sequence")

    glossary_ids = {item.get("id") for item in glossary.get("items", []) if isinstance(item, dict)}
    catalog_ids = {item.get("id") for item in catalog.get("items", []) if isinstance(item, dict)}
    for expected_order, item in enumerate(crosswalk["items"], start=1):
        if item["glossaryTermId"] not in glossary_ids:
            raise AssertionError(f"Phase 37 crosswalk references unknown glossary term: {item['glossaryTermId']}")
        if item["evidenceCatalogItemId"] not in catalog_ids:
            raise AssertionError(
                f"Phase 37 crosswalk references unknown evidence item: {item['evidenceCatalogItemId']}"
            )
        if item["crosswalkOrder"] != expected_order:
            raise AssertionError("Phase 37 crosswalk crosswalkOrder must be contiguous and ordered")
        for key in ["safeInterpretation", "evidenceSurface", "blockedMisread"]:
            if not isinstance(item.get(key), str) or not item[key]:
                raise AssertionError(f"Phase 37 crosswalk {key} must be non-empty sanitized text")
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 37 crosswalk evidence commands must be pnpm verify labels")

    combined = json.dumps(crosswalk, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 37 glossary crosswalk contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 37 generated metadata",
        text,
        [
            "ReleaseReadinessEvidenceGlossaryCrosswalkItem",
            "evidenceGlossaryCrosswalkSchemaVersion",
            "evidenceGlossaryCrosswalkUpdatedAt",
            "evidenceGlossaryCrosswalkCountLabel",
            "evidenceGlossaryCrosswalkItems",
            "clawperch.release-evidence-glossary-crosswalk.v1",
            "术语交叉索引 6 项",
            "Runtime evidence term crosswalk",
            "Privacy evidence term crosswalk",
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 37 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 37 rendering",
        text,
        [
            'aria-label="发布就绪证据术语交叉索引"',
            "发布证据术语交叉索引",
            "releaseReadiness.evidenceGlossaryCrosswalkCountLabel",
            "releaseReadiness.evidenceGlossaryCrosswalkItems",
            "glossaryTermId",
            "evidenceCatalogItemId",
            "crosswalkOrder",
        ],
    )
    forbidden = [
        "导出术语交叉索引",
        "运行术语交叉索引门禁",
        "记录术语交叉索引状态",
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
        "faqState",
        "reviewState",
        "drillProgress",
        "dependencyState",
        "failureState",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel glossary crosswalk must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 37 test",
        test_text,
        [
            "发布证据术语交叉索引",
            "术语交叉索引 6 项",
            "Runtime evidence term crosswalk",
            "Privacy evidence term crosswalk",
            "导出术语交叉索引",
            "运行术语交叉索引门禁",
            "记录术语交叉索引状态",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 37 section",
        readme,
        [
            "### Phase 37 Release Evidence Glossary Crosswalk",
            "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
            "static release evidence glossary crosswalk",
            "does not enable logs ingestion",
            "FAQ-state persistence",
            "failure-state persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 37 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 37 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 37 planning docs", planning_combined, ["Release Evidence Glossary Crosswalk", "Phase 37"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 37 handoff docs", handoff_combined, ["Phase 37", "implementation checkpoint"])
    require_tokens(
        "Phase 37 handoff docs",
        handoff_combined,
        ["pnpm verify:phase37-release-evidence-glossary-crosswalk-gate"],
    )
    require_tokens("Phase 37 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 37 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE37_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase36_circularity() -> None:
    forbidden = [
        "verify:phase37-release-evidence-glossary-crosswalk-gate",
        "phase37-release",
        "include-evidence-glossary-crosswalk",
        "evidence-glossary-crosswalk",
    ]
    for path in PHASE18_TO_PHASE36_VERIFIERS:
        text = read_text(path)
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{path.relative_to(ROOT)} must not depend on Phase 37: {', '.join(hits)}")


def verify_phase28_independence() -> None:
    backup = CROSSWALK.with_suffix(".json.phase37-verifier-backup")
    CROSSWALK.rename(backup)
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
                "--check",
            ]
        )
        run(["pnpm", "verify:phase28-release-evidence-catalog-gate"])
    finally:
        backup.rename(CROSSWALK)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_crosswalk()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase36_circularity()
    verify_phase28_independence()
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
            "--include-evidence-glossary-crosswalk",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["git", "diff", "--check"])
    print("Phase 37 release evidence glossary crosswalk verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
