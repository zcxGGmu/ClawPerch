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
TRIAGE = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-failure-triage.json"
FAQ = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-reviewer-faq.json"
ADR = ROOT / "docs" / "architecture" / "adr-0033-release-evidence-gate-reviewer-faq.md"
SPEC = (
    ROOT
    / "docs"
    / "superpowers"
    / "specs"
    / "2026-07-31-clawperch-v5-release-evidence-gate-reviewer-faq-design.md"
)
PLAN = (
    ROOT
    / "docs"
    / "superpowers"
    / "plans"
    / "2026-07-31-clawperch-v5-phase36-release-evidence-gate-reviewer-faq.md"
)
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase36_release_evidence_gate_reviewer_faq.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE35_VERIFIER = ROOT / "scripts" / "verify_phase35_release_evidence_gate_failure_triage.py"
PHASE34_VERIFIER = ROOT / "scripts" / "verify_phase34_release_evidence_gate_dependency_map.py"
PHASE18_TO_PHASE35_VERIFIERS = [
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
    ROOT / "scripts" / "verify_phase33_release_evidence_drill_script.py",
    PHASE34_VERIFIER,
    PHASE35_VERIFIER,
]

EXPECTED_SCRIPT = "python3 scripts/verify_phase36_release_evidence_gate_reviewer_faq.py"
EXPECTED_ITEMS = [
    {
        "id": "runtime-gate-reviewer-faq",
        "label": "Runtime gate reviewer FAQ",
        "gateFailureTriageItemId": "runtime-gate-triage",
        "faqOrder": 1,
        "reviewerQuestion": "What should I check when runtime gate triage reports drift?",
        "reviewerAnswer": "Use the static triage row and Phase 8 gate label only.",
        "safeEvidenceCue": "Read the sanitized command label and dependency row id.",
        "blockedAction": "Do not run providers, read raw payloads, or store gate output.",
        "evidenceCommands": [
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase8-release-gate",
        ],
    },
    {
        "id": "scanner-gate-reviewer-faq",
        "label": "Scanner gate reviewer FAQ",
        "gateFailureTriageItemId": "scanner-gate-triage",
        "faqOrder": 2,
        "reviewerQuestion": "What should I check when scanner gate triage reports drift?",
        "reviewerAnswer": "Compare only the static scanner triage row and allowlist gate labels.",
        "safeEvidenceCue": "Use Phase 8 and sensitive-marker command labels without opening local roots.",
        "blockedAction": "Do not broaden scanner access, open roots, or retain scanner file contents.",
        "evidenceCommands": [
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase8-release-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "command-gate-reviewer-faq",
        "label": "Command gate reviewer FAQ",
        "gateFailureTriageItemId": "command-gate-triage",
        "faqOrder": 3,
        "reviewerQuestion": "What should I check when command gate triage reports drift?",
        "reviewerAnswer": "Confirm the static command-boundary triage row and Phase 16 safety index label.",
        "safeEvidenceCue": "Use the blocked command-boundary label and safe verifier command names.",
        "blockedAction": "Do not build shell strings, execute commands, or retain raw command output.",
        "evidenceCommands": [
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase16-safety-index-gate",
        ],
    },
    {
        "id": "privacy-gate-reviewer-faq",
        "label": "Privacy gate reviewer FAQ",
        "gateFailureTriageItemId": "privacy-gate-triage",
        "faqOrder": 4,
        "reviewerQuestion": "What should I check when privacy gate triage reports drift?",
        "reviewerAnswer": "Confirm the static privacy triage row and redaction command labels only.",
        "safeEvidenceCue": "Use sanitized redaction labels and sensitive-marker verifier names.",
        "blockedAction": "Do not retain raw payloads, prompts, logs, paths, adapter output, or scanner contents.",
        "evidenceCommands": [
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:sensitive",
        ],
    },
    {
        "id": "artifact-gate-reviewer-faq",
        "label": "Artifact gate reviewer FAQ",
        "gateFailureTriageItemId": "artifact-gate-triage",
        "faqOrder": 5,
        "reviewerQuestion": "What should I check when artifact gate triage reports drift?",
        "reviewerAnswer": "Use the static artifact triage row and Phase 22 handoff packet gate label.",
        "safeEvidenceCue": "Read only checked-in artifact labels and sanitized handoff focus text.",
        "blockedAction": "Do not export files, create archives, upload artifacts, open links, or open local files.",
        "evidenceCommands": [
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    },
    {
        "id": "handoff-gate-reviewer-faq",
        "label": "Handoff gate reviewer FAQ",
        "gateFailureTriageItemId": "handoff-gate-triage",
        "faqOrder": 6,
        "reviewerQuestion": "What should I check when handoff gate triage reports drift?",
        "reviewerAnswer": "Compare the static handoff triage row and Phase 15 freshness gate label.",
        "safeEvidenceCue": "Use next-startup freshness labels without storing review or failure progress.",
        "blockedAction": "Do not store FAQ state, review state, drill progress, dependency state, or failure state.",
        "evidenceCommands": [
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
            "pnpm verify:phase15-safety-handoff-gate",
        ],
    },
]
EXPECTED_COMMANDS = [
    "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
    "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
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
    "FAQ-state",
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
PHASE36_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    FAQ,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 36 file: {path.relative_to(ROOT)}")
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
        start = text.index("## Phase 36 Release Evidence Gate Reviewer FAQ Checkpoint")
        end = text.index("\n## Phase 35", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 36: Release Evidence Gate Reviewer FAQ")
        end = text.index("\n## Phase 35", start)
        return text[start:end]
    if path == README:
        start = text.index("### Phase 36 Release Evidence Gate Reviewer FAQ")
        end = text.index("\n### Phase 35", start)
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
        TRIAGE,
        FAQ,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE35_VERIFIER,
        PHASE34_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase36-release-evidence-gate-reviewer-faq-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase36-release-evidence-gate-reviewer-faq-gate")


def verify_faq() -> None:
    index = load_json(INDEX)
    triage = load_json(TRIAGE)
    faq = load_json(FAQ)

    if faq.get("schemaVersion") != "clawperch.release-evidence-gate-reviewer-faq.v1":
        raise AssertionError("Phase 36 FAQ schemaVersion mismatch")
    if faq.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-gate-failure-triage.json",
    ]:
        raise AssertionError("Phase 36 FAQ generatedFrom mismatch")
    for source in [index, triage]:
        if faq.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError("Phase 36 FAQ blockedScopes must match upstream metadata")
        if faq.get("redaction") != source.get("redaction"):
            raise AssertionError("Phase 36 FAQ redaction flags must match upstream metadata")
    if faq.get("items") != EXPECTED_ITEMS:
        raise AssertionError("Phase 36 FAQ items drifted from the expected guide")

    triage_ids = {item.get("id") for item in triage.get("items", []) if isinstance(item, dict)}
    for expected_order, item in enumerate(faq["items"], start=1):
        if item["gateFailureTriageItemId"] not in triage_ids:
            raise AssertionError(
                "Phase 36 FAQ references unknown triage id: "
                f"{item['gateFailureTriageItemId']}"
            )
        if item["faqOrder"] != expected_order:
            raise AssertionError("Phase 36 FAQ faqOrder must be contiguous and ordered")
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Phase 36 FAQ evidence commands must be pnpm verify labels")

    combined = json.dumps(faq, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 36 FAQ contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 36 generated metadata",
        text,
        [
            "ReleaseReadinessGateReviewerFaqItem",
            "gateReviewerFaqSchemaVersion",
            "gateReviewerFaqUpdatedAt",
            "gateReviewerFaqCountLabel",
            "gateReviewerFaqItems",
            "clawperch.release-evidence-gate-reviewer-faq.v1",
            "评审 FAQ 6 项",
            "Runtime gate reviewer FAQ",
            "Privacy gate reviewer FAQ",
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 36 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 36 rendering",
        text,
        [
            'aria-label="发布就绪证据门禁评审 FAQ"',
            "发布证据门禁评审 FAQ",
            "releaseReadiness.gateReviewerFaqCountLabel",
            "releaseReadiness.gateReviewerFaqItems",
        ],
    )
    forbidden = [
        "导出评审 FAQ",
        "运行评审 FAQ 门禁",
        "记录 FAQ 状态",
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
        "faqProgress",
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
        raise AssertionError(f"SettingsPanel reviewer FAQ must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 36 test",
        test_text,
        [
            "发布证据门禁评审 FAQ",
            "评审 FAQ 6 项",
            "Runtime gate reviewer FAQ",
            "Privacy gate reviewer FAQ",
            "导出评审 FAQ",
            "运行评审 FAQ 门禁",
            "记录 FAQ 状态",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 36 section",
        readme,
        [
            "### Phase 36 Release Evidence Gate Reviewer FAQ",
            "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
            "static release evidence gate reviewer FAQ",
            "does not enable logs ingestion",
            "FAQ-state persistence",
            "failure-state persistence",
            "local file-open behavior",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 36 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 36 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 36 planning docs", planning_combined, ["Release Evidence Gate Reviewer FAQ", "Phase 36"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 36 handoff docs", handoff_combined, ["Phase 36"])
    require_tokens(
        "Phase 36 handoff docs",
        handoff_combined,
        ["pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate"],
    )
    require_tokens("Phase 36 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 36 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE36_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase35_circularity() -> None:
    forbidden = [
        "verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "phase36-release",
        "include-evidence-gate-reviewer-faq",
    ]
    for path in PHASE18_TO_PHASE35_VERIFIERS:
        text = read_text(path)
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{path.relative_to(ROOT)} must not depend on Phase 36: {', '.join(hits)}")


def verify_phase35_generator_independence() -> None:
    backup = FAQ.with_suffix(".json.phase36-verifier-backup")
    FAQ.rename(backup)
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
                "--include-evidence-gate-failure-triage",
                "--check",
            ]
        )
    finally:
        backup.rename(FAQ)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_faq()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase35_circularity()
    verify_phase35_generator_independence()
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
            "--include-evidence-gate-reviewer-faq",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase35-release-evidence-gate-failure-triage-gate"])
    run(["git", "diff", "--check"])
    print("Phase 36 release evidence gate reviewer FAQ verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
