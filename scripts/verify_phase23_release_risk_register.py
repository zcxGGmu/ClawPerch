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
HISTORY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-history.json"
REVIEW = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-review.json"
BOUNDARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-boundary-matrix.json"
HANDOFF = ROOT / "docs" / "release" / "clawperch-v5-release-handoff-packet.json"
RISK = ROOT / "docs" / "release" / "clawperch-v5-release-risk-register.json"
RELEASE_NOTES = ROOT / "docs" / "release" / "clawperch-v5-mvp-release-notes.md"
QA = ROOT / "docs" / "release" / "clawperch-v5-mvp-qa.md"
ADR = ROOT / "docs" / "architecture" / "adr-0020-release-risk-register.md"
SPEC = ROOT / "docs" / "superpowers" / "specs" / "2026-07-28-clawperch-v5-release-risk-register-design.md"
PLAN = ROOT / "docs" / "superpowers" / "plans" / "2026-07-28-clawperch-v5-phase23-release-risk-register.md"
GENERATOR = ROOT / "scripts" / "generate_phase18_release_readiness_metadata.py"
VERIFIER_TEST = ROOT / "scripts" / "tests" / "test_phase23_release_risk_register.py"
METADATA = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"
METADATA_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.test.ts"
SETTINGS_PANEL = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.tsx"
SETTINGS_PANEL_TEST = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "SettingsPanel.test.tsx"
PHASE22_VERIFIER = ROOT / "scripts" / "verify_phase22_release_handoff_packet.py"
PHASE21_VERIFIER = ROOT / "scripts" / "verify_phase21_release_readiness_boundary_matrix.py"
PHASE20_VERIFIER = ROOT / "scripts" / "verify_phase20_release_readiness_review_checklist.py"
PHASE19_VERIFIER = ROOT / "scripts" / "verify_phase19_release_readiness_history_snapshot.py"
PHASE18_VERIFIER = ROOT / "scripts" / "verify_phase18_release_readiness_metadata_sync.py"

EXPECTED_SCRIPT = "python3 scripts/verify_phase23_release_risk_register.py"
EXPECTED_COMMANDS = [
    "pnpm verify:phase23-release-risk-register-gate",
    "pnpm verify:phase22-release-handoff-packet-gate",
    "pnpm verify:phase21-release-boundary-matrix-gate",
    "pnpm verify:phase20-release-readiness-review-gate",
    "pnpm verify:phase19-release-readiness-history-gate",
    "pnpm verify:phase18-release-readiness-sync-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
    "pnpm verify:phase12-safety-manifest-gate",
    "pnpm verify:phase11-age-retention-gate",
    "pnpm verify:phase10-ci-gate",
    "pnpm verify:phase9-diagnostics-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:sensitive",
]
EXPECTED_RISK_ITEMS = [
    {
        "id": "fixture-mode-release-default",
        "label": "Fixture mode remains release default",
        "category": "runtime-boundary",
        "severity": "medium",
        "riskStatement": "Operators may mistake fixture-safe release behavior for enabled real-source operation.",
        "mitigation": "Keep real providers disabled by default and verify fixture determinism before handoff.",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "local-scanner-scope",
        "label": "Local Scanner scope remains narrow",
        "category": "scanner-boundary",
        "severity": "high",
        "riskStatement": "Scanner scope drift could expose local file content or broad workspace metadata.",
        "mitigation": "Keep Local Scanner allowlist-only and metadata/summaries-only.",
        "evidenceCommand": "pnpm verify:phase8-release-gate",
    },
    {
        "id": "command-boundary",
        "label": "Dangerous command execution remains blocked",
        "category": "command-boundary",
        "severity": "high",
        "riskStatement": "Command Broker drift could make unsafe command paths look operationally available.",
        "mitigation": "Keep dangerous commands blocked and expose only safe labels in release metadata.",
        "evidenceCommand": "pnpm verify:phase16-safety-index-gate",
    },
    {
        "id": "raw-payload-boundary",
        "label": "Raw payload retention remains blocked",
        "category": "privacy-boundary",
        "severity": "high",
        "riskStatement": "Raw provider payloads, prompts, logs, scanner contents, or command output could leak into checked-in artifacts.",
        "mitigation": "Keep all release metadata sanitized and run the sensitive marker gate.",
        "evidenceCommand": "pnpm verify:sensitive",
    },
    {
        "id": "release-metadata-drift",
        "label": "Release readiness metadata can drift",
        "category": "metadata-sync",
        "severity": "medium",
        "riskStatement": "Settings release-readiness copy can become stale if generated metadata is not refreshed.",
        "mitigation": "Use the offline generator check and Phase 22 handoff gate before release review.",
        "evidenceCommand": "pnpm verify:phase22-release-handoff-packet-gate",
    },
    {
        "id": "export-artifact-boundary",
        "label": "Export/archive behavior remains blocked",
        "category": "artifact-boundary",
        "severity": "medium",
        "riskStatement": "A release handoff could accidentally become an export, archive, or upload workflow.",
        "mitigation": "Keep handoff and risk metadata static, repository-relative, and read-only.",
        "evidenceCommand": "pnpm verify:phase22-release-handoff-packet-gate",
    },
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
PHASE23_PLANNING_CHECKPOINT = "496cab8 docs: 规划 Phase 23 发布风险登记"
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
    "execute_shell_command",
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
PHASE23_FORBIDDEN_SCAN_FILES = [
    README,
    TODO,
    CHECKLIST,
    NEXT_STARTUP,
    ADR,
    SPEC,
    PLAN,
    RISK,
    VERIFIER_TEST,
    METADATA_TEST,
    SETTINGS_PANEL_TEST,
]
FORBIDDEN_MARKER_ALLOWLIST = {
    SETTINGS_PANEL_TEST: ["/Users/zq/private/raw-workspace"],
}


def read_text(path: Path) -> str:
    if not path.is_file():
        raise AssertionError(f"Missing required Phase 23 file: {path.relative_to(ROOT)}")
    return path.read_text(encoding="utf-8")


def run(command: list[str]) -> None:
    print(f"$ {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=ROOT, check=True)


def require_tokens(label: str, text: str, tokens: list[str]) -> None:
    missing = [token for token in tokens if token not in text]
    if missing:
        raise AssertionError(f"{label} is missing required token(s): {', '.join(missing)}")


def forbidden_hits(path: Path, text: str) -> list[str]:
    allowed = FORBIDDEN_MARKER_ALLOWLIST.get(path, [])
    return [marker for marker in FORBIDDEN_MARKERS if marker in text and marker not in allowed]


def scan_text(path: Path) -> str:
    text = read_text(path)
    if path == TODO:
        start = text.index("## Phase 23 Release Risk Register Checkpoint")
        end = text.index("\n## Review", start)
        return text[start:end]
    if path == CHECKLIST:
        start = text.index("## Phase 23: Release Risk Register")
        next_section = text.find("\n## ", start + 1)
        return text[start:] if next_section == -1 else text[start:next_section]
    return text


def verify_no_forbidden_markers(path: Path) -> None:
    hits = forbidden_hits(path, scan_text(path))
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
        HISTORY,
        REVIEW,
        BOUNDARY,
        HANDOFF,
        RISK,
        RELEASE_NOTES,
        QA,
        ADR,
        SPEC,
        PLAN,
        GENERATOR,
        VERIFIER_TEST,
        METADATA,
        METADATA_TEST,
        SETTINGS_PANEL,
        SETTINGS_PANEL_TEST,
        PHASE22_VERIFIER,
        PHASE21_VERIFIER,
        PHASE20_VERIFIER,
        PHASE19_VERIFIER,
        PHASE18_VERIFIER,
    ]:
        read_text(path)


def verify_root_script() -> None:
    package_json = json.loads(read_text(PACKAGE_JSON))
    actual = package_json.get("scripts", {}).get("verify:phase23-release-risk-register-gate")
    if actual != EXPECTED_SCRIPT:
        raise AssertionError("package.json must expose verify:phase23-release-risk-register-gate")


def load_json(path: Path) -> dict[str, Any]:
    value = json.loads(read_text(path))
    if not isinstance(value, dict):
        raise AssertionError(f"{path.relative_to(ROOT)} must be a JSON object")
    return value


def verify_risk_register() -> None:
    index = load_json(INDEX)
    history = load_json(HISTORY)
    review = load_json(REVIEW)
    boundary = load_json(BOUNDARY)
    handoff = load_json(HANDOFF)
    risk = load_json(RISK)
    if risk.get("schemaVersion") != "clawperch.release-risk-register.v1":
        raise AssertionError("Phase 23 risk register schemaVersion mismatch")
    if risk.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Phase 23 risk register generatedFrom mismatch")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
    ]:
        if risk.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Phase 23 risk register blockedScopes must match {label}")
        if risk.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Phase 23 risk register redaction flags must match {label}")
    if risk.get("items") != EXPECTED_RISK_ITEMS:
        raise AssertionError("Phase 23 risk register items drifted from the expected risk list")

    combined = json.dumps(risk, ensure_ascii=True, indent=2)
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in combined]
    if leaks:
        raise AssertionError(f"Phase 23 risk register contains forbidden marker(s): {', '.join(leaks)}")


def verify_metadata() -> None:
    text = read_text(METADATA)
    require_tokens(
        "Phase 23 generated metadata",
        text,
        [
            "ReleaseReadinessRiskItem",
            "riskSchemaVersion",
            "riskUpdatedAt",
            "riskCountLabel",
            "riskItems",
            "clawperch.release-risk-register.v1",
            "风险登记 6 项",
            "Fixture mode remains release default",
            "Export/archive behavior remains blocked",
            "pnpm verify:phase22-release-handoff-packet-gate",
        ],
    )
    leaks = [marker for marker in FORBIDDEN_MARKERS if marker in text]
    if leaks:
        raise AssertionError(f"Phase 23 generated metadata contains forbidden marker(s): {', '.join(leaks)}")


def verify_settings_panel() -> None:
    text = read_text(SETTINGS_PANEL)
    require_tokens(
        "SettingsPanel Phase 23 rendering",
        text,
        [
            'aria-label="发布就绪风险登记"',
            "发布风险登记",
            "releaseReadiness.riskCountLabel",
            "releaseReadiness.riskItems",
        ],
    )
    forbidden = [
        "导出风险登记",
        "运行风险门禁",
        "运行边界门禁",
        "运行核对门禁",
        "运行历史门禁",
        "运行安全门禁",
        "invoke(",
        "exec(",
        "readFile",
        "upload-artifact",
        "createObjectURL",
        "download=",
    ]
    hits = [token for token in forbidden if token in text]
    if hits:
        raise AssertionError(f"SettingsPanel risk register must stay inert: {', '.join(hits)}")

    test_text = read_text(SETTINGS_PANEL_TEST)
    require_tokens(
        "SettingsPanel Phase 23 test",
        test_text,
        [
            "发布风险登记",
            "风险登记 6 项",
            "Fixture mode remains release default",
            "Export/archive behavior remains blocked",
            "导出风险登记",
            "运行风险门禁",
        ],
    )


def verify_docs() -> None:
    readme = read_text(README)
    require_tokens(
        "README Phase 23 section",
        readme,
        [
            "### Phase 23 Release Risk Register",
            "pnpm verify:phase23-release-risk-register-gate",
            "static release risk register",
            "does not enable logs ingestion",
        ],
    )

    planning_combined = "\n".join(read_text(path) for path in [ADR, SPEC, PLAN, README])
    require_tokens("Phase 23 planning docs", planning_combined, EXPECTED_COMMANDS)
    require_tokens("Phase 23 planning docs", planning_combined, BLOCKED_SCOPE_TOKENS)
    require_tokens("Phase 23 planning docs", planning_combined, ["Release Risk Register", "Phase 23"])

    handoff_combined = "\n".join(read_text(path) for path in [TODO, CHECKLIST, NEXT_STARTUP])
    require_tokens("Phase 23 handoff docs", handoff_combined, ["Phase 23", PHASE23_PLANNING_CHECKPOINT])
    require_tokens("Phase 23 handoff docs", handoff_combined, ["pnpm verify:phase23-release-risk-register-gate"])
    require_tokens("Phase 23 handoff docs", handoff_combined, STARTUP_COMMANDS)
    require_tokens("Phase 23 handoff docs", handoff_combined, BLOCKED_SCOPE_TOKENS)

    for path in PHASE23_FORBIDDEN_SCAN_FILES:
        verify_no_forbidden_markers(path)


def verify_no_phase18_to_phase22_circularity() -> None:
    for label, path in [
        ("Phase 18", PHASE18_VERIFIER),
        ("Phase 19", PHASE19_VERIFIER),
        ("Phase 20", PHASE20_VERIFIER),
        ("Phase 21", PHASE21_VERIFIER),
        ("Phase 22", PHASE22_VERIFIER),
    ]:
        text = read_text(path)
        forbidden = ["verify:phase23-release-risk-register-gate", "phase23-release", "include-risk"]
        hits = [token for token in forbidden if token in text]
        if hits:
            raise AssertionError(f"{label} verifier must not depend on Phase 23: {', '.join(hits)}")


def verify_phase22_generator_independence() -> None:
    backup = RISK.with_suffix(".json.phase23-verifier-backup")
    RISK.rename(backup)
    try:
        run(
            [
                "python3",
                "scripts/generate_phase18_release_readiness_metadata.py",
                "--include-history",
                "--include-review",
                "--include-boundary",
                "--include-handoff",
                "--check",
            ]
        )
    finally:
        backup.rename(RISK)


def main() -> int:
    verify_required_files()
    verify_root_script()
    verify_risk_register()
    verify_metadata()
    verify_settings_panel()
    verify_docs()
    verify_no_phase18_to_phase22_circularity()
    verify_phase22_generator_independence()
    run(
        [
            "python3",
            "scripts/generate_phase18_release_readiness_metadata.py",
            "--include-history",
            "--include-review",
            "--include-boundary",
            "--include-handoff",
            "--include-risk",
            "--check",
        ]
    )
    run(["pnpm", "--filter", "@clawperch/desktop", "test", "--", "--run", "releaseReadiness", "SettingsPanel"])
    run(["pnpm", "verify:phase22-release-handoff-packet-gate"])
    run(["git", "diff", "--check"])
    print("Phase 23 release risk register verification passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
