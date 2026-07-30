#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "docs" / "release" / "clawperch-v5-safety-gate-index.json"
HISTORY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-history.json"
REVIEW = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-review.json"
BOUNDARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-boundary-matrix.json"
HANDOFF = ROOT / "docs" / "release" / "clawperch-v5-release-handoff-packet.json"
RISK = ROOT / "docs" / "release" / "clawperch-v5-release-risk-register.json"
DECISION = ROOT / "docs" / "release" / "clawperch-v5-release-decision-summary.json"
RUNBOOK = ROOT / "docs" / "release" / "clawperch-v5-release-operator-runbook.json"
TROUBLESHOOTING = ROOT / "docs" / "release" / "clawperch-v5-release-troubleshooting-index.json"
GLOSSARY = ROOT / "docs" / "release" / "clawperch-v5-release-readiness-glossary.json"
EVIDENCE_CATALOG = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-catalog.json"
COVERAGE_MATRIX = ROOT / "docs" / "release" / "clawperch-v5-release-evidence-coverage-matrix.json"
ACCEPTANCE_CHECKLIST = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-acceptance-checklist.json"
)
EVIDENCE_REVIEW_SEQUENCE = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-review-sequence.json"
)
EVIDENCE_ESCALATION_MATRIX = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-escalation-matrix.json"
)
EVIDENCE_DRILL_SCRIPT = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-drill-script.json"
)
EVIDENCE_GATE_DEPENDENCY_MAP = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-dependency-map.json"
)
EVIDENCE_GATE_FAILURE_TRIAGE = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-failure-triage.json"
)
EVIDENCE_GATE_REVIEWER_FAQ = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-gate-reviewer-faq.json"
)
EVIDENCE_GLOSSARY_CROSSWALK = (
    ROOT / "docs" / "release" / "clawperch-v5-release-evidence-glossary-crosswalk.json"
)
OUTPUT = ROOT / "apps" / "desktop" / "src" / "features" / "settings" / "releaseReadiness.ts"

GENERATED_BY = "scripts/generate_phase18_release_readiness_metadata.py"
SYNC_MODE_LABEL = "静态同步版本 clawperch.release-readiness.generated.v1"
HISTORY_SCHEMA_VERSION = "clawperch.release-readiness-history.v1"
REVIEW_SCHEMA_VERSION = "clawperch.release-readiness-review.v1"
BOUNDARY_SCHEMA_VERSION = "clawperch.release-readiness-boundary-matrix.v1"
HANDOFF_SCHEMA_VERSION = "clawperch.release-handoff-packet.v1"
RISK_SCHEMA_VERSION = "clawperch.release-risk-register.v1"
DECISION_SCHEMA_VERSION = "clawperch.release-decision-summary.v1"
RUNBOOK_SCHEMA_VERSION = "clawperch.release-operator-runbook.v1"
TROUBLESHOOTING_SCHEMA_VERSION = "clawperch.release-troubleshooting-index.v1"
GLOSSARY_SCHEMA_VERSION = "clawperch.release-readiness-glossary.v1"
EVIDENCE_CATALOG_SCHEMA_VERSION = "clawperch.release-evidence-catalog.v1"
COVERAGE_MATRIX_SCHEMA_VERSION = "clawperch.release-evidence-coverage-matrix.v1"
ACCEPTANCE_CHECKLIST_SCHEMA_VERSION = "clawperch.release-evidence-acceptance-checklist.v1"
EVIDENCE_REVIEW_SEQUENCE_SCHEMA_VERSION = "clawperch.release-evidence-review-sequence.v1"
EVIDENCE_ESCALATION_MATRIX_SCHEMA_VERSION = "clawperch.release-evidence-escalation-matrix.v1"
EVIDENCE_DRILL_SCRIPT_SCHEMA_VERSION = "clawperch.release-evidence-drill-script.v1"
EVIDENCE_GATE_DEPENDENCY_MAP_SCHEMA_VERSION = "clawperch.release-evidence-gate-dependency-map.v1"
EVIDENCE_GATE_FAILURE_TRIAGE_SCHEMA_VERSION = "clawperch.release-evidence-gate-failure-triage.v1"
EVIDENCE_GATE_REVIEWER_FAQ_SCHEMA_VERSION = "clawperch.release-evidence-gate-reviewer-faq.v1"
EVIDENCE_GLOSSARY_CROSSWALK_SCHEMA_VERSION = "clawperch.release-evidence-glossary-crosswalk.v1"

GATE_LABELS = {
    "phase16-safety-index": "Phase 16 / Safety gate index",
    "phase15-safety-handoff": "Phase 15 / Safety handoff freshness",
    "phase14-safety-chain": "Phase 14 / Safety evidence chain",
    "phase13-ci-safety-refresh": "Phase 13 / CI safety refresh",
    "phase12-safety-manifest": "Phase 12 / Safety manifest",
    "phase11-age-retention": "Phase 11 / Age retention",
    "phase10-ci-gate": "Phase 10 / CI gate",
    "phase9-diagnostics": "Phase 9 / Diagnostic retention",
    "phase8-release": "Phase 8 / Read-only real-source",
}

BLOCKED_SCOPE_LABELS = {
    "logsIngestion": "logs ingestion 阻止",
    "localGuardedMutations": "local-guarded mutations 阻止",
    "dangerousCommands": "dangerous commands 阻止",
    "broadScannerAccess": "broad scanner access 阻止",
    "newRetentionBehavior": "new retention behavior 阻止",
    "rawProviderPayloadPersistence": "raw provider payload persistence 阻止",
    "rawCommandOutputRetention": "raw command output retention 阻止",
    "ciArtifactUpload": "CI artifact upload 阻止",
}

REDACTION_LABELS = {
    "rawCommandOutputRetained": "raw command output 未保留",
    "rawProviderPayloadRetained": "raw provider payload 未保留",
    "localPathsRetained": "local paths 未保留",
    "promptsRetained": "prompts 未保留",
    "logsRetained": "logs 未保留",
    "adapterStdoutStderrRetained": "adapter stdout/stderr 未保留",
    "scannerFileContentsRetained": "scanner file contents 未保留",
}

EXPECTED_HISTORY_PHASES = list(range(18, 7, -1))
EXPECTED_HISTORY_COMMANDS = [
    "pnpm verify:phase18-release-readiness-sync-gate",
    "pnpm verify:phase17-release-readiness-gate",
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

EXPECTED_REVIEW_IDS = [
    "current-gate-chain",
    "metadata-sync",
    "history-snapshot",
    "blocked-scope-review",
    "handoff-freshness",
]
EXPECTED_REVIEW_COMMANDS = [
    "pnpm verify:phase19-release-readiness-history-gate",
    "pnpm verify:phase18-release-readiness-sync-gate",
    "pnpm verify:phase19-release-readiness-history-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase15-safety-handoff-gate",
]

EXPECTED_BOUNDARY_IDS = [
    "fixture-determinism",
    "local-scanner-boundary",
    "command-broker-boundary",
    "raw-payload-boundary",
    "release-metadata-boundary",
    "ci-artifact-boundary",
]
EXPECTED_BOUNDARY_COMMANDS = [
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:sensitive",
    "pnpm verify:phase20-release-readiness-review-gate",
    "pnpm verify:phase13-ci-safety-refresh-gate",
]

EXPECTED_HANDOFF_IDS = [
    "release-notes",
    "manual-qa-checklist",
    "safety-gate-index",
    "release-history",
    "release-review-checklist",
    "boundary-matrix",
    "startup-handoff",
]
EXPECTED_HANDOFF_PATHS = [
    "docs/release/clawperch-v5-mvp-release-notes.md",
    "docs/release/clawperch-v5-mvp-qa.md",
    "docs/release/clawperch-v5-safety-gate-index.json",
    "docs/release/clawperch-v5-release-readiness-history.json",
    "docs/release/clawperch-v5-release-readiness-review.json",
    "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
    "tasks/next-startup-prompt.md",
]
EXPECTED_HANDOFF_COMMANDS = [
    "pnpm verify:v5-release",
    "pnpm verify:v5-release",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase19-release-readiness-history-gate",
    "pnpm verify:phase20-release-readiness-review-gate",
    "pnpm verify:phase21-release-boundary-matrix-gate",
    "pnpm verify:phase15-safety-handoff-gate",
]

EXPECTED_RISK_IDS = [
    "fixture-mode-release-default",
    "local-scanner-scope",
    "command-boundary",
    "raw-payload-boundary",
    "release-metadata-drift",
    "export-artifact-boundary",
]
EXPECTED_RISK_COMMANDS = [
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:sensitive",
    "pnpm verify:phase22-release-handoff-packet-gate",
    "pnpm verify:phase22-release-handoff-packet-gate",
]
EXPECTED_RISK_SEVERITIES = ["medium", "high", "high", "high", "medium", "medium"]

EXPECTED_DECISION_IDS = [
    "gate-chain-green",
    "risk-register-reviewed",
    "handoff-artifacts-ready",
    "blocked-scopes-unchanged",
    "manual-qa-bounded",
]
EXPECTED_DECISION_COMMANDS = [
    "pnpm verify:phase23-release-risk-register-gate",
    "pnpm verify:phase23-release-risk-register-gate",
    "pnpm verify:phase22-release-handoff-packet-gate",
    "pnpm verify:phase21-release-boundary-matrix-gate",
    "pnpm verify:v5-release",
]
EXPECTED_DECISION_STATUSES = ["ready", "ready", "ready", "bounded", "bounded"]
EXPECTED_RUNBOOK_IDS = [
    "confirm-startup-state",
    "review-decision-summary",
    "review-risk-register",
    "review-handoff-packet",
    "run-release-candidate-gate",
    "confirm-sensitive-boundary",
]
EXPECTED_RUNBOOK_COMMANDS = [
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:phase24-release-decision-summary-gate",
    "pnpm verify:phase23-release-risk-register-gate",
    "pnpm verify:phase22-release-handoff-packet-gate",
    "pnpm verify:v5-release",
    "pnpm verify:sensitive",
]
EXPECTED_TROUBLESHOOTING_IDS = [
    "gate-chain-failure",
    "metadata-drift-failure",
    "sensitive-boundary-failure",
    "handoff-freshness-failure",
    "release-candidate-smoke-failure",
    "operator-sequence-gap",
]
EXPECTED_TROUBLESHOOTING_COMMANDS = [
    "pnpm verify:phase25-release-operator-runbook-gate",
    "pnpm verify:phase25-release-operator-runbook-gate",
    "pnpm verify:sensitive",
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:v5-release",
    "pnpm verify:phase25-release-operator-runbook-gate",
]
EXPECTED_GLOSSARY_IDS = [
    "fixture-mode",
    "local-readonly-provider",
    "local-scanner-allowlist",
    "command-broker-dangerous-block",
    "raw-payload-redaction",
    "static-release-metadata",
    "handoff-freshness",
]
EXPECTED_GLOSSARY_COMMANDS = [
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase8-release-gate",
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:sensitive",
    "pnpm verify:phase26-release-troubleshooting-index-gate",
    "pnpm verify:phase15-safety-handoff-gate",
]
EXPECTED_EVIDENCE_CATALOG_IDS = [
    "gate-chain-evidence",
    "static-metadata-evidence",
    "handoff-evidence",
    "release-candidate-evidence",
    "sensitive-boundary-evidence",
    "troubleshooting-evidence",
]
EXPECTED_EVIDENCE_CATALOG_COMMANDS = [
    "pnpm verify:phase16-safety-index-gate",
    "pnpm verify:phase27-release-readiness-glossary-gate",
    "pnpm verify:phase15-safety-handoff-gate",
    "pnpm verify:v5-release",
    "pnpm verify:sensitive",
    "pnpm verify:phase26-release-troubleshooting-index-gate",
]
EXPECTED_EVIDENCE_CATALOG_PATHS = [
    "docs/release/clawperch-v5-safety-gate-index.json",
    "apps/desktop/src/features/settings/releaseReadiness.ts",
    "tasks/next-startup-prompt.md",
    "docs/release/clawperch-v5-mvp-qa.md",
    "scripts/verify_sensitive_markers.py",
    "docs/release/clawperch-v5-release-troubleshooting-index.json",
]
EXPECTED_COVERAGE_MATRIX_IDS = [
    "runtime-boundary-coverage",
    "scanner-boundary-coverage",
    "command-boundary-coverage",
    "privacy-redaction-coverage",
    "artifact-boundary-coverage",
    "handoff-coverage",
]
EXPECTED_COVERAGE_MATRIX_COMMANDS = [
    ["pnpm verify:phase8-release-gate", "pnpm verify:phase16-safety-index-gate"],
    ["pnpm verify:phase8-release-gate", "pnpm verify:sensitive"],
    [
        "pnpm verify:phase16-safety-index-gate",
        "pnpm verify:phase26-release-troubleshooting-index-gate",
    ],
    ["pnpm verify:sensitive", "pnpm verify:phase28-release-evidence-catalog-gate"],
    ["pnpm verify:phase22-release-handoff-packet-gate", "pnpm verify:v5-release"],
    [
        "pnpm verify:phase15-safety-handoff-gate",
        "pnpm verify:phase26-release-troubleshooting-index-gate",
    ],
]
EXPECTED_COVERAGE_MATRIX_EVIDENCE_IDS = [
    ["gate-chain-evidence", "static-metadata-evidence"],
    ["gate-chain-evidence", "sensitive-boundary-evidence"],
    ["gate-chain-evidence", "troubleshooting-evidence"],
    ["sensitive-boundary-evidence", "static-metadata-evidence"],
    ["handoff-evidence", "release-candidate-evidence"],
    ["handoff-evidence", "troubleshooting-evidence"],
]
EXPECTED_ACCEPTANCE_CHECKLIST_IDS = [
    "runtime-evidence-acceptance",
    "scanner-evidence-acceptance",
    "command-evidence-acceptance",
    "privacy-evidence-acceptance",
    "artifact-evidence-acceptance",
    "handoff-evidence-acceptance",
]
EXPECTED_ACCEPTANCE_CHECKLIST_COVERAGE_IDS = [
    "runtime-boundary-coverage",
    "scanner-boundary-coverage",
    "command-boundary-coverage",
    "privacy-redaction-coverage",
    "artifact-boundary-coverage",
    "handoff-coverage",
]
EXPECTED_ACCEPTANCE_CHECKLIST_COMMANDS = [
    [
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        "pnpm verify:phase8-release-gate",
    ],
    [
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        "pnpm verify:sensitive",
        "pnpm verify:phase29-release-evidence-coverage-matrix-gate",
    ],
    [
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_REVIEW_SEQUENCE_IDS = [
    "runtime-evidence-review",
    "scanner-evidence-review",
    "command-evidence-review",
    "privacy-evidence-review",
    "artifact-evidence-review",
    "handoff-evidence-review",
]
EXPECTED_REVIEW_SEQUENCE_ACCEPTANCE_IDS = EXPECTED_ACCEPTANCE_CHECKLIST_IDS
EXPECTED_REVIEW_SEQUENCE_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_REVIEW_SEQUENCE_COMMANDS = [
    [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
    ],
    [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:sensitive",
        "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
    ],
    [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_ESCALATION_MATRIX_IDS = [
    "runtime-evidence-escalation",
    "scanner-evidence-escalation",
    "command-evidence-escalation",
    "privacy-evidence-escalation",
    "artifact-evidence-escalation",
    "handoff-evidence-escalation",
]
EXPECTED_ESCALATION_MATRIX_REVIEW_IDS = EXPECTED_REVIEW_SEQUENCE_IDS
EXPECTED_ESCALATION_MATRIX_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_ESCALATION_MATRIX_COMMANDS = [
    [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
    ],
    [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:sensitive",
        "pnpm verify:phase31-release-evidence-review-sequence-gate",
    ],
    [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_DRILL_SCRIPT_IDS = [
    "runtime-evidence-drill",
    "scanner-evidence-drill",
    "command-evidence-drill",
    "privacy-evidence-drill",
    "artifact-evidence-drill",
    "handoff-evidence-drill",
]
EXPECTED_DRILL_SCRIPT_ESCALATION_IDS = EXPECTED_ESCALATION_MATRIX_IDS
EXPECTED_DRILL_SCRIPT_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_DRILL_SCRIPT_COMMANDS = [
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:sensitive",
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_GATE_DEPENDENCY_IDS = [
    "runtime-gate-dependency",
    "scanner-gate-dependency",
    "command-gate-dependency",
    "privacy-gate-dependency",
    "artifact-gate-dependency",
    "handoff-gate-dependency",
]
EXPECTED_GATE_DEPENDENCY_DRILL_IDS = EXPECTED_DRILL_SCRIPT_IDS
EXPECTED_GATE_DEPENDENCY_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_GATE_DEPENDENCY_PRIMARY_COMMANDS = [
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
    "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
]
EXPECTED_GATE_DEPENDENCY_UPSTREAM_COMMANDS = [
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
        "pnpm verify:phase8-release-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:sensitive",
        "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase33-release-evidence-drill-script-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_GATE_FAILURE_TRIAGE_IDS = [
    "runtime-gate-triage",
    "scanner-gate-triage",
    "command-gate-triage",
    "privacy-gate-triage",
    "artifact-gate-triage",
    "handoff-gate-triage",
]
EXPECTED_GATE_FAILURE_TRIAGE_DEPENDENCY_IDS = EXPECTED_GATE_DEPENDENCY_IDS
EXPECTED_GATE_FAILURE_TRIAGE_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_GATE_FAILURE_TRIAGE_COMMANDS = [
    [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "pnpm verify:phase8-release-gate",
    ],
    [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_GATE_REVIEWER_FAQ_IDS = [
    "runtime-gate-reviewer-faq",
    "scanner-gate-reviewer-faq",
    "command-gate-reviewer-faq",
    "privacy-gate-reviewer-faq",
    "artifact-gate-reviewer-faq",
    "handoff-gate-reviewer-faq",
]
EXPECTED_GATE_REVIEWER_FAQ_TRIAGE_IDS = EXPECTED_GATE_FAILURE_TRIAGE_IDS
EXPECTED_GATE_REVIEWER_FAQ_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_GATE_REVIEWER_FAQ_COMMANDS = [
    [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase8-release-gate",
    ],
    [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase8-release-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase22-release-handoff-packet-gate",
    ],
    [
        "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
        "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]
EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_IDS = [
    "runtime-term-crosswalk",
    "scanner-term-crosswalk",
    "command-term-crosswalk",
    "privacy-term-crosswalk",
    "metadata-term-crosswalk",
    "handoff-term-crosswalk",
]
EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_GLOSSARY_IDS = [
    "fixture-mode",
    "local-scanner-allowlist",
    "command-broker-dangerous-block",
    "raw-payload-redaction",
    "static-release-metadata",
    "handoff-freshness",
]
EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_EVIDENCE_IDS = [
    "gate-chain-evidence",
    "sensitive-boundary-evidence",
    "troubleshooting-evidence",
    "sensitive-boundary-evidence",
    "static-metadata-evidence",
    "handoff-evidence",
]
EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_ORDERS = [1, 2, 3, 4, 5, 6]
EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_COMMANDS = [
    [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate",
    ],
    [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate",
        "pnpm verify:phase16-safety-index-gate",
    ],
    [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate",
        "pnpm verify:sensitive",
    ],
    [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate",
        "pnpm verify:phase18-release-readiness-sync-gate",
    ],
    [
        "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
        "pnpm verify:phase28-release-evidence-catalog-gate",
        "pnpm verify:phase15-safety-handoff-gate",
    ],
]


def js(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def read_index() -> dict[str, Any]:
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    if not isinstance(index, dict):
        raise AssertionError("Safety gate index must be a JSON object")
    if index.get("schemaVersion") != "clawperch.safety-gate-index.v1":
        raise AssertionError("Safety gate index schema version mismatch")
    if not isinstance(index.get("updatedAt"), str):
        raise AssertionError("Safety gate index must include updatedAt")
    return index


def read_history(index: dict[str, Any]) -> dict[str, Any]:
    history = json.loads(HISTORY.read_text(encoding="utf-8"))
    if not isinstance(history, dict):
        raise AssertionError("Release-readiness history must be a JSON object")
    if history.get("schemaVersion") != HISTORY_SCHEMA_VERSION:
        raise AssertionError("Release-readiness history schema version mismatch")
    if history.get("generatedFrom") != "docs/release/clawperch-v5-safety-gate-index.json":
        raise AssertionError("Release-readiness history generatedFrom mismatch")
    if not isinstance(history.get("updatedAt"), str):
        raise AssertionError("Release-readiness history must include updatedAt")
    if history.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Release-readiness history blocked scopes must match safety index")
    if history.get("redaction") != index.get("redaction"):
        raise AssertionError("Release-readiness history redaction flags must match safety index")

    entries = history.get("entries")
    if not isinstance(entries, list):
        raise AssertionError("Release-readiness history entries must be a list")
    phases = [entry.get("phase") for entry in entries if isinstance(entry, dict)]
    commands = [entry.get("gateCommand") for entry in entries if isinstance(entry, dict)]
    if phases != EXPECTED_HISTORY_PHASES:
        raise AssertionError(f"Release-readiness history phase order mismatch: {phases}")
    if commands != EXPECTED_HISTORY_COMMANDS:
        raise AssertionError(f"Release-readiness history gate command mismatch: {commands}")
    for entry in entries:
        if not isinstance(entry, dict):
            raise AssertionError("Release-readiness history entries must be objects")
        for key in ["phase", "label", "category", "checkpoint", "gateCommand", "status"]:
            if key not in entry:
                raise AssertionError(f"Release-readiness history entry missing {key}")
        if entry.get("status") != "complete":
            raise AssertionError("Release-readiness history entries must be complete")
        gate_command = entry.get("gateCommand")
        if not isinstance(gate_command, str) or not gate_command.startswith("pnpm verify:"):
            raise AssertionError("Release-readiness history gate commands must be pnpm verify labels")
    return history


def read_review(index: dict[str, Any], history: dict[str, Any]) -> dict[str, Any]:
    review = json.loads(REVIEW.read_text(encoding="utf-8"))
    if not isinstance(review, dict):
        raise AssertionError("Release-readiness review checklist must be a JSON object")
    if review.get("schemaVersion") != REVIEW_SCHEMA_VERSION:
        raise AssertionError("Release-readiness review schema version mismatch")
    if review.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
    ]:
        raise AssertionError("Release-readiness review generatedFrom mismatch")
    if not isinstance(review.get("updatedAt"), str):
        raise AssertionError("Release-readiness review must include updatedAt")
    if review.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Release-readiness review blocked scopes must match safety index")
    if review.get("blockedScopes") != history.get("blockedScopes"):
        raise AssertionError("Release-readiness review blocked scopes must match history")
    if review.get("redaction") != index.get("redaction"):
        raise AssertionError("Release-readiness review redaction flags must match safety index")
    if review.get("redaction") != history.get("redaction"):
        raise AssertionError("Release-readiness review redaction flags must match history")

    items = review.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release-readiness review items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_REVIEW_IDS:
        raise AssertionError(f"Release-readiness review item order mismatch: {ids}")
    if commands != EXPECTED_REVIEW_COMMANDS:
        raise AssertionError(f"Release-readiness review command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release-readiness review items must be objects")
        for key in ["id", "label", "category", "evidenceCommand", "requiredStatus"]:
            if key not in item:
                raise AssertionError(f"Release-readiness review item missing {key}")
        if item.get("requiredStatus") != "passed":
            raise AssertionError("Release-readiness review items must require passed status")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release-readiness review evidence commands must be pnpm verify labels")
    return review


def read_boundary(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
) -> dict[str, Any]:
    boundary = json.loads(BOUNDARY.read_text(encoding="utf-8"))
    if not isinstance(boundary, dict):
        raise AssertionError("Release-readiness boundary matrix must be a JSON object")
    if boundary.get("schemaVersion") != BOUNDARY_SCHEMA_VERSION:
        raise AssertionError("Release-readiness boundary matrix schema version mismatch")
    if boundary.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
    ]:
        raise AssertionError("Release-readiness boundary matrix generatedFrom mismatch")
    if not isinstance(boundary.get("updatedAt"), str):
        raise AssertionError("Release-readiness boundary matrix must include updatedAt")
    if boundary.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Release-readiness boundary matrix blocked scopes must match safety index")
    if boundary.get("blockedScopes") != history.get("blockedScopes"):
        raise AssertionError("Release-readiness boundary matrix blocked scopes must match history")
    if boundary.get("blockedScopes") != review.get("blockedScopes"):
        raise AssertionError("Release-readiness boundary matrix blocked scopes must match review")
    if boundary.get("redaction") != index.get("redaction"):
        raise AssertionError("Release-readiness boundary matrix redaction flags must match safety index")
    if boundary.get("redaction") != history.get("redaction"):
        raise AssertionError("Release-readiness boundary matrix redaction flags must match history")
    if boundary.get("redaction") != review.get("redaction"):
        raise AssertionError("Release-readiness boundary matrix redaction flags must match review")

    items = boundary.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release-readiness boundary matrix items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_BOUNDARY_IDS:
        raise AssertionError(f"Release-readiness boundary matrix item order mismatch: {ids}")
    if commands != EXPECTED_BOUNDARY_COMMANDS:
        raise AssertionError(f"Release-readiness boundary matrix command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release-readiness boundary matrix items must be objects")
        for key in ["id", "label", "allowedState", "blockedState", "evidenceCommand"]:
            if key not in item:
                raise AssertionError(f"Release-readiness boundary matrix item missing {key}")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release-readiness boundary matrix evidence commands must be pnpm verify labels")
    return boundary


def read_handoff(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
) -> dict[str, Any]:
    handoff = json.loads(HANDOFF.read_text(encoding="utf-8"))
    if not isinstance(handoff, dict):
        raise AssertionError("Release handoff packet must be a JSON object")
    if handoff.get("schemaVersion") != HANDOFF_SCHEMA_VERSION:
        raise AssertionError("Release handoff packet schema version mismatch")
    if handoff.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
        "tasks/next-startup-prompt.md",
    ]:
        raise AssertionError("Release handoff packet generatedFrom mismatch")
    if not isinstance(handoff.get("updatedAt"), str):
        raise AssertionError("Release handoff packet must include updatedAt")
    if handoff.get("blockedScopes") != index.get("blockedScopes"):
        raise AssertionError("Release handoff packet blocked scopes must match safety index")
    if handoff.get("blockedScopes") != history.get("blockedScopes"):
        raise AssertionError("Release handoff packet blocked scopes must match history")
    if handoff.get("blockedScopes") != review.get("blockedScopes"):
        raise AssertionError("Release handoff packet blocked scopes must match review")
    if handoff.get("blockedScopes") != boundary.get("blockedScopes"):
        raise AssertionError("Release handoff packet blocked scopes must match boundary matrix")
    if handoff.get("redaction") != index.get("redaction"):
        raise AssertionError("Release handoff packet redaction flags must match safety index")
    if handoff.get("redaction") != history.get("redaction"):
        raise AssertionError("Release handoff packet redaction flags must match history")
    if handoff.get("redaction") != review.get("redaction"):
        raise AssertionError("Release handoff packet redaction flags must match review")
    if handoff.get("redaction") != boundary.get("redaction"):
        raise AssertionError("Release handoff packet redaction flags must match boundary matrix")

    items = handoff.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release handoff packet items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    paths = [item.get("artifactPath") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_HANDOFF_IDS:
        raise AssertionError(f"Release handoff packet item order mismatch: {ids}")
    if paths != EXPECTED_HANDOFF_PATHS:
        raise AssertionError(f"Release handoff packet artifact path mismatch: {paths}")
    if commands != EXPECTED_HANDOFF_COMMANDS:
        raise AssertionError(f"Release handoff packet command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release handoff packet items must be objects")
        for key in ["id", "label", "artifactPath", "evidenceCommand", "reviewFocus"]:
            if key not in item:
                raise AssertionError(f"Release handoff packet item missing {key}")
        artifact_path = item.get("artifactPath")
        if not isinstance(artifact_path, str) or artifact_path.startswith("/"):
            raise AssertionError("Release handoff packet artifact paths must be repository-relative")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release handoff packet evidence commands must be pnpm verify labels")
    return handoff


def read_risk(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
    handoff: dict[str, Any],
) -> dict[str, Any]:
    risk = json.loads(RISK.read_text(encoding="utf-8"))
    if not isinstance(risk, dict):
        raise AssertionError("Release risk register must be a JSON object")
    if risk.get("schemaVersion") != RISK_SCHEMA_VERSION:
        raise AssertionError("Release risk register schema version mismatch")
    if risk.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Release risk register generatedFrom mismatch")
    if not isinstance(risk.get("updatedAt"), str):
        raise AssertionError("Release risk register must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
    ]:
        if risk.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release risk register blocked scopes must match {label}")
        if risk.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release risk register redaction flags must match {label}")

    items = risk.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release risk register items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    severities = [item.get("severity") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_RISK_IDS:
        raise AssertionError(f"Release risk register item order mismatch: {ids}")
    if commands != EXPECTED_RISK_COMMANDS:
        raise AssertionError(f"Release risk register command mismatch: {commands}")
    if severities != EXPECTED_RISK_SEVERITIES:
        raise AssertionError(f"Release risk register severity mismatch: {severities}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release risk register items must be objects")
        for key in [
            "id",
            "label",
            "category",
            "severity",
            "riskStatement",
            "mitigation",
            "evidenceCommand",
        ]:
            if key not in item:
                raise AssertionError(f"Release risk register item missing {key}")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release risk register evidence commands must be pnpm verify labels")
    return risk


def read_decision(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
    handoff: dict[str, Any],
    risk: dict[str, Any],
) -> dict[str, Any]:
    decision = json.loads(DECISION.read_text(encoding="utf-8"))
    if not isinstance(decision, dict):
        raise AssertionError("Release decision summary must be a JSON object")
    if decision.get("schemaVersion") != DECISION_SCHEMA_VERSION:
        raise AssertionError("Release decision summary schema version mismatch")
    if decision.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Release decision summary generatedFrom mismatch")
    if not isinstance(decision.get("updatedAt"), str):
        raise AssertionError("Release decision summary must include updatedAt")
    if decision.get("decision") != "release-candidate-ready-for-review":
        raise AssertionError("Release decision summary decision mismatch")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
        ("risk register", risk),
    ]:
        if decision.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release decision summary blocked scopes must match {label}")
        if decision.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release decision summary redaction flags must match {label}")

    items = decision.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release decision summary items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    statuses = [item.get("status") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_DECISION_IDS:
        raise AssertionError(f"Release decision summary item order mismatch: {ids}")
    if commands != EXPECTED_DECISION_COMMANDS:
        raise AssertionError(f"Release decision summary command mismatch: {commands}")
    if statuses != EXPECTED_DECISION_STATUSES:
        raise AssertionError(f"Release decision summary status mismatch: {statuses}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release decision summary items must be objects")
        for key in ["id", "label", "status", "rationale", "evidenceCommand"]:
            if key not in item:
                raise AssertionError(f"Release decision summary item missing {key}")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release decision summary evidence commands must be pnpm verify labels")
    return decision


def read_runbook(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
    handoff: dict[str, Any],
    risk: dict[str, Any],
    decision: dict[str, Any],
) -> dict[str, Any]:
    runbook = json.loads(RUNBOOK.read_text(encoding="utf-8"))
    if not isinstance(runbook, dict):
        raise AssertionError("Release operator runbook must be a JSON object")
    if runbook.get("schemaVersion") != RUNBOOK_SCHEMA_VERSION:
        raise AssertionError("Release operator runbook schema version mismatch")
    if runbook.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Release operator runbook generatedFrom mismatch")
    if not isinstance(runbook.get("updatedAt"), str):
        raise AssertionError("Release operator runbook must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
        ("risk register", risk),
        ("decision summary", decision),
    ]:
        if runbook.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release operator runbook blocked scopes must match {label}")
        if runbook.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release operator runbook redaction flags must match {label}")

    items = runbook.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release operator runbook items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_RUNBOOK_IDS:
        raise AssertionError(f"Release operator runbook item order mismatch: {ids}")
    if commands != EXPECTED_RUNBOOK_COMMANDS:
        raise AssertionError(f"Release operator runbook command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release operator runbook items must be objects")
        for key in ["id", "label", "operatorAction", "expectedResult", "evidenceCommand"]:
            if key not in item:
                raise AssertionError(f"Release operator runbook item missing {key}")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release operator runbook evidence commands must be pnpm verify labels")
    return runbook


def read_troubleshooting(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
    handoff: dict[str, Any],
    risk: dict[str, Any],
    decision: dict[str, Any],
    runbook: dict[str, Any],
) -> dict[str, Any]:
    troubleshooting = json.loads(TROUBLESHOOTING.read_text(encoding="utf-8"))
    if not isinstance(troubleshooting, dict):
        raise AssertionError("Release troubleshooting index must be a JSON object")
    if troubleshooting.get("schemaVersion") != TROUBLESHOOTING_SCHEMA_VERSION:
        raise AssertionError("Release troubleshooting index schema version mismatch")
    if troubleshooting.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-release-operator-runbook.json",
        "docs/release/clawperch-v5-mvp-release-notes.md",
        "docs/release/clawperch-v5-mvp-qa.md",
    ]:
        raise AssertionError("Release troubleshooting index generatedFrom mismatch")
    if not isinstance(troubleshooting.get("updatedAt"), str):
        raise AssertionError("Release troubleshooting index must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
        ("risk register", risk),
        ("decision summary", decision),
        ("operator runbook", runbook),
    ]:
        if troubleshooting.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release troubleshooting index blocked scopes must match {label}")
        if troubleshooting.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release troubleshooting index redaction flags must match {label}")

    items = troubleshooting.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release troubleshooting index items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_TROUBLESHOOTING_IDS:
        raise AssertionError(f"Release troubleshooting index item order mismatch: {ids}")
    if commands != EXPECTED_TROUBLESHOOTING_COMMANDS:
        raise AssertionError(f"Release troubleshooting index command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release troubleshooting index items must be objects")
        for key in ["id", "label", "symptom", "safeCheck", "recoveryHint", "evidenceCommand"]:
            if key not in item:
                raise AssertionError(f"Release troubleshooting index item missing {key}")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release troubleshooting index evidence commands must be pnpm verify labels")
    return troubleshooting


def read_glossary(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
    handoff: dict[str, Any],
    risk: dict[str, Any],
    decision: dict[str, Any],
    runbook: dict[str, Any],
    troubleshooting: dict[str, Any],
) -> dict[str, Any]:
    glossary = json.loads(GLOSSARY.read_text(encoding="utf-8"))
    if not isinstance(glossary, dict):
        raise AssertionError("Release readiness glossary must be a JSON object")
    if glossary.get("schemaVersion") != GLOSSARY_SCHEMA_VERSION:
        raise AssertionError("Release readiness glossary schema version mismatch")
    if glossary.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-release-operator-runbook.json",
        "docs/release/clawperch-v5-release-troubleshooting-index.json",
    ]:
        raise AssertionError("Release readiness glossary generatedFrom mismatch")
    if not isinstance(glossary.get("updatedAt"), str):
        raise AssertionError("Release readiness glossary must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
        ("risk register", risk),
        ("decision summary", decision),
        ("operator runbook", runbook),
        ("troubleshooting index", troubleshooting),
    ]:
        if glossary.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release readiness glossary blocked scopes must match {label}")
        if glossary.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release readiness glossary redaction flags must match {label}")

    items = glossary.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release readiness glossary items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_GLOSSARY_IDS:
        raise AssertionError(f"Release readiness glossary item order mismatch: {ids}")
    if commands != EXPECTED_GLOSSARY_COMMANDS:
        raise AssertionError(f"Release readiness glossary command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release readiness glossary items must be objects")
        for key in ["id", "term", "meaning", "safeUse", "evidenceCommand"]:
            if key not in item:
                raise AssertionError(f"Release readiness glossary item missing {key}")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release readiness glossary evidence commands must be pnpm verify labels")
    return glossary


def read_evidence_catalog(
    index: dict[str, Any],
    history: dict[str, Any],
    review: dict[str, Any],
    boundary: dict[str, Any],
    handoff: dict[str, Any],
    risk: dict[str, Any],
    decision: dict[str, Any],
    runbook: dict[str, Any],
    troubleshooting: dict[str, Any],
    glossary: dict[str, Any],
) -> dict[str, Any]:
    evidence_catalog = json.loads(EVIDENCE_CATALOG.read_text(encoding="utf-8"))
    if not isinstance(evidence_catalog, dict):
        raise AssertionError("Release evidence catalog must be a JSON object")
    if evidence_catalog.get("schemaVersion") != EVIDENCE_CATALOG_SCHEMA_VERSION:
        raise AssertionError("Release evidence catalog schema version mismatch")
    if evidence_catalog.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-history.json",
        "docs/release/clawperch-v5-release-readiness-review.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-handoff-packet.json",
        "docs/release/clawperch-v5-release-risk-register.json",
        "docs/release/clawperch-v5-release-decision-summary.json",
        "docs/release/clawperch-v5-release-operator-runbook.json",
        "docs/release/clawperch-v5-release-troubleshooting-index.json",
        "docs/release/clawperch-v5-release-readiness-glossary.json",
    ]:
        raise AssertionError("Release evidence catalog generatedFrom mismatch")
    if not isinstance(evidence_catalog.get("updatedAt"), str):
        raise AssertionError("Release evidence catalog must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("history snapshot", history),
        ("review checklist", review),
        ("boundary matrix", boundary),
        ("handoff packet", handoff),
        ("risk register", risk),
        ("decision summary", decision),
        ("operator runbook", runbook),
        ("troubleshooting index", troubleshooting),
        ("glossary", glossary),
    ]:
        if evidence_catalog.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence catalog blocked scopes must match {label}")
        if evidence_catalog.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence catalog redaction flags must match {label}")

    items = evidence_catalog.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence catalog items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommand") for item in items if isinstance(item, dict)]
    paths = [item.get("artifactPath") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_EVIDENCE_CATALOG_IDS:
        raise AssertionError(f"Release evidence catalog item order mismatch: {ids}")
    if commands != EXPECTED_EVIDENCE_CATALOG_COMMANDS:
        raise AssertionError(f"Release evidence catalog command mismatch: {commands}")
    if paths != EXPECTED_EVIDENCE_CATALOG_PATHS:
        raise AssertionError(f"Release evidence catalog artifact path mismatch: {paths}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence catalog items must be objects")
        for key in ["id", "label", "artifactPath", "reviewPurpose", "evidenceCommand"]:
            if key not in item:
                raise AssertionError(f"Release evidence catalog item missing {key}")
        artifact_path = item.get("artifactPath")
        if not isinstance(artifact_path, str) or artifact_path.startswith("/"):
            raise AssertionError("Release evidence catalog artifact paths must be repository-relative")
        command = item.get("evidenceCommand")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError("Release evidence catalog evidence commands must be pnpm verify labels")
    return evidence_catalog


def read_coverage_matrix(
    index: dict[str, Any],
    boundary: dict[str, Any],
    glossary: dict[str, Any],
    evidence_catalog: dict[str, Any],
) -> dict[str, Any]:
    coverage_matrix = json.loads(COVERAGE_MATRIX.read_text(encoding="utf-8"))
    if not isinstance(coverage_matrix, dict):
        raise AssertionError("Release evidence coverage matrix must be a JSON object")
    if coverage_matrix.get("schemaVersion") != COVERAGE_MATRIX_SCHEMA_VERSION:
        raise AssertionError("Release evidence coverage matrix schema version mismatch")
    if coverage_matrix.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "docs/release/clawperch-v5-release-readiness-glossary.json",
        "docs/release/clawperch-v5-release-evidence-catalog.json",
    ]:
        raise AssertionError("Release evidence coverage matrix generatedFrom mismatch")
    if not isinstance(coverage_matrix.get("updatedAt"), str):
        raise AssertionError("Release evidence coverage matrix must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("boundary matrix", boundary),
        ("glossary", glossary),
        ("evidence catalog", evidence_catalog),
    ]:
        if coverage_matrix.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence coverage matrix blocked scopes must match {label}")
        if coverage_matrix.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence coverage matrix redaction flags must match {label}")

    catalog_ids = {
        item.get("id")
        for item in evidence_catalog.get("items", [])
        if isinstance(item, dict)
    }
    items = coverage_matrix.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence coverage matrix items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    commands = [item.get("gateCommands") for item in items if isinstance(item, dict)]
    evidence_ids = [item.get("evidenceItemIds") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_COVERAGE_MATRIX_IDS:
        raise AssertionError(f"Release evidence coverage matrix item order mismatch: {ids}")
    if commands != EXPECTED_COVERAGE_MATRIX_COMMANDS:
        raise AssertionError(f"Release evidence coverage matrix command mismatch: {commands}")
    if evidence_ids != EXPECTED_COVERAGE_MATRIX_EVIDENCE_IDS:
        raise AssertionError(f"Release evidence coverage matrix evidence reference mismatch: {evidence_ids}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence coverage matrix items must be objects")
        for key in ["id", "label", "coveredBoundary", "evidenceItemIds", "gateCommands", "reviewerCheck"]:
            if key not in item:
                raise AssertionError(f"Release evidence coverage matrix item missing {key}")
        item_evidence_ids = item.get("evidenceItemIds")
        if not isinstance(item_evidence_ids, list) or not item_evidence_ids:
            raise AssertionError("Release evidence coverage matrix evidenceItemIds must be a non-empty list")
        unknown = [value for value in item_evidence_ids if value not in catalog_ids]
        if unknown:
            raise AssertionError(
                f"Release evidence coverage matrix references unknown evidence item ids: {', '.join(unknown)}"
            )
        gate_commands = item.get("gateCommands")
        if not isinstance(gate_commands, list) or not gate_commands:
            raise AssertionError("Release evidence coverage matrix gateCommands must be a non-empty list")
        for command in gate_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence coverage matrix gate commands must be pnpm verify labels")
    return coverage_matrix


def read_acceptance_checklist(
    index: dict[str, Any],
    evidence_catalog: dict[str, Any],
    coverage_matrix: dict[str, Any],
) -> dict[str, Any]:
    acceptance_checklist = json.loads(ACCEPTANCE_CHECKLIST.read_text(encoding="utf-8"))
    if not isinstance(acceptance_checklist, dict):
        raise AssertionError("Release evidence acceptance checklist must be a JSON object")
    if acceptance_checklist.get("schemaVersion") != ACCEPTANCE_CHECKLIST_SCHEMA_VERSION:
        raise AssertionError("Release evidence acceptance checklist schema version mismatch")
    if acceptance_checklist.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-catalog.json",
        "docs/release/clawperch-v5-release-evidence-coverage-matrix.json",
    ]:
        raise AssertionError("Release evidence acceptance checklist generatedFrom mismatch")
    if not isinstance(acceptance_checklist.get("updatedAt"), str):
        raise AssertionError("Release evidence acceptance checklist must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("evidence catalog", evidence_catalog),
        ("coverage matrix", coverage_matrix),
    ]:
        if acceptance_checklist.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence acceptance checklist blocked scopes must match {label}")
        if acceptance_checklist.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence acceptance checklist redaction flags must match {label}")

    coverage_ids = {
        item.get("id")
        for item in coverage_matrix.get("items", [])
        if isinstance(item, dict)
    }
    items = acceptance_checklist.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence acceptance checklist items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    coverage_refs = [item.get("coverageMatrixItemId") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_ACCEPTANCE_CHECKLIST_IDS:
        raise AssertionError(f"Release evidence acceptance checklist item order mismatch: {ids}")
    if coverage_refs != EXPECTED_ACCEPTANCE_CHECKLIST_COVERAGE_IDS:
        raise AssertionError(
            f"Release evidence acceptance checklist coverage reference mismatch: {coverage_refs}"
        )
    if commands != EXPECTED_ACCEPTANCE_CHECKLIST_COMMANDS:
        raise AssertionError(f"Release evidence acceptance checklist command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence acceptance checklist items must be objects")
        for key in [
            "id",
            "label",
            "coverageMatrixItemId",
            "acceptanceCriteria",
            "rejectionTriggers",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence acceptance checklist item missing {key}")
        coverage_ref = item.get("coverageMatrixItemId")
        if coverage_ref not in coverage_ids:
            raise AssertionError(
                f"Release evidence acceptance checklist references unknown coverage matrix id: {coverage_ref}"
            )
        for list_key in ["acceptanceCriteria", "rejectionTriggers", "evidenceCommands"]:
            values = item.get(list_key)
            if not isinstance(values, list) or not values:
                raise AssertionError(
                    f"Release evidence acceptance checklist {list_key} must be a non-empty list"
                )
            if not all(isinstance(value, str) and value for value in values):
                raise AssertionError(
                    f"Release evidence acceptance checklist {list_key} must contain non-empty strings"
                )
        for command in item["evidenceCommands"]:
            if not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence acceptance checklist commands must be pnpm verify labels")
    return acceptance_checklist


def read_evidence_review_sequence(
    index: dict[str, Any],
    acceptance_checklist: dict[str, Any],
) -> dict[str, Any]:
    review_sequence = json.loads(EVIDENCE_REVIEW_SEQUENCE.read_text(encoding="utf-8"))
    if not isinstance(review_sequence, dict):
        raise AssertionError("Release evidence review sequence must be a JSON object")
    if review_sequence.get("schemaVersion") != EVIDENCE_REVIEW_SEQUENCE_SCHEMA_VERSION:
        raise AssertionError("Release evidence review sequence schema version mismatch")
    if review_sequence.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-acceptance-checklist.json",
    ]:
        raise AssertionError("Release evidence review sequence generatedFrom mismatch")
    if not isinstance(review_sequence.get("updatedAt"), str):
        raise AssertionError("Release evidence review sequence must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("acceptance checklist", acceptance_checklist),
    ]:
        if review_sequence.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence review sequence blocked scopes must match {label}")
        if review_sequence.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence review sequence redaction flags must match {label}")

    acceptance_ids = {
        item.get("id")
        for item in acceptance_checklist.get("items", [])
        if isinstance(item, dict)
    }
    items = review_sequence.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence review sequence items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    acceptance_refs = [item.get("acceptanceChecklistItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("reviewOrder") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_REVIEW_SEQUENCE_IDS:
        raise AssertionError(f"Release evidence review sequence item order mismatch: {ids}")
    if acceptance_refs != EXPECTED_REVIEW_SEQUENCE_ACCEPTANCE_IDS:
        raise AssertionError(f"Release evidence review sequence acceptance reference mismatch: {acceptance_refs}")
    if orders != EXPECTED_REVIEW_SEQUENCE_ORDERS:
        raise AssertionError(f"Release evidence review sequence order mismatch: {orders}")
    if commands != EXPECTED_REVIEW_SEQUENCE_COMMANDS:
        raise AssertionError(f"Release evidence review sequence command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence review sequence items must be objects")
        for key in [
            "id",
            "label",
            "acceptanceChecklistItemId",
            "reviewOrder",
            "reviewAction",
            "stopCondition",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence review sequence item missing {key}")
        acceptance_ref = item.get("acceptanceChecklistItemId")
        if acceptance_ref not in acceptance_ids:
            raise AssertionError(
                f"Release evidence review sequence references unknown acceptance checklist id: {acceptance_ref}"
            )
        if not isinstance(item.get("reviewOrder"), int):
            raise AssertionError("Release evidence review sequence reviewOrder must be an integer")
        for key in ["reviewAction", "stopCondition"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence review sequence {key} must be a non-empty string")
        evidence_commands = item.get("evidenceCommands")
        if not isinstance(evidence_commands, list) or not evidence_commands:
            raise AssertionError("Release evidence review sequence evidenceCommands must be a non-empty list")
        for command in evidence_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence review sequence commands must be pnpm verify labels")
    return review_sequence

def read_evidence_escalation_matrix(
    index: dict[str, Any],
    evidence_review_sequence: dict[str, Any],
) -> dict[str, Any]:
    escalation_matrix = json.loads(EVIDENCE_ESCALATION_MATRIX.read_text(encoding="utf-8"))
    if not isinstance(escalation_matrix, dict):
        raise AssertionError("Release evidence escalation matrix must be a JSON object")
    if escalation_matrix.get("schemaVersion") != EVIDENCE_ESCALATION_MATRIX_SCHEMA_VERSION:
        raise AssertionError("Release evidence escalation matrix schema version mismatch")
    if escalation_matrix.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-review-sequence.json",
    ]:
        raise AssertionError("Release evidence escalation matrix generatedFrom mismatch")
    if not isinstance(escalation_matrix.get("updatedAt"), str):
        raise AssertionError("Release evidence escalation matrix must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("review sequence", evidence_review_sequence),
    ]:
        if escalation_matrix.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence escalation matrix blocked scopes must match {label}")
        if escalation_matrix.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence escalation matrix redaction flags must match {label}")

    review_ids = {
        item.get("id")
        for item in evidence_review_sequence.get("items", [])
        if isinstance(item, dict)
    }
    items = escalation_matrix.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence escalation matrix items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    review_refs = [item.get("reviewSequenceItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("escalationOrder") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_ESCALATION_MATRIX_IDS:
        raise AssertionError(f"Release evidence escalation matrix item order mismatch: {ids}")
    if review_refs != EXPECTED_ESCALATION_MATRIX_REVIEW_IDS:
        raise AssertionError(f"Release evidence escalation matrix review reference mismatch: {review_refs}")
    if orders != EXPECTED_ESCALATION_MATRIX_ORDERS:
        raise AssertionError(f"Release evidence escalation matrix order mismatch: {orders}")
    if commands != EXPECTED_ESCALATION_MATRIX_COMMANDS:
        raise AssertionError(f"Release evidence escalation matrix command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence escalation matrix items must be objects")
        for key in [
            "id",
            "label",
            "reviewSequenceItemId",
            "escalationOrder",
            "escalationTrigger",
            "safeResponse",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence escalation matrix item missing {key}")
        review_ref = item.get("reviewSequenceItemId")
        if review_ref not in review_ids:
            raise AssertionError(
                f"Release evidence escalation matrix references unknown review sequence id: {review_ref}"
            )
        if not isinstance(item.get("escalationOrder"), int):
            raise AssertionError("Release evidence escalation matrix escalationOrder must be an integer")
        for key in ["escalationTrigger", "safeResponse"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence escalation matrix {key} must be a non-empty string")
        evidence_commands = item.get("evidenceCommands")
        if not isinstance(evidence_commands, list) or not evidence_commands:
            raise AssertionError("Release evidence escalation matrix evidenceCommands must be a non-empty list")
        for command in evidence_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence escalation matrix commands must be pnpm verify labels")
    return escalation_matrix


def read_evidence_drill_script(
    index: dict[str, Any],
    evidence_escalation_matrix: dict[str, Any],
) -> dict[str, Any]:
    drill_script = json.loads(EVIDENCE_DRILL_SCRIPT.read_text(encoding="utf-8"))
    if not isinstance(drill_script, dict):
        raise AssertionError("Release evidence drill script must be a JSON object")
    if drill_script.get("schemaVersion") != EVIDENCE_DRILL_SCRIPT_SCHEMA_VERSION:
        raise AssertionError("Release evidence drill script schema version mismatch")
    if drill_script.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-escalation-matrix.json",
    ]:
        raise AssertionError("Release evidence drill script generatedFrom mismatch")
    if not isinstance(drill_script.get("updatedAt"), str):
        raise AssertionError("Release evidence drill script must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("escalation matrix", evidence_escalation_matrix),
    ]:
        if drill_script.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence drill script blocked scopes must match {label}")
        if drill_script.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence drill script redaction flags must match {label}")

    escalation_ids = {
        item.get("id")
        for item in evidence_escalation_matrix.get("items", [])
        if isinstance(item, dict)
    }
    items = drill_script.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence drill script items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    escalation_refs = [item.get("escalationMatrixItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("drillOrder") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_DRILL_SCRIPT_IDS:
        raise AssertionError(f"Release evidence drill script item order mismatch: {ids}")
    if escalation_refs != EXPECTED_DRILL_SCRIPT_ESCALATION_IDS:
        raise AssertionError(f"Release evidence drill script escalation reference mismatch: {escalation_refs}")
    if orders != EXPECTED_DRILL_SCRIPT_ORDERS:
        raise AssertionError(f"Release evidence drill script order mismatch: {orders}")
    if commands != EXPECTED_DRILL_SCRIPT_COMMANDS:
        raise AssertionError(f"Release evidence drill script command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence drill script items must be objects")
        for key in [
            "id",
            "label",
            "escalationMatrixItemId",
            "drillOrder",
            "drillCue",
            "expectedOutcome",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence drill script item missing {key}")
        escalation_ref = item.get("escalationMatrixItemId")
        if escalation_ref not in escalation_ids:
            raise AssertionError(
                f"Release evidence drill script references unknown escalation matrix id: {escalation_ref}"
            )
        if not isinstance(item.get("drillOrder"), int):
            raise AssertionError("Release evidence drill script drillOrder must be an integer")
        for key in ["drillCue", "expectedOutcome"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence drill script {key} must be a non-empty string")
        evidence_commands = item.get("evidenceCommands")
        if not isinstance(evidence_commands, list) or not evidence_commands:
            raise AssertionError("Release evidence drill script evidenceCommands must be a non-empty list")
        for command in evidence_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence drill script commands must be pnpm verify labels")
    return drill_script


def read_evidence_gate_dependency_map(
    index: dict[str, Any],
    evidence_drill_script: dict[str, Any],
) -> dict[str, Any]:
    dependency_map = json.loads(EVIDENCE_GATE_DEPENDENCY_MAP.read_text(encoding="utf-8"))
    if not isinstance(dependency_map, dict):
        raise AssertionError("Release evidence gate dependency map must be a JSON object")
    if dependency_map.get("schemaVersion") != EVIDENCE_GATE_DEPENDENCY_MAP_SCHEMA_VERSION:
        raise AssertionError("Release evidence gate dependency map schema version mismatch")
    if dependency_map.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-drill-script.json",
    ]:
        raise AssertionError("Release evidence gate dependency map generatedFrom mismatch")
    if not isinstance(dependency_map.get("updatedAt"), str):
        raise AssertionError("Release evidence gate dependency map must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("drill script", evidence_drill_script),
    ]:
        if dependency_map.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence gate dependency map blocked scopes must match {label}")
        if dependency_map.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence gate dependency map redaction flags must match {label}")

    drill_ids = {
        item.get("id")
        for item in evidence_drill_script.get("items", [])
        if isinstance(item, dict)
    }
    items = dependency_map.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence gate dependency map items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    drill_refs = [item.get("drillScriptItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("gateOrder") for item in items if isinstance(item, dict)]
    primary_commands = [item.get("primaryGateCommand") for item in items if isinstance(item, dict)]
    upstream_commands = [item.get("upstreamGateCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_GATE_DEPENDENCY_IDS:
        raise AssertionError(f"Release evidence gate dependency map item order mismatch: {ids}")
    if drill_refs != EXPECTED_GATE_DEPENDENCY_DRILL_IDS:
        raise AssertionError(f"Release evidence gate dependency map drill reference mismatch: {drill_refs}")
    if orders != EXPECTED_GATE_DEPENDENCY_ORDERS:
        raise AssertionError(f"Release evidence gate dependency map order mismatch: {orders}")
    if primary_commands != EXPECTED_GATE_DEPENDENCY_PRIMARY_COMMANDS:
        raise AssertionError(f"Release evidence gate dependency map primary command mismatch: {primary_commands}")
    if upstream_commands != EXPECTED_GATE_DEPENDENCY_UPSTREAM_COMMANDS:
        raise AssertionError(f"Release evidence gate dependency map upstream command mismatch: {upstream_commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence gate dependency map items must be objects")
        for key in [
            "id",
            "label",
            "drillScriptItemId",
            "gateOrder",
            "primaryGateCommand",
            "upstreamGateCommands",
            "dependencyCheck",
            "isolationBoundary",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence gate dependency map item missing {key}")
        drill_ref = item.get("drillScriptItemId")
        if drill_ref not in drill_ids:
            raise AssertionError(
                f"Release evidence gate dependency map references unknown drill script id: {drill_ref}"
            )
        if not isinstance(item.get("gateOrder"), int):
            raise AssertionError("Release evidence gate dependency map gateOrder must be an integer")
        primary = item.get("primaryGateCommand")
        if not isinstance(primary, str) or not primary.startswith("pnpm verify:"):
            raise AssertionError("Release evidence gate dependency map primaryGateCommand must be a pnpm verify label")
        upstream = item.get("upstreamGateCommands")
        if not isinstance(upstream, list) or not upstream:
            raise AssertionError("Release evidence gate dependency map upstreamGateCommands must be a non-empty list")
        for command in upstream:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence gate dependency map upstream commands must be pnpm verify labels")
        for key in ["dependencyCheck", "isolationBoundary"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence gate dependency map {key} must be a non-empty string")
    return dependency_map


def read_evidence_gate_failure_triage(
    index: dict[str, Any],
    evidence_gate_dependency_map: dict[str, Any],
) -> dict[str, Any]:
    triage = json.loads(EVIDENCE_GATE_FAILURE_TRIAGE.read_text(encoding="utf-8"))
    if not isinstance(triage, dict):
        raise AssertionError("Release evidence gate failure triage must be a JSON object")
    if triage.get("schemaVersion") != EVIDENCE_GATE_FAILURE_TRIAGE_SCHEMA_VERSION:
        raise AssertionError("Release evidence gate failure triage schema version mismatch")
    if triage.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-gate-dependency-map.json",
    ]:
        raise AssertionError("Release evidence gate failure triage generatedFrom mismatch")
    if not isinstance(triage.get("updatedAt"), str):
        raise AssertionError("Release evidence gate failure triage must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("gate dependency map", evidence_gate_dependency_map),
    ]:
        if triage.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence gate failure triage blocked scopes must match {label}")
        if triage.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence gate failure triage redaction flags must match {label}")

    dependency_ids = {
        item.get("id")
        for item in evidence_gate_dependency_map.get("items", [])
        if isinstance(item, dict)
    }
    items = triage.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence gate failure triage items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    dependency_refs = [item.get("gateDependencyMapItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("triageOrder") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_GATE_FAILURE_TRIAGE_IDS:
        raise AssertionError(f"Release evidence gate failure triage item order mismatch: {ids}")
    if dependency_refs != EXPECTED_GATE_FAILURE_TRIAGE_DEPENDENCY_IDS:
        raise AssertionError(
            f"Release evidence gate failure triage dependency reference mismatch: {dependency_refs}"
        )
    if orders != EXPECTED_GATE_FAILURE_TRIAGE_ORDERS:
        raise AssertionError(f"Release evidence gate failure triage order mismatch: {orders}")
    if commands != EXPECTED_GATE_FAILURE_TRIAGE_COMMANDS:
        raise AssertionError(f"Release evidence gate failure triage command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence gate failure triage items must be objects")
        for key in [
            "id",
            "label",
            "gateDependencyMapItemId",
            "triageOrder",
            "failureSymptom",
            "firstSafeCheck",
            "escalationCue",
            "blockedResponse",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence gate failure triage item missing {key}")
        dependency_ref = item.get("gateDependencyMapItemId")
        if dependency_ref not in dependency_ids:
            raise AssertionError(
                "Release evidence gate failure triage references unknown dependency map id: "
                f"{dependency_ref}"
            )
        if not isinstance(item.get("triageOrder"), int):
            raise AssertionError("Release evidence gate failure triage triageOrder must be an integer")
        for key in ["failureSymptom", "firstSafeCheck", "escalationCue", "blockedResponse"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence gate failure triage {key} must be a non-empty string")
        evidence_commands = item.get("evidenceCommands")
        if not isinstance(evidence_commands, list) or not evidence_commands:
            raise AssertionError("Release evidence gate failure triage evidenceCommands must be a non-empty list")
        for command in evidence_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence gate failure triage commands must be pnpm verify labels")
    return triage


def read_evidence_gate_reviewer_faq(
    index: dict[str, Any],
    evidence_gate_failure_triage: dict[str, Any],
) -> dict[str, Any]:
    faq = json.loads(EVIDENCE_GATE_REVIEWER_FAQ.read_text(encoding="utf-8"))
    if not isinstance(faq, dict):
        raise AssertionError("Release evidence gate reviewer FAQ must be a JSON object")
    if faq.get("schemaVersion") != EVIDENCE_GATE_REVIEWER_FAQ_SCHEMA_VERSION:
        raise AssertionError("Release evidence gate reviewer FAQ schema version mismatch")
    if faq.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-evidence-gate-failure-triage.json",
    ]:
        raise AssertionError("Release evidence gate reviewer FAQ generatedFrom mismatch")
    if not isinstance(faq.get("updatedAt"), str):
        raise AssertionError("Release evidence gate reviewer FAQ must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("gate failure triage", evidence_gate_failure_triage),
    ]:
        if faq.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence gate reviewer FAQ blocked scopes must match {label}")
        if faq.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence gate reviewer FAQ redaction flags must match {label}")

    triage_ids = {
        item.get("id")
        for item in evidence_gate_failure_triage.get("items", [])
        if isinstance(item, dict)
    }
    items = faq.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence gate reviewer FAQ items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    triage_refs = [item.get("gateFailureTriageItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("faqOrder") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_GATE_REVIEWER_FAQ_IDS:
        raise AssertionError(f"Release evidence gate reviewer FAQ item order mismatch: {ids}")
    if triage_refs != EXPECTED_GATE_REVIEWER_FAQ_TRIAGE_IDS:
        raise AssertionError(f"Release evidence gate reviewer FAQ triage reference mismatch: {triage_refs}")
    if orders != EXPECTED_GATE_REVIEWER_FAQ_ORDERS:
        raise AssertionError(f"Release evidence gate reviewer FAQ order mismatch: {orders}")
    if commands != EXPECTED_GATE_REVIEWER_FAQ_COMMANDS:
        raise AssertionError(f"Release evidence gate reviewer FAQ command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence gate reviewer FAQ items must be objects")
        for key in [
            "id",
            "label",
            "gateFailureTriageItemId",
            "faqOrder",
            "reviewerQuestion",
            "reviewerAnswer",
            "safeEvidenceCue",
            "blockedAction",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence gate reviewer FAQ item missing {key}")
        triage_ref = item.get("gateFailureTriageItemId")
        if triage_ref not in triage_ids:
            raise AssertionError(
                f"Release evidence gate reviewer FAQ references unknown triage id: {triage_ref}"
            )
        if not isinstance(item.get("faqOrder"), int):
            raise AssertionError("Release evidence gate reviewer FAQ faqOrder must be an integer")
        for key in ["reviewerQuestion", "reviewerAnswer", "safeEvidenceCue", "blockedAction"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence gate reviewer FAQ {key} must be a non-empty string")
        evidence_commands = item.get("evidenceCommands")
        if not isinstance(evidence_commands, list) or not evidence_commands:
            raise AssertionError("Release evidence gate reviewer FAQ evidenceCommands must be a non-empty list")
        for command in evidence_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence gate reviewer FAQ commands must be pnpm verify labels")
    return faq


def read_evidence_glossary_crosswalk(
    index: dict[str, Any],
    glossary: dict[str, Any],
    evidence_catalog: dict[str, Any],
) -> dict[str, Any]:
    crosswalk = json.loads(EVIDENCE_GLOSSARY_CROSSWALK.read_text(encoding="utf-8"))
    if not isinstance(crosswalk, dict):
        raise AssertionError("Release evidence glossary crosswalk must be a JSON object")
    if crosswalk.get("schemaVersion") != EVIDENCE_GLOSSARY_CROSSWALK_SCHEMA_VERSION:
        raise AssertionError("Release evidence glossary crosswalk schema version mismatch")
    if crosswalk.get("generatedFrom") != [
        "docs/release/clawperch-v5-safety-gate-index.json",
        "docs/release/clawperch-v5-release-readiness-glossary.json",
        "docs/release/clawperch-v5-release-evidence-catalog.json",
    ]:
        raise AssertionError("Release evidence glossary crosswalk generatedFrom mismatch")
    if not isinstance(crosswalk.get("updatedAt"), str):
        raise AssertionError("Release evidence glossary crosswalk must include updatedAt")
    for label, source in [
        ("safety index", index),
        ("glossary", glossary),
        ("evidence catalog", evidence_catalog),
    ]:
        if crosswalk.get("blockedScopes") != source.get("blockedScopes"):
            raise AssertionError(f"Release evidence glossary crosswalk blocked scopes must match {label}")
        if crosswalk.get("redaction") != source.get("redaction"):
            raise AssertionError(f"Release evidence glossary crosswalk redaction flags must match {label}")

    glossary_ids = {item.get("id") for item in glossary.get("items", []) if isinstance(item, dict)}
    catalog_ids = {item.get("id") for item in evidence_catalog.get("items", []) if isinstance(item, dict)}
    items = crosswalk.get("items")
    if not isinstance(items, list):
        raise AssertionError("Release evidence glossary crosswalk items must be a list")
    ids = [item.get("id") for item in items if isinstance(item, dict)]
    glossary_refs = [item.get("glossaryTermId") for item in items if isinstance(item, dict)]
    evidence_refs = [item.get("evidenceCatalogItemId") for item in items if isinstance(item, dict)]
    orders = [item.get("crosswalkOrder") for item in items if isinstance(item, dict)]
    commands = [item.get("evidenceCommands") for item in items if isinstance(item, dict)]
    if ids != EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_IDS:
        raise AssertionError(f"Release evidence glossary crosswalk item order mismatch: {ids}")
    if glossary_refs != EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_GLOSSARY_IDS:
        raise AssertionError(
            f"Release evidence glossary crosswalk glossary reference mismatch: {glossary_refs}"
        )
    if evidence_refs != EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_EVIDENCE_IDS:
        raise AssertionError(
            f"Release evidence glossary crosswalk evidence reference mismatch: {evidence_refs}"
        )
    if orders != EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_ORDERS:
        raise AssertionError(f"Release evidence glossary crosswalk order mismatch: {orders}")
    if commands != EXPECTED_EVIDENCE_GLOSSARY_CROSSWALK_COMMANDS:
        raise AssertionError(f"Release evidence glossary crosswalk command mismatch: {commands}")
    for item in items:
        if not isinstance(item, dict):
            raise AssertionError("Release evidence glossary crosswalk items must be objects")
        for key in [
            "id",
            "label",
            "glossaryTermId",
            "evidenceCatalogItemId",
            "crosswalkOrder",
            "safeInterpretation",
            "evidenceSurface",
            "blockedMisread",
            "evidenceCommands",
        ]:
            if key not in item:
                raise AssertionError(f"Release evidence glossary crosswalk item missing {key}")
        if item["glossaryTermId"] not in glossary_ids:
            raise AssertionError(
                f"Release evidence glossary crosswalk references unknown glossary term: {item['glossaryTermId']}"
            )
        if item["evidenceCatalogItemId"] not in catalog_ids:
            raise AssertionError(
                "Release evidence glossary crosswalk references unknown evidence catalog item: "
                f"{item['evidenceCatalogItemId']}"
            )
        if not isinstance(item.get("crosswalkOrder"), int):
            raise AssertionError("Release evidence glossary crosswalk crosswalkOrder must be an integer")
        for key in ["safeInterpretation", "evidenceSurface", "blockedMisread"]:
            value = item.get(key)
            if not isinstance(value, str) or not value:
                raise AssertionError(f"Release evidence glossary crosswalk {key} must be a non-empty string")
        evidence_commands = item.get("evidenceCommands")
        if not isinstance(evidence_commands, list) or not evidence_commands:
            raise AssertionError("Release evidence glossary crosswalk evidenceCommands must be a non-empty list")
        for command in evidence_commands:
            if not isinstance(command, str) or not command.startswith("pnpm verify:"):
                raise AssertionError("Release evidence glossary crosswalk commands must be pnpm verify labels")
    return crosswalk


def gate_rows(index: dict[str, Any]) -> list[dict[str, Any]]:
    gates = index.get("gates")
    if not isinstance(gates, list) or not gates:
        raise AssertionError("Safety gate index must include gates")

    rows: list[dict[str, Any]] = []
    for gate in gates:
        if not isinstance(gate, dict):
            raise AssertionError("Safety gate entries must be objects")
        gate_id = gate.get("id")
        if not isinstance(gate_id, str) or gate_id not in GATE_LABELS:
            raise AssertionError(f"Unknown safety gate id: {gate_id}")
        phase = gate.get("phase")
        command = gate.get("command")
        if not isinstance(phase, int):
            raise AssertionError(f"Safety gate {gate_id} must include integer phase")
        if not isinstance(command, str) or not command.startswith("pnpm verify:"):
            raise AssertionError(f"Safety gate {gate_id} must include a safe pnpm verify command")
        rows.append({"phase": phase, "label": GATE_LABELS[gate_id], "command": command})
    return rows


def blocked_scope_labels(index: dict[str, Any]) -> list[str]:
    blocked_scopes = index.get("blockedScopes")
    if not isinstance(blocked_scopes, dict):
        raise AssertionError("Safety gate index must include blockedScopes")
    if set(blocked_scopes) != set(BLOCKED_SCOPE_LABELS):
        raise AssertionError("Safety gate index blockedScopes keys drifted")
    unblocked = [key for key, value in blocked_scopes.items() if value != "blocked"]
    if unblocked:
        raise AssertionError(f"Safety gate index contains unblocked high-risk scopes: {', '.join(unblocked)}")
    return [BLOCKED_SCOPE_LABELS[key] for key in blocked_scopes]


def redaction_labels(index: dict[str, Any]) -> list[str]:
    redaction = index.get("redaction")
    if not isinstance(redaction, dict):
        raise AssertionError("Safety gate index must include redaction")
    if set(redaction) != set(REDACTION_LABELS):
        raise AssertionError("Safety gate index redaction keys drifted")
    retained = [key for key, value in redaction.items() if value is not False]
    if retained:
        raise AssertionError(f"Safety gate index contains retained raw payload flags: {', '.join(retained)}")
    return [REDACTION_LABELS[key] for key in redaction]


def render_array(name: str, values: list[str]) -> list[str]:
    lines = [f"  {name}: ["]
    lines.extend(f"    {js(value)}," for value in values)
    lines.append("  ],")
    return lines


def render_gate_array(gates: list[dict[str, Any]]) -> list[str]:
    lines = ["  gates: ["]
    for gate in gates:
        lines.extend(
            [
                "    {",
                f"      phase: {gate['phase']},",
                f"      label: {js(str(gate['label']))},",
                f"      command: {js(str(gate['command']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_history_array(entries: list[dict[str, Any]]) -> list[str]:
    lines = ["  historyEntries: ["]
    for entry in entries:
        lines.extend(
            [
                "    {",
                f"      phase: {entry['phase']},",
                f"      label: {js(str(entry['label']))},",
                f"      category: {js(str(entry['category']))},",
                f"      checkpoint: {js(str(entry['checkpoint']))},",
                f"      gateCommand: {js(str(entry['gateCommand']))},",
                f"      status: {js(str(entry['status']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_review_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  reviewItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      category: {js(str(item['category']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                f"      requiredStatus: {js(str(item['requiredStatus']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_boundary_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  boundaryItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      allowedState: {js(str(item['allowedState']))},",
                f"      blockedState: {js(str(item['blockedState']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_handoff_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  handoffItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      artifactPath: {js(str(item['artifactPath']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                f"      reviewFocus: {js(str(item['reviewFocus']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_risk_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  riskItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      category: {js(str(item['category']))},",
                f"      severity: {js(str(item['severity']))},",
                f"      riskStatement: {js(str(item['riskStatement']))},",
                f"      mitigation: {js(str(item['mitigation']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_decision_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  decisionItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      status: {js(str(item['status']))},",
                f"      rationale: {js(str(item['rationale']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_runbook_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  runbookItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      operatorAction: {js(str(item['operatorAction']))},",
                f"      expectedResult: {js(str(item['expectedResult']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_troubleshooting_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  troubleshootingItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      symptom: {js(str(item['symptom']))},",
                f"      safeCheck: {js(str(item['safeCheck']))},",
                f"      recoveryHint: {js(str(item['recoveryHint']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_glossary_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  glossaryItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      term: {js(str(item['term']))},",
                f"      meaning: {js(str(item['meaning']))},",
                f"      safeUse: {js(str(item['safeUse']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_catalog_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  evidenceCatalogItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      artifactPath: {js(str(item['artifactPath']))},",
                f"      reviewPurpose: {js(str(item['reviewPurpose']))},",
                f"      evidenceCommand: {js(str(item['evidenceCommand']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_coverage_matrix_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  coverageMatrixItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      coveredBoundary: {js(str(item['coveredBoundary']))},",
                "      evidenceItemIds: [",
                *[f"        {js(str(value))}," for value in item["evidenceItemIds"]],
                "      ],",
                "      gateCommands: [",
                *[f"        {js(str(value))}," for value in item["gateCommands"]],
                "      ],",
                f"      reviewerCheck: {js(str(item['reviewerCheck']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_acceptance_checklist_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  acceptanceChecklistItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      coverageMatrixItemId: {js(str(item['coverageMatrixItemId']))},",
                "      acceptanceCriteria: [",
                *[f"        {js(str(value))}," for value in item["acceptanceCriteria"]],
                "      ],",
                "      rejectionTriggers: [",
                *[f"        {js(str(value))}," for value in item["rejectionTriggers"]],
                "      ],",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_review_sequence_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  reviewSequenceItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      acceptanceChecklistItemId: {js(str(item['acceptanceChecklistItemId']))},",
                f"      reviewOrder: {item['reviewOrder']},",
                f"      reviewAction: {js(str(item['reviewAction']))},",
                f"      stopCondition: {js(str(item['stopCondition']))},",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines

def render_evidence_escalation_matrix_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  escalationMatrixItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      reviewSequenceItemId: {js(str(item['reviewSequenceItemId']))},",
                f"      escalationOrder: {item['escalationOrder']},",
                f"      escalationTrigger: {js(str(item['escalationTrigger']))},",
                f"      safeResponse: {js(str(item['safeResponse']))},",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_drill_script_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  drillScriptItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      escalationMatrixItemId: {js(str(item['escalationMatrixItemId']))},",
                f"      drillOrder: {item['drillOrder']},",
                f"      drillCue: {js(str(item['drillCue']))},",
                f"      expectedOutcome: {js(str(item['expectedOutcome']))},",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_gate_dependency_map_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  gateDependencyMapItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      drillScriptItemId: {js(str(item['drillScriptItemId']))},",
                f"      gateOrder: {item['gateOrder']},",
                f"      primaryGateCommand: {js(str(item['primaryGateCommand']))},",
                "      upstreamGateCommands: [",
                *[f"        {js(str(value))}," for value in item["upstreamGateCommands"]],
                "      ],",
                f"      dependencyCheck: {js(str(item['dependencyCheck']))},",
                f"      isolationBoundary: {js(str(item['isolationBoundary']))},",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_gate_failure_triage_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  gateFailureTriageItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      gateDependencyMapItemId: {js(str(item['gateDependencyMapItemId']))},",
                f"      triageOrder: {item['triageOrder']},",
                f"      failureSymptom: {js(str(item['failureSymptom']))},",
                f"      firstSafeCheck: {js(str(item['firstSafeCheck']))},",
                f"      escalationCue: {js(str(item['escalationCue']))},",
                f"      blockedResponse: {js(str(item['blockedResponse']))},",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_gate_reviewer_faq_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  gateReviewerFaqItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      gateFailureTriageItemId: {js(str(item['gateFailureTriageItemId']))},",
                f"      faqOrder: {item['faqOrder']},",
                f"      reviewerQuestion: {js(str(item['reviewerQuestion']))},",
                f"      reviewerAnswer: {js(str(item['reviewerAnswer']))},",
                f"      safeEvidenceCue: {js(str(item['safeEvidenceCue']))},",
                f"      blockedAction: {js(str(item['blockedAction']))},",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines


def render_evidence_glossary_crosswalk_array(items: list[dict[str, Any]]) -> list[str]:
    lines = ["  evidenceGlossaryCrosswalkItems: ["]
    for item in items:
        lines.extend(
            [
                "    {",
                f"      id: {js(str(item['id']))},",
                f"      label: {js(str(item['label']))},",
                f"      glossaryTermId: {js(str(item['glossaryTermId']))},",
                f"      evidenceCatalogItemId: {js(str(item['evidenceCatalogItemId']))},",
                f"      crosswalkOrder: {item['crosswalkOrder']},",
                f"      safeInterpretation: {js(str(item['safeInterpretation']))},",
                f"      evidenceSurface: {js(str(item['evidenceSurface']))},",
                f"      blockedMisread: {js(str(item['blockedMisread']))},",
                "      evidenceCommands: [",
                *[f"        {js(str(value))}," for value in item["evidenceCommands"]],
                "      ],",
                "    },",
            ]
        )
    lines.append("  ],")
    return lines



def render_metadata(
    index: dict[str, Any],
    history: dict[str, Any] | None = None,
    review: dict[str, Any] | None = None,
    boundary: dict[str, Any] | None = None,
    handoff: dict[str, Any] | None = None,
    risk: dict[str, Any] | None = None,
    decision: dict[str, Any] | None = None,
    runbook: dict[str, Any] | None = None,
    troubleshooting: dict[str, Any] | None = None,
    glossary: dict[str, Any] | None = None,
    evidence_catalog: dict[str, Any] | None = None,
    coverage_matrix: dict[str, Any] | None = None,
    acceptance_checklist: dict[str, Any] | None = None,
    evidence_review_sequence: dict[str, Any] | None = None,
    evidence_escalation_matrix: dict[str, Any] | None = None,
    evidence_drill_script: dict[str, Any] | None = None,
    evidence_gate_dependency_map: dict[str, Any] | None = None,
    evidence_gate_failure_triage: dict[str, Any] | None = None,
    evidence_gate_reviewer_faq: dict[str, Any] | None = None,
    evidence_glossary_crosswalk: dict[str, Any] | None = None,
) -> str:
    gates = gate_rows(index)
    latest_phase = gates[0]["phase"]
    history_entries = history["entries"] if history is not None else []
    review_items = review["items"] if review is not None else []
    boundary_items = boundary["items"] if boundary is not None else []
    handoff_items = handoff["items"] if handoff is not None else []
    risk_items = risk["items"] if risk is not None else []
    decision_items = decision["items"] if decision is not None else []
    runbook_items = runbook["items"] if runbook is not None else []
    troubleshooting_items = troubleshooting["items"] if troubleshooting is not None else []
    glossary_items = glossary["items"] if glossary is not None else []
    evidence_catalog_items = evidence_catalog["items"] if evidence_catalog is not None else []
    coverage_matrix_items = coverage_matrix["items"] if coverage_matrix is not None else []
    acceptance_checklist_items = acceptance_checklist["items"] if acceptance_checklist is not None else []
    review_sequence_items = evidence_review_sequence["items"] if evidence_review_sequence is not None else []
    escalation_matrix_items = (
        evidence_escalation_matrix["items"] if evidence_escalation_matrix is not None else []
    )
    drill_script_items = evidence_drill_script["items"] if evidence_drill_script is not None else []
    gate_dependency_items = (
        evidence_gate_dependency_map["items"] if evidence_gate_dependency_map is not None else []
    )
    gate_failure_triage_items = (
        evidence_gate_failure_triage["items"] if evidence_gate_failure_triage is not None else []
    )
    gate_reviewer_faq_items = (
        evidence_gate_reviewer_faq["items"] if evidence_gate_reviewer_faq is not None else []
    )
    evidence_glossary_crosswalk_items = (
        evidence_glossary_crosswalk["items"] if evidence_glossary_crosswalk is not None else []
    )
    command_mode = " --include-history --include-review" if review is not None else ""
    if boundary is not None:
        command_mode = " --include-history --include-review --include-boundary"
    if handoff is not None:
        command_mode = " --include-history --include-review --include-boundary --include-handoff"
    if risk is not None:
        command_mode = (
            " --include-history --include-review --include-boundary --include-handoff --include-risk"
        )
    if decision is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision"
        )
    if runbook is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision --include-runbook"
        )
    if troubleshooting is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting"
        )
    if glossary is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary"
        )
    if evidence_catalog is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog"
        )
    if coverage_matrix is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix"
        )
    if acceptance_checklist is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist"
        )
    if evidence_review_sequence is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix "
            "--include-acceptance-checklist --include-evidence-review-sequence"
        )
    if evidence_escalation_matrix is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix "
            "--include-acceptance-checklist --include-evidence-review-sequence "
            "--include-evidence-escalation-matrix"
        )
    if evidence_drill_script is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix "
            "--include-acceptance-checklist --include-evidence-review-sequence "
            "--include-evidence-escalation-matrix --include-evidence-drill-script"
        )
    if evidence_gate_dependency_map is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix "
            "--include-acceptance-checklist --include-evidence-review-sequence "
            "--include-evidence-escalation-matrix --include-evidence-drill-script "
            "--include-evidence-gate-dependency-map"
        )
    if evidence_gate_failure_triage is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix "
            "--include-acceptance-checklist --include-evidence-review-sequence "
            "--include-evidence-escalation-matrix --include-evidence-drill-script "
            "--include-evidence-gate-dependency-map --include-evidence-gate-failure-triage"
        )
    if evidence_gate_reviewer_faq is not None:
        command_mode = (
            " --include-history --include-review --include-boundary "
            "--include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix "
            "--include-acceptance-checklist --include-evidence-review-sequence "
            "--include-evidence-escalation-matrix --include-evidence-drill-script "
            "--include-evidence-gate-dependency-map --include-evidence-gate-failure-triage "
            "--include-evidence-gate-reviewer-faq"
        )
    if evidence_glossary_crosswalk is not None:
        command_mode = f"{command_mode} --include-evidence-glossary-crosswalk"
    if history is not None and review is None:
        command_mode = " --include-history"
    lines = [
        "// Generated by scripts/generate_phase18_release_readiness_metadata.py.",
        "// Source: docs/release/clawperch-v5-safety-gate-index.json.",
        *(
            ["// Source: docs/release/clawperch-v5-release-readiness-history.json."]
            if history is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-readiness-review.json."]
            if review is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-readiness-boundary-matrix.json."]
            if boundary is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-handoff-packet.json."]
            if handoff is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-risk-register.json."]
            if risk is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-decision-summary.json."]
            if decision is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-operator-runbook.json."]
            if runbook is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-troubleshooting-index.json."]
            if troubleshooting is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-readiness-glossary.json."]
            if glossary is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-catalog.json."]
            if evidence_catalog is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json."]
            if evidence_glossary_crosswalk is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-coverage-matrix.json."]
            if coverage_matrix is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-acceptance-checklist.json."]
            if acceptance_checklist is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-review-sequence.json."]
            if evidence_review_sequence is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-escalation-matrix.json."]
            if evidence_escalation_matrix is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-drill-script.json."]
            if evidence_drill_script is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-gate-dependency-map.json."]
            if evidence_gate_dependency_map is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-gate-failure-triage.json."]
            if evidence_gate_failure_triage is not None
            else []
        ),
        *(
            ["// Source: docs/release/clawperch-v5-release-evidence-gate-reviewer-faq.json."]
            if evidence_gate_reviewer_faq is not None
            else []
        ),
        *(
            [
                "// Do not edit by hand; run "
                f"`python3 scripts/generate_phase18_release_readiness_metadata.py{command_mode}`.",
            ]
            if history is not None
            else [
                "// Do not edit by hand; run "
                "`python3 scripts/generate_phase18_release_readiness_metadata.py`.",
            ]
        ),
        "",
        "export interface ReleaseReadinessGate {",
        "  phase: number;",
        "  label: string;",
        "  command: string;",
        "}",
        "",
        *(
            [
                "export interface ReleaseReadinessHistoryEntry {",
                "  phase: number;",
                "  label: string;",
                "  category: string;",
                "  checkpoint: string;",
                "  gateCommand: string;",
                "  status: string;",
                "}",
                "",
            ]
            if history is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessReviewItem {",
                "  id: string;",
                "  label: string;",
                "  category: string;",
                "  evidenceCommand: string;",
                "  requiredStatus: string;",
                "}",
                "",
            ]
            if review is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessBoundaryItem {",
                "  id: string;",
                "  label: string;",
                "  allowedState: string;",
                "  blockedState: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if boundary is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessHandoffItem {",
                "  id: string;",
                "  label: string;",
                "  artifactPath: string;",
                "  evidenceCommand: string;",
                "  reviewFocus: string;",
                "}",
                "",
            ]
            if handoff is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessRiskItem {",
                "  id: string;",
                "  label: string;",
                "  category: string;",
                "  severity: string;",
                "  riskStatement: string;",
                "  mitigation: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if risk is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessDecisionItem {",
                "  id: string;",
                "  label: string;",
                "  status: string;",
                "  rationale: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if decision is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessRunbookItem {",
                "  id: string;",
                "  label: string;",
                "  operatorAction: string;",
                "  expectedResult: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if runbook is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessTroubleshootingItem {",
                "  id: string;",
                "  label: string;",
                "  symptom: string;",
                "  safeCheck: string;",
                "  recoveryHint: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if troubleshooting is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessGlossaryItem {",
                "  id: string;",
                "  term: string;",
                "  meaning: string;",
                "  safeUse: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if glossary is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessEvidenceCatalogItem {",
                "  id: string;",
                "  label: string;",
                "  artifactPath: string;",
                "  reviewPurpose: string;",
                "  evidenceCommand: string;",
                "}",
                "",
            ]
            if evidence_catalog is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessEvidenceGlossaryCrosswalkItem {",
                "  id: string;",
                "  label: string;",
                "  glossaryTermId: string;",
                "  evidenceCatalogItemId: string;",
                "  crosswalkOrder: number;",
                "  safeInterpretation: string;",
                "  evidenceSurface: string;",
                "  blockedMisread: string;",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if evidence_glossary_crosswalk is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessCoverageMatrixItem {",
                "  id: string;",
                "  label: string;",
                "  coveredBoundary: string;",
                "  evidenceItemIds: string[];",
                "  gateCommands: string[];",
                "  reviewerCheck: string;",
                "}",
                "",
            ]
            if coverage_matrix is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessAcceptanceChecklistItem {",
                "  id: string;",
                "  label: string;",
                "  coverageMatrixItemId: string;",
                "  acceptanceCriteria: string[];",
                "  rejectionTriggers: string[];",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if acceptance_checklist is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessReviewSequenceItem {",
                "  id: string;",
                "  label: string;",
                "  acceptanceChecklistItemId: string;",
                "  reviewOrder: number;",
                "  reviewAction: string;",
                "  stopCondition: string;",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if evidence_review_sequence is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessEscalationMatrixItem {",
                "  id: string;",
                "  label: string;",
                "  reviewSequenceItemId: string;",
                "  escalationOrder: number;",
                "  escalationTrigger: string;",
                "  safeResponse: string;",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if evidence_escalation_matrix is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessDrillScriptItem {",
                "  id: string;",
                "  label: string;",
                "  escalationMatrixItemId: string;",
                "  drillOrder: number;",
                "  drillCue: string;",
                "  expectedOutcome: string;",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if evidence_drill_script is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessGateDependencyMapItem {",
                "  id: string;",
                "  label: string;",
                "  drillScriptItemId: string;",
                "  gateOrder: number;",
                "  primaryGateCommand: string;",
                "  upstreamGateCommands: string[];",
                "  dependencyCheck: string;",
                "  isolationBoundary: string;",
                "}",
                "",
            ]
            if evidence_gate_dependency_map is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessGateFailureTriageItem {",
                "  id: string;",
                "  label: string;",
                "  gateDependencyMapItemId: string;",
                "  triageOrder: number;",
                "  failureSymptom: string;",
                "  firstSafeCheck: string;",
                "  escalationCue: string;",
                "  blockedResponse: string;",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if evidence_gate_failure_triage is not None
            else []
        ),
        *(
            [
                "export interface ReleaseReadinessGateReviewerFaqItem {",
                "  id: string;",
                "  label: string;",
                "  gateFailureTriageItemId: string;",
                "  faqOrder: number;",
                "  reviewerQuestion: string;",
                "  reviewerAnswer: string;",
                "  safeEvidenceCue: string;",
                "  blockedAction: string;",
                "  evidenceCommands: string[];",
                "}",
                "",
            ]
            if evidence_gate_reviewer_faq is not None
            else []
        ),
        "export interface ReleaseReadinessStatus {",
        "  title: string;",
        "  body: string;",
        "  sourceLabel: string;",
        "  sourceSchemaVersion: string;",
        "  sourceUpdatedAt: string;",
        "  generatedBy: string;",
        "  syncModeLabel: string;",
        "  latestGateLabel: string;",
        "  gateCountLabel: string;",
        *(
            [
                "  historySchemaVersion: string;",
                "  historyUpdatedAt: string;",
                "  historyCountLabel: string;",
            ]
            if history is not None
            else []
        ),
        *(
            [
                "  reviewSchemaVersion: string;",
                "  reviewUpdatedAt: string;",
                "  reviewCountLabel: string;",
            ]
            if review is not None
            else []
        ),
        *(
            [
                "  boundarySchemaVersion: string;",
                "  boundaryUpdatedAt: string;",
                "  boundaryCountLabel: string;",
            ]
            if boundary is not None
            else []
        ),
        *(
            [
                "  handoffSchemaVersion: string;",
                "  handoffUpdatedAt: string;",
                "  handoffCountLabel: string;",
            ]
            if handoff is not None
            else []
        ),
        *(
            [
                "  riskSchemaVersion: string;",
                "  riskUpdatedAt: string;",
                "  riskCountLabel: string;",
            ]
            if risk is not None
            else []
        ),
        *(
            [
                "  decisionSchemaVersion: string;",
                "  decisionUpdatedAt: string;",
                "  decisionLabel: string;",
                "  decisionCountLabel: string;",
            ]
            if decision is not None
            else []
        ),
        *(
            [
                "  runbookSchemaVersion: string;",
                "  runbookUpdatedAt: string;",
                "  runbookCountLabel: string;",
            ]
            if runbook is not None
            else []
        ),
        *(
            [
                "  troubleshootingSchemaVersion: string;",
                "  troubleshootingUpdatedAt: string;",
                "  troubleshootingCountLabel: string;",
            ]
            if troubleshooting is not None
            else []
        ),
        *(
            [
                "  glossarySchemaVersion: string;",
                "  glossaryUpdatedAt: string;",
                "  glossaryCountLabel: string;",
            ]
            if glossary is not None
            else []
        ),
        *(
            [
                "  evidenceCatalogSchemaVersion: string;",
                "  evidenceCatalogUpdatedAt: string;",
                "  evidenceCatalogCountLabel: string;",
            ]
            if evidence_catalog is not None
            else []
        ),
        *(
            [
                "  evidenceGlossaryCrosswalkSchemaVersion: string;",
                "  evidenceGlossaryCrosswalkUpdatedAt: string;",
                "  evidenceGlossaryCrosswalkCountLabel: string;",
            ]
            if evidence_glossary_crosswalk is not None
            else []
        ),
        *(
            [
                "  coverageMatrixSchemaVersion: string;",
                "  coverageMatrixUpdatedAt: string;",
                "  coverageMatrixCountLabel: string;",
            ]
            if coverage_matrix is not None
            else []
        ),
        *(
            [
                "  acceptanceChecklistSchemaVersion: string;",
                "  acceptanceChecklistUpdatedAt: string;",
                "  acceptanceChecklistCountLabel: string;",
            ]
            if acceptance_checklist is not None
            else []
        ),
        *(
            [
                "  reviewSequenceSchemaVersion: string;",
                "  reviewSequenceUpdatedAt: string;",
                "  reviewSequenceCountLabel: string;",
            ]
            if evidence_review_sequence is not None
            else []
        ),
        *(
            [
                "  escalationMatrixSchemaVersion: string;",
                "  escalationMatrixUpdatedAt: string;",
                "  escalationMatrixCountLabel: string;",
            ]
            if evidence_escalation_matrix is not None
            else []
        ),
        *(
            [
                "  drillScriptSchemaVersion: string;",
                "  drillScriptUpdatedAt: string;",
                "  drillScriptCountLabel: string;",
            ]
            if evidence_drill_script is not None
            else []
        ),
        *(
            [
                "  gateDependencyMapSchemaVersion: string;",
                "  gateDependencyMapUpdatedAt: string;",
                "  gateDependencyMapCountLabel: string;",
            ]
            if evidence_gate_dependency_map is not None
            else []
        ),
        *(
            [
                "  gateFailureTriageSchemaVersion: string;",
                "  gateFailureTriageUpdatedAt: string;",
                "  gateFailureTriageCountLabel: string;",
            ]
            if evidence_gate_failure_triage is not None
            else []
        ),
        *(
            [
                "  gateReviewerFaqSchemaVersion: string;",
                "  gateReviewerFaqUpdatedAt: string;",
                "  gateReviewerFaqCountLabel: string;",
            ]
            if evidence_gate_reviewer_faq is not None
            else []
        ),
        "  gates: ReleaseReadinessGate[];",
        *(["  historyEntries: ReleaseReadinessHistoryEntry[];"] if history is not None else []),
        *(["  reviewItems: ReleaseReadinessReviewItem[];"] if review is not None else []),
        *(["  boundaryItems: ReleaseReadinessBoundaryItem[];"] if boundary is not None else []),
        *(["  handoffItems: ReleaseReadinessHandoffItem[];"] if handoff is not None else []),
        *(["  riskItems: ReleaseReadinessRiskItem[];"] if risk is not None else []),
        *(["  decisionItems: ReleaseReadinessDecisionItem[];"] if decision is not None else []),
        *(["  runbookItems: ReleaseReadinessRunbookItem[];"] if runbook is not None else []),
        *(
            ["  troubleshootingItems: ReleaseReadinessTroubleshootingItem[];"]
            if troubleshooting is not None
            else []
        ),
        *(["  glossaryItems: ReleaseReadinessGlossaryItem[];"] if glossary is not None else []),
        *(
            ["  evidenceCatalogItems: ReleaseReadinessEvidenceCatalogItem[];"]
            if evidence_catalog is not None
            else []
        ),
        *(
            ["  evidenceGlossaryCrosswalkItems: ReleaseReadinessEvidenceGlossaryCrosswalkItem[];"]
            if evidence_glossary_crosswalk is not None
            else []
        ),
        *(
            ["  coverageMatrixItems: ReleaseReadinessCoverageMatrixItem[];"]
            if coverage_matrix is not None
            else []
        ),
        *(
            ["  acceptanceChecklistItems: ReleaseReadinessAcceptanceChecklistItem[];"]
            if acceptance_checklist is not None
            else []
        ),
        *(
            ["  reviewSequenceItems: ReleaseReadinessReviewSequenceItem[];"]
            if evidence_review_sequence is not None
            else []
        ),
        *(
            ["  escalationMatrixItems: ReleaseReadinessEscalationMatrixItem[];"]
            if evidence_escalation_matrix is not None
            else []
        ),
        *(
            ["  drillScriptItems: ReleaseReadinessDrillScriptItem[];"]
            if evidence_drill_script is not None
            else []
        ),
        *(
            ["  gateDependencyMapItems: ReleaseReadinessGateDependencyMapItem[];"]
            if evidence_gate_dependency_map is not None
            else []
        ),
        *(
            ["  gateFailureTriageItems: ReleaseReadinessGateFailureTriageItem[];"]
            if evidence_gate_failure_triage is not None
            else []
        ),
        *(
            ["  gateReviewerFaqItems: ReleaseReadinessGateReviewerFaqItem[];"]
            if evidence_gate_reviewer_faq is not None
            else []
        ),
        "  blockedScopes: string[];",
        "  redactionFlags: string[];",
        "}",
        "",
        "export const releaseReadiness: ReleaseReadinessStatus = {",
        '  title: "发布就绪",',
        f"  body: {js(f'基于 Phase {latest_phase} 安全门禁索引的只读摘要；仅展示静态 checked-in metadata。')},",
        '  sourceLabel: "来源 docs/release/clawperch-v5-safety-gate-index.json",',
        f"  sourceSchemaVersion: {js(str(index['schemaVersion']))},",
        f"  sourceUpdatedAt: {js(str(index['updatedAt']))},",
        f"  generatedBy: {js(GENERATED_BY)},",
        f"  syncModeLabel: {js(SYNC_MODE_LABEL)},",
        f"  latestGateLabel: {js(f'最新门禁 Phase {latest_phase}')},",
        f"  gateCountLabel: {js(f'安全门禁 {len(gates)} 项')},",
        *(
            [
                f"  historySchemaVersion: {js(str(history['schemaVersion']))},",
                f"  historyUpdatedAt: {js(str(history['updatedAt']))},",
                f"  historyCountLabel: {js(f'发布历史 {len(history_entries)} 项')},",
            ]
            if history is not None
            else []
        ),
        *(
            [
                f"  reviewSchemaVersion: {js(str(review['schemaVersion']))},",
                f"  reviewUpdatedAt: {js(str(review['updatedAt']))},",
                f"  reviewCountLabel: {js(f'发布核对 {len(review_items)} 项')},",
            ]
            if review is not None
            else []
        ),
        *(
            [
                f"  boundarySchemaVersion: {js(str(boundary['schemaVersion']))},",
                f"  boundaryUpdatedAt: {js(str(boundary['updatedAt']))},",
                f"  boundaryCountLabel: {js(f'边界矩阵 {len(boundary_items)} 项')},",
            ]
            if boundary is not None
            else []
        ),
        *(
            [
                f"  handoffSchemaVersion: {js(str(handoff['schemaVersion']))},",
                f"  handoffUpdatedAt: {js(str(handoff['updatedAt']))},",
                f"  handoffCountLabel: {js(f'交接包 {len(handoff_items)} 项')},",
            ]
            if handoff is not None
            else []
        ),
        *(
            [
                f"  riskSchemaVersion: {js(str(risk['schemaVersion']))},",
                f"  riskUpdatedAt: {js(str(risk['updatedAt']))},",
                f"  riskCountLabel: {js(f'风险登记 {len(risk_items)} 项')},",
            ]
            if risk is not None
            else []
        ),
        *(
            [
                f"  decisionSchemaVersion: {js(str(decision['schemaVersion']))},",
                f"  decisionUpdatedAt: {js(str(decision['updatedAt']))},",
                f"  decisionLabel: {js(str(decision['decision']))},",
                f"  decisionCountLabel: {js(f'决策摘要 {len(decision_items)} 项')},",
            ]
            if decision is not None
            else []
        ),
        *(
            [
                f"  runbookSchemaVersion: {js(str(runbook['schemaVersion']))},",
                f"  runbookUpdatedAt: {js(str(runbook['updatedAt']))},",
                f"  runbookCountLabel: {js(f'操作手册 {len(runbook_items)} 项')},",
            ]
            if runbook is not None
            else []
        ),
        *(
            [
                f"  troubleshootingSchemaVersion: {js(str(troubleshooting['schemaVersion']))},",
                f"  troubleshootingUpdatedAt: {js(str(troubleshooting['updatedAt']))},",
                f"  troubleshootingCountLabel: {js(f'排障索引 {len(troubleshooting_items)} 项')},",
            ]
            if troubleshooting is not None
            else []
        ),
        *(
            [
                f"  glossarySchemaVersion: {js(str(glossary['schemaVersion']))},",
                f"  glossaryUpdatedAt: {js(str(glossary['updatedAt']))},",
                f"  glossaryCountLabel: {js(f'术语表 {len(glossary_items)} 项')},",
            ]
            if glossary is not None
            else []
        ),
        *(
            [
                f"  evidenceCatalogSchemaVersion: {js(str(evidence_catalog['schemaVersion']))},",
                f"  evidenceCatalogUpdatedAt: {js(str(evidence_catalog['updatedAt']))},",
                f"  evidenceCatalogCountLabel: {js(f'证据目录 {len(evidence_catalog_items)} 项')},",
            ]
            if evidence_catalog is not None
            else []
        ),
        *(
            [
                f"  evidenceGlossaryCrosswalkSchemaVersion: {js(str(evidence_glossary_crosswalk['schemaVersion']))},",
                f"  evidenceGlossaryCrosswalkUpdatedAt: {js(str(evidence_glossary_crosswalk['updatedAt']))},",
                f"  evidenceGlossaryCrosswalkCountLabel: {js(f'术语交叉索引 {len(evidence_glossary_crosswalk_items)} 项')},",
            ]
            if evidence_glossary_crosswalk is not None
            else []
        ),
        *(
            [
                f"  coverageMatrixSchemaVersion: {js(str(coverage_matrix['schemaVersion']))},",
                f"  coverageMatrixUpdatedAt: {js(str(coverage_matrix['updatedAt']))},",
                f"  coverageMatrixCountLabel: {js(f'覆盖矩阵 {len(coverage_matrix_items)} 项')},",
            ]
            if coverage_matrix is not None
            else []
        ),
        *(
            [
                f"  acceptanceChecklistSchemaVersion: {js(str(acceptance_checklist['schemaVersion']))},",
                f"  acceptanceChecklistUpdatedAt: {js(str(acceptance_checklist['updatedAt']))},",
                f"  acceptanceChecklistCountLabel: {js(f'验收清单 {len(acceptance_checklist_items)} 项')},",
            ]
            if acceptance_checklist is not None
            else []
        ),
        *(
            [
                f"  reviewSequenceSchemaVersion: {js(str(evidence_review_sequence['schemaVersion']))},",
                f"  reviewSequenceUpdatedAt: {js(str(evidence_review_sequence['updatedAt']))},",
                f"  reviewSequenceCountLabel: {js(f'评审顺序 {len(review_sequence_items)} 项')},",
            ]
            if evidence_review_sequence is not None
            else []
        ),
        *(
            [
                f"  escalationMatrixSchemaVersion: {js(str(evidence_escalation_matrix['schemaVersion']))},",
                f"  escalationMatrixUpdatedAt: {js(str(evidence_escalation_matrix['updatedAt']))},",
                f"  escalationMatrixCountLabel: {js(f'升级矩阵 {len(escalation_matrix_items)} 项')},",
            ]
            if evidence_escalation_matrix is not None
            else []
        ),
        *(
            [
                f"  drillScriptSchemaVersion: {js(str(evidence_drill_script['schemaVersion']))},",
                f"  drillScriptUpdatedAt: {js(str(evidence_drill_script['updatedAt']))},",
                f"  drillScriptCountLabel: {js(f'演练脚本 {len(drill_script_items)} 项')},",
            ]
            if evidence_drill_script is not None
            else []
        ),
        *(
            [
                f"  gateDependencyMapSchemaVersion: {js(str(evidence_gate_dependency_map['schemaVersion']))},",
                f"  gateDependencyMapUpdatedAt: {js(str(evidence_gate_dependency_map['updatedAt']))},",
                f"  gateDependencyMapCountLabel: {js(f'门禁依赖 {len(gate_dependency_items)} 项')},",
            ]
            if evidence_gate_dependency_map is not None
            else []
        ),
        *(
            [
                f"  gateFailureTriageSchemaVersion: {js(str(evidence_gate_failure_triage['schemaVersion']))},",
                f"  gateFailureTriageUpdatedAt: {js(str(evidence_gate_failure_triage['updatedAt']))},",
                f"  gateFailureTriageCountLabel: {js(f'失败分诊 {len(gate_failure_triage_items)} 项')},",
            ]
            if evidence_gate_failure_triage is not None
            else []
        ),
        *(
            [
                f"  gateReviewerFaqSchemaVersion: {js(str(evidence_gate_reviewer_faq['schemaVersion']))},",
                f"  gateReviewerFaqUpdatedAt: {js(str(evidence_gate_reviewer_faq['updatedAt']))},",
                f"  gateReviewerFaqCountLabel: {js(f'评审 FAQ {len(gate_reviewer_faq_items)} 项')},",
            ]
            if evidence_gate_reviewer_faq is not None
            else []
        ),
        *render_gate_array(gates),
        *(render_history_array(history_entries) if history is not None else []),
        *(render_review_array(review_items) if review is not None else []),
        *(render_boundary_array(boundary_items) if boundary is not None else []),
        *(render_handoff_array(handoff_items) if handoff is not None else []),
        *(render_risk_array(risk_items) if risk is not None else []),
        *(render_decision_array(decision_items) if decision is not None else []),
        *(render_runbook_array(runbook_items) if runbook is not None else []),
        *(render_troubleshooting_array(troubleshooting_items) if troubleshooting is not None else []),
        *(render_glossary_array(glossary_items) if glossary is not None else []),
        *(
            render_evidence_catalog_array(evidence_catalog_items)
            if evidence_catalog is not None
            else []
        ),
        *(
            render_evidence_glossary_crosswalk_array(evidence_glossary_crosswalk_items)
            if evidence_glossary_crosswalk is not None
            else []
        ),
        *(
            render_coverage_matrix_array(coverage_matrix_items)
            if coverage_matrix is not None
            else []
        ),
        *(
            render_acceptance_checklist_array(acceptance_checklist_items)
            if acceptance_checklist is not None
            else []
        ),
        *(
            render_evidence_review_sequence_array(review_sequence_items)
            if evidence_review_sequence is not None
            else []
        ),
        *(
            render_evidence_escalation_matrix_array(escalation_matrix_items)
            if evidence_escalation_matrix is not None
            else []
        ),
        *(
            render_evidence_drill_script_array(drill_script_items)
            if evidence_drill_script is not None
            else []
        ),
        *(
            render_evidence_gate_dependency_map_array(gate_dependency_items)
            if evidence_gate_dependency_map is not None
            else []
        ),
        *(
            render_evidence_gate_failure_triage_array(gate_failure_triage_items)
            if evidence_gate_failure_triage is not None
            else []
        ),
        *(
            render_evidence_gate_reviewer_faq_array(gate_reviewer_faq_items)
            if evidence_gate_reviewer_faq is not None
            else []
        ),
        *render_array("blockedScopes", blocked_scope_labels(index)),
        *render_array("redactionFlags", redaction_labels(index)),
        "};",
        "",
    ]
    return "\n".join(lines)


def verify_base_metadata(index: dict[str, Any], text: str) -> None:
    gates = gate_rows(index)
    latest_phase = gates[0]["phase"]
    expected_tokens = [
        "Generated by scripts/generate_phase18_release_readiness_metadata.py",
        "Source: docs/release/clawperch-v5-safety-gate-index.json",
        "ReleaseReadinessGate",
        "ReleaseReadinessStatus",
        f"sourceSchemaVersion: {js(str(index['schemaVersion']))}",
        f"sourceUpdatedAt: {js(str(index['updatedAt']))}",
        f"generatedBy: {js(GENERATED_BY)}",
        f"syncModeLabel: {js(SYNC_MODE_LABEL)}",
        f"latestGateLabel: {js(f'最新门禁 Phase {latest_phase}')}",
        f"gateCountLabel: {js(f'安全门禁 {len(gates)} 项')}",
        *[f"phase: {gate['phase']}" for gate in gates],
        *[f"label: {js(str(gate['label']))}" for gate in gates],
        *[f"command: {js(str(gate['command']))}" for gate in gates],
        *blocked_scope_labels(index),
        *redaction_labels(index),
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 18 generated metadata is missing token(s): {', '.join(missing)}")


def verify_history_metadata(history: dict[str, Any], text: str) -> None:
    history_count_label = f"发布历史 {len(history['entries'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-readiness-history.json",
        "ReleaseReadinessHistoryEntry",
        "historySchemaVersion",
        "historyUpdatedAt",
        "historyCountLabel",
        f"historySchemaVersion: {js(str(history['schemaVersion']))}",
        f"historyUpdatedAt: {js(str(history['updatedAt']))}",
        f"historyCountLabel: {js(history_count_label)}",
        *[f"phase: {entry['phase']}" for entry in history["entries"]],
        *[f"label: {js(str(entry['label']))}" for entry in history["entries"]],
        *[f"gateCommand: {js(str(entry['gateCommand']))}" for entry in history["entries"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 19 generated metadata is missing token(s): {', '.join(missing)}")


def verify_review_metadata(review: dict[str, Any], text: str) -> None:
    review_count_label = f"发布核对 {len(review['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-readiness-review.json",
        "ReleaseReadinessReviewItem",
        "reviewSchemaVersion",
        "reviewUpdatedAt",
        "reviewCountLabel",
        f"reviewSchemaVersion: {js(str(review['schemaVersion']))}",
        f"reviewUpdatedAt: {js(str(review['updatedAt']))}",
        f"reviewCountLabel: {js(review_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in review["items"]],
        *[f"label: {js(str(item['label']))}" for item in review["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in review["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 20 generated metadata is missing token(s): {', '.join(missing)}")


def verify_boundary_metadata(boundary: dict[str, Any], text: str) -> None:
    boundary_count_label = f"边界矩阵 {len(boundary['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-readiness-boundary-matrix.json",
        "ReleaseReadinessBoundaryItem",
        "boundarySchemaVersion",
        "boundaryUpdatedAt",
        "boundaryCountLabel",
        f"boundarySchemaVersion: {js(str(boundary['schemaVersion']))}",
        f"boundaryUpdatedAt: {js(str(boundary['updatedAt']))}",
        f"boundaryCountLabel: {js(boundary_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in boundary["items"]],
        *[f"label: {js(str(item['label']))}" for item in boundary["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in boundary["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 21 generated metadata is missing token(s): {', '.join(missing)}")


def verify_handoff_metadata(handoff: dict[str, Any], text: str) -> None:
    handoff_count_label = f"交接包 {len(handoff['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-handoff-packet.json",
        "ReleaseReadinessHandoffItem",
        "handoffSchemaVersion",
        "handoffUpdatedAt",
        "handoffCountLabel",
        f"handoffSchemaVersion: {js(str(handoff['schemaVersion']))}",
        f"handoffUpdatedAt: {js(str(handoff['updatedAt']))}",
        f"handoffCountLabel: {js(handoff_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in handoff["items"]],
        *[f"label: {js(str(item['label']))}" for item in handoff["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in handoff["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 22 generated metadata is missing token(s): {', '.join(missing)}")


def verify_risk_metadata(risk: dict[str, Any], text: str) -> None:
    risk_count_label = f"风险登记 {len(risk['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-risk-register.json",
        "ReleaseReadinessRiskItem",
        "riskSchemaVersion",
        "riskUpdatedAt",
        "riskCountLabel",
        f"riskSchemaVersion: {js(str(risk['schemaVersion']))}",
        f"riskUpdatedAt: {js(str(risk['updatedAt']))}",
        f"riskCountLabel: {js(risk_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in risk["items"]],
        *[f"label: {js(str(item['label']))}" for item in risk["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in risk["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 23 generated metadata is missing token(s): {', '.join(missing)}")


def verify_decision_metadata(decision: dict[str, Any], text: str) -> None:
    decision_count_label = f"决策摘要 {len(decision['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-decision-summary.json",
        "ReleaseReadinessDecisionItem",
        "decisionSchemaVersion",
        "decisionUpdatedAt",
        "decisionLabel",
        "decisionCountLabel",
        f"decisionSchemaVersion: {js(str(decision['schemaVersion']))}",
        f"decisionUpdatedAt: {js(str(decision['updatedAt']))}",
        f"decisionLabel: {js(str(decision['decision']))}",
        f"decisionCountLabel: {js(decision_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in decision["items"]],
        *[f"label: {js(str(item['label']))}" for item in decision["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in decision["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 24 generated metadata is missing token(s): {', '.join(missing)}")


def verify_runbook_metadata(runbook: dict[str, Any], text: str) -> None:
    runbook_count_label = f"操作手册 {len(runbook['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-operator-runbook.json",
        "ReleaseReadinessRunbookItem",
        "runbookSchemaVersion",
        "runbookUpdatedAt",
        "runbookCountLabel",
        f"runbookSchemaVersion: {js(str(runbook['schemaVersion']))}",
        f"runbookUpdatedAt: {js(str(runbook['updatedAt']))}",
        f"runbookCountLabel: {js(runbook_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in runbook["items"]],
        *[f"label: {js(str(item['label']))}" for item in runbook["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in runbook["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 25 generated metadata is missing token(s): {', '.join(missing)}")


def verify_troubleshooting_metadata(troubleshooting: dict[str, Any], text: str) -> None:
    troubleshooting_count_label = f"排障索引 {len(troubleshooting['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-troubleshooting-index.json",
        "ReleaseReadinessTroubleshootingItem",
        "troubleshootingSchemaVersion",
        "troubleshootingUpdatedAt",
        "troubleshootingCountLabel",
        f"troubleshootingSchemaVersion: {js(str(troubleshooting['schemaVersion']))}",
        f"troubleshootingUpdatedAt: {js(str(troubleshooting['updatedAt']))}",
        f"troubleshootingCountLabel: {js(troubleshooting_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in troubleshooting["items"]],
        *[f"label: {js(str(item['label']))}" for item in troubleshooting["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in troubleshooting["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 26 generated metadata is missing token(s): {', '.join(missing)}")


def verify_glossary_metadata(glossary: dict[str, Any], text: str) -> None:
    glossary_count_label = f"术语表 {len(glossary['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-readiness-glossary.json",
        "ReleaseReadinessGlossaryItem",
        "glossarySchemaVersion",
        "glossaryUpdatedAt",
        "glossaryCountLabel",
        f"glossarySchemaVersion: {js(str(glossary['schemaVersion']))}",
        f"glossaryUpdatedAt: {js(str(glossary['updatedAt']))}",
        f"glossaryCountLabel: {js(glossary_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in glossary["items"]],
        *[f"term: {js(str(item['term']))}" for item in glossary["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in glossary["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 27 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_catalog_metadata(evidence_catalog: dict[str, Any], text: str) -> None:
    evidence_catalog_count_label = f"证据目录 {len(evidence_catalog['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-catalog.json",
        "ReleaseReadinessEvidenceCatalogItem",
        "evidenceCatalogSchemaVersion",
        "evidenceCatalogUpdatedAt",
        "evidenceCatalogCountLabel",
        f"evidenceCatalogSchemaVersion: {js(str(evidence_catalog['schemaVersion']))}",
        f"evidenceCatalogUpdatedAt: {js(str(evidence_catalog['updatedAt']))}",
        f"evidenceCatalogCountLabel: {js(evidence_catalog_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in evidence_catalog["items"]],
        *[f"label: {js(str(item['label']))}" for item in evidence_catalog["items"]],
        *[f"artifactPath: {js(str(item['artifactPath']))}" for item in evidence_catalog["items"]],
        *[f"evidenceCommand: {js(str(item['evidenceCommand']))}" for item in evidence_catalog["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 28 generated metadata is missing token(s): {', '.join(missing)}")


def verify_coverage_matrix_metadata(coverage_matrix: dict[str, Any], text: str) -> None:
    coverage_matrix_count_label = f"覆盖矩阵 {len(coverage_matrix['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-coverage-matrix.json",
        "ReleaseReadinessCoverageMatrixItem",
        "coverageMatrixSchemaVersion",
        "coverageMatrixUpdatedAt",
        "coverageMatrixCountLabel",
        f"coverageMatrixSchemaVersion: {js(str(coverage_matrix['schemaVersion']))}",
        f"coverageMatrixUpdatedAt: {js(str(coverage_matrix['updatedAt']))}",
        f"coverageMatrixCountLabel: {js(coverage_matrix_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in coverage_matrix["items"]],
        *[f"label: {js(str(item['label']))}" for item in coverage_matrix["items"]],
        *[f"coveredBoundary: {js(str(item['coveredBoundary']))}" for item in coverage_matrix["items"]],
        *[f"reviewerCheck: {js(str(item['reviewerCheck']))}" for item in coverage_matrix["items"]],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 29 generated metadata is missing token(s): {', '.join(missing)}")


def verify_acceptance_checklist_metadata(acceptance_checklist: dict[str, Any], text: str) -> None:
    acceptance_checklist_count_label = f"验收清单 {len(acceptance_checklist['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-acceptance-checklist.json",
        "ReleaseReadinessAcceptanceChecklistItem",
        "acceptanceChecklistSchemaVersion",
        "acceptanceChecklistUpdatedAt",
        "acceptanceChecklistCountLabel",
        f"acceptanceChecklistSchemaVersion: {js(str(acceptance_checklist['schemaVersion']))}",
        f"acceptanceChecklistUpdatedAt: {js(str(acceptance_checklist['updatedAt']))}",
        f"acceptanceChecklistCountLabel: {js(acceptance_checklist_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in acceptance_checklist["items"]],
        *[f"label: {js(str(item['label']))}" for item in acceptance_checklist["items"]],
        *[
            f"coverageMatrixItemId: {js(str(item['coverageMatrixItemId']))}"
            for item in acceptance_checklist["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 30 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_review_sequence_metadata(review_sequence: dict[str, Any], text: str) -> None:
    review_sequence_count_label = f"评审顺序 {len(review_sequence['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-review-sequence.json",
        "ReleaseReadinessReviewSequenceItem",
        "reviewSequenceSchemaVersion",
        "reviewSequenceUpdatedAt",
        "reviewSequenceCountLabel",
        f"reviewSequenceSchemaVersion: {js(str(review_sequence['schemaVersion']))}",
        f"reviewSequenceUpdatedAt: {js(str(review_sequence['updatedAt']))}",
        f"reviewSequenceCountLabel: {js(review_sequence_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in review_sequence["items"]],
        *[f"label: {js(str(item['label']))}" for item in review_sequence["items"]],
        *[
            f"acceptanceChecklistItemId: {js(str(item['acceptanceChecklistItemId']))}"
            for item in review_sequence["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 31 generated metadata is missing token(s): {', '.join(missing)}")



def verify_evidence_escalation_matrix_metadata(escalation_matrix: dict[str, Any], text: str) -> None:
    escalation_matrix_count_label = f"升级矩阵 {len(escalation_matrix['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-escalation-matrix.json",
        "ReleaseReadinessEscalationMatrixItem",
        "escalationMatrixSchemaVersion",
        "escalationMatrixUpdatedAt",
        "escalationMatrixCountLabel",
        f"escalationMatrixSchemaVersion: {js(str(escalation_matrix['schemaVersion']))}",
        f"escalationMatrixUpdatedAt: {js(str(escalation_matrix['updatedAt']))}",
        f"escalationMatrixCountLabel: {js(escalation_matrix_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in escalation_matrix["items"]],
        *[f"label: {js(str(item['label']))}" for item in escalation_matrix["items"]],
        *[
            f"reviewSequenceItemId: {js(str(item['reviewSequenceItemId']))}"
            for item in escalation_matrix["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 32 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_drill_script_metadata(drill_script: dict[str, Any], text: str) -> None:
    drill_script_count_label = f"演练脚本 {len(drill_script['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-drill-script.json",
        "ReleaseReadinessDrillScriptItem",
        "drillScriptSchemaVersion",
        "drillScriptUpdatedAt",
        "drillScriptCountLabel",
        f"drillScriptSchemaVersion: {js(str(drill_script['schemaVersion']))}",
        f"drillScriptUpdatedAt: {js(str(drill_script['updatedAt']))}",
        f"drillScriptCountLabel: {js(drill_script_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in drill_script["items"]],
        *[f"label: {js(str(item['label']))}" for item in drill_script["items"]],
        *[
            f"escalationMatrixItemId: {js(str(item['escalationMatrixItemId']))}"
            for item in drill_script["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 33 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_gate_dependency_map_metadata(dependency_map: dict[str, Any], text: str) -> None:
    dependency_count_label = f"门禁依赖 {len(dependency_map['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-gate-dependency-map.json",
        "ReleaseReadinessGateDependencyMapItem",
        "gateDependencyMapSchemaVersion",
        "gateDependencyMapUpdatedAt",
        "gateDependencyMapCountLabel",
        f"gateDependencyMapSchemaVersion: {js(str(dependency_map['schemaVersion']))}",
        f"gateDependencyMapUpdatedAt: {js(str(dependency_map['updatedAt']))}",
        f"gateDependencyMapCountLabel: {js(dependency_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in dependency_map["items"]],
        *[f"label: {js(str(item['label']))}" for item in dependency_map["items"]],
        *[
            f"drillScriptItemId: {js(str(item['drillScriptItemId']))}"
            for item in dependency_map["items"]
        ],
        *[
            f"primaryGateCommand: {js(str(item['primaryGateCommand']))}"
            for item in dependency_map["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 34 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_gate_failure_triage_metadata(triage: dict[str, Any], text: str) -> None:
    triage_count_label = f"失败分诊 {len(triage['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-gate-failure-triage.json",
        "ReleaseReadinessGateFailureTriageItem",
        "gateFailureTriageSchemaVersion",
        "gateFailureTriageUpdatedAt",
        "gateFailureTriageCountLabel",
        f"gateFailureTriageSchemaVersion: {js(str(triage['schemaVersion']))}",
        f"gateFailureTriageUpdatedAt: {js(str(triage['updatedAt']))}",
        f"gateFailureTriageCountLabel: {js(triage_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in triage["items"]],
        *[f"label: {js(str(item['label']))}" for item in triage["items"]],
        *[
            f"gateDependencyMapItemId: {js(str(item['gateDependencyMapItemId']))}"
            for item in triage["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 35 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_gate_reviewer_faq_metadata(faq: dict[str, Any], text: str) -> None:
    faq_count_label = f"评审 FAQ {len(faq['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-gate-reviewer-faq.json",
        "ReleaseReadinessGateReviewerFaqItem",
        "gateReviewerFaqSchemaVersion",
        "gateReviewerFaqUpdatedAt",
        "gateReviewerFaqCountLabel",
        f"gateReviewerFaqSchemaVersion: {js(str(faq['schemaVersion']))}",
        f"gateReviewerFaqUpdatedAt: {js(str(faq['updatedAt']))}",
        f"gateReviewerFaqCountLabel: {js(faq_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in faq["items"]],
        *[f"label: {js(str(item['label']))}" for item in faq["items"]],
        *[
            f"gateFailureTriageItemId: {js(str(item['gateFailureTriageItemId']))}"
            for item in faq["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 36 generated metadata is missing token(s): {', '.join(missing)}")


def verify_evidence_glossary_crosswalk_metadata(crosswalk: dict[str, Any], text: str) -> None:
    crosswalk_count_label = f"术语交叉索引 {len(crosswalk['items'])} 项"
    expected_tokens = [
        "Source: docs/release/clawperch-v5-release-evidence-glossary-crosswalk.json",
        "ReleaseReadinessEvidenceGlossaryCrosswalkItem",
        "evidenceGlossaryCrosswalkSchemaVersion",
        "evidenceGlossaryCrosswalkUpdatedAt",
        "evidenceGlossaryCrosswalkCountLabel",
        f"evidenceGlossaryCrosswalkSchemaVersion: {js(str(crosswalk['schemaVersion']))}",
        f"evidenceGlossaryCrosswalkUpdatedAt: {js(str(crosswalk['updatedAt']))}",
        f"evidenceGlossaryCrosswalkCountLabel: {js(crosswalk_count_label)}",
        *[f"id: {js(str(item['id']))}" for item in crosswalk["items"]],
        *[f"label: {js(str(item['label']))}" for item in crosswalk["items"]],
        *[
            f"glossaryTermId: {js(str(item['glossaryTermId']))}"
            for item in crosswalk["items"]
        ],
        *[
            f"evidenceCatalogItemId: {js(str(item['evidenceCatalogItemId']))}"
            for item in crosswalk["items"]
        ],
        *[
            f"crosswalkOrder: {item['crosswalkOrder']}"
            for item in crosswalk["items"]
        ],
    ]
    missing = [token for token in expected_tokens if token not in text]
    if missing:
        raise AssertionError(f"Phase 37 generated metadata is missing token(s): {', '.join(missing)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Settings release-readiness static metadata.")
    parser.add_argument("--check", action="store_true", help="Fail when generated metadata differs from the file.")
    parser.add_argument(
        "--include-history",
        action="store_true",
        help="Include the optional Phase 19 release-readiness history snapshot.",
    )
    parser.add_argument(
        "--include-review",
        action="store_true",
        help="Include the optional Phase 20 release-readiness review checklist.",
    )
    parser.add_argument(
        "--include-boundary",
        action="store_true",
        help="Include the optional Phase 21 release-readiness boundary matrix.",
    )
    parser.add_argument(
        "--include-handoff",
        action="store_true",
        help="Include the optional Phase 22 release handoff packet.",
    )
    parser.add_argument(
        "--include-risk",
        action="store_true",
        help="Include the optional Phase 23 release risk register.",
    )
    parser.add_argument(
        "--include-decision",
        action="store_true",
        help="Include the optional Phase 24 release decision summary.",
    )
    parser.add_argument(
        "--include-runbook",
        action="store_true",
        help="Include the optional Phase 25 release operator runbook.",
    )
    parser.add_argument(
        "--include-troubleshooting",
        action="store_true",
        help="Include the optional Phase 26 release troubleshooting index.",
    )
    parser.add_argument(
        "--include-glossary",
        action="store_true",
        help="Include the optional Phase 27 release readiness glossary.",
    )
    parser.add_argument(
        "--include-evidence-catalog",
        action="store_true",
        help="Include the optional Phase 28 release evidence catalog.",
    )
    parser.add_argument(
        "--include-coverage-matrix",
        action="store_true",
        help="Include the optional Phase 29 release evidence coverage matrix.",
    )
    parser.add_argument(
        "--include-acceptance-checklist",
        action="store_true",
        help="Include the optional Phase 30 release evidence acceptance checklist.",
    )
    parser.add_argument(
        "--include-evidence-review-sequence",
        action="store_true",
        help="Include the optional Phase 31 release evidence review sequence.",
    )
    parser.add_argument(
        "--include-evidence-escalation-matrix",
        action="store_true",
        help="Include the optional Phase 32 release evidence escalation matrix.",
    )
    parser.add_argument(
        "--include-evidence-drill-script",
        action="store_true",
        help="Include the optional Phase 33 release evidence drill script.",
    )
    parser.add_argument(
        "--include-evidence-gate-dependency-map",
        action="store_true",
        help="Include the optional Phase 34 release evidence gate dependency map.",
    )
    parser.add_argument(
        "--include-evidence-gate-failure-triage",
        action="store_true",
        help="Include the optional Phase 35 release evidence gate failure triage guide.",
    )
    parser.add_argument(
        "--include-evidence-gate-reviewer-faq",
        action="store_true",
        help="Include the optional Phase 36 release evidence gate reviewer FAQ.",
    )
    parser.add_argument(
        "--include-evidence-glossary-crosswalk",
        action="store_true",
        help="Include the optional Phase 37 release evidence glossary crosswalk.",
    )
    args = parser.parse_args()
    if args.include_review and not args.include_history:
        raise SystemExit("--include-review requires --include-history")
    if args.include_boundary and not args.include_review:
        raise SystemExit("--include-boundary requires --include-history --include-review")
    if args.include_handoff and not args.include_boundary:
        raise SystemExit("--include-handoff requires --include-history --include-review --include-boundary")
    if args.include_risk and not args.include_handoff:
        raise SystemExit("--include-risk requires --include-history --include-review --include-boundary --include-handoff")
    if args.include_decision and not args.include_risk:
        raise SystemExit(
            "--include-decision requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk"
        )
    if args.include_runbook and not args.include_decision:
        raise SystemExit(
            "--include-runbook requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision"
        )
    if args.include_troubleshooting and not args.include_runbook:
        raise SystemExit(
            "--include-troubleshooting requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision --include-runbook"
        )
    if args.include_glossary and not args.include_troubleshooting:
        raise SystemExit(
            "--include-glossary requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting"
        )
    if args.include_evidence_catalog and not args.include_glossary:
        raise SystemExit(
            "--include-evidence-catalog requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary"
        )
    if args.include_coverage_matrix and not args.include_evidence_catalog:
        raise SystemExit(
            "--include-coverage-matrix requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog"
        )
    if args.include_acceptance_checklist and not args.include_coverage_matrix:
        raise SystemExit(
            "--include-acceptance-checklist requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix"
        )
    if args.include_evidence_review_sequence and not args.include_acceptance_checklist:
        raise SystemExit(
            "--include-evidence-review-sequence requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist"
        )
    if args.include_evidence_escalation_matrix and not args.include_evidence_review_sequence:
        raise SystemExit(
            "--include-evidence-escalation-matrix requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist "
            "--include-evidence-review-sequence"
        )
    if args.include_evidence_drill_script and not args.include_evidence_escalation_matrix:
        raise SystemExit(
            "--include-evidence-drill-script requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist "
            "--include-evidence-review-sequence --include-evidence-escalation-matrix"
        )
    if args.include_evidence_gate_dependency_map and not args.include_evidence_drill_script:
        raise SystemExit(
            "--include-evidence-gate-dependency-map requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist "
            "--include-evidence-review-sequence --include-evidence-escalation-matrix "
            "--include-evidence-drill-script"
        )
    if args.include_evidence_gate_failure_triage and not args.include_evidence_gate_dependency_map:
        raise SystemExit(
            "--include-evidence-gate-failure-triage requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist "
            "--include-evidence-review-sequence --include-evidence-escalation-matrix "
            "--include-evidence-drill-script --include-evidence-gate-dependency-map"
        )
    if args.include_evidence_gate_reviewer_faq and not args.include_evidence_gate_failure_triage:
        raise SystemExit(
            "--include-evidence-gate-reviewer-faq requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog --include-coverage-matrix --include-acceptance-checklist "
            "--include-evidence-review-sequence --include-evidence-escalation-matrix "
            "--include-evidence-drill-script --include-evidence-gate-dependency-map "
            "--include-evidence-gate-failure-triage"
        )
    if args.include_evidence_glossary_crosswalk and not args.include_evidence_catalog:
        raise SystemExit(
            "--include-evidence-glossary-crosswalk requires --include-history --include-review "
            "--include-boundary --include-handoff --include-risk --include-decision "
            "--include-runbook --include-troubleshooting --include-glossary "
            "--include-evidence-catalog"
        )

    index = read_index()
    history = read_history(index) if args.include_history else None
    review = read_review(index, history) if args.include_review and history is not None else None
    boundary = (
        read_boundary(index, history, review)
        if args.include_boundary and history is not None and review is not None
        else None
    )
    handoff = (
        read_handoff(index, history, review, boundary)
        if args.include_handoff and history is not None and review is not None and boundary is not None
        else None
    )
    risk = (
        read_risk(index, history, review, boundary, handoff)
        if args.include_risk
        and history is not None
        and review is not None
        and boundary is not None
        and handoff is not None
        else None
    )
    decision = (
        read_decision(index, history, review, boundary, handoff, risk)
        if args.include_decision
        and history is not None
        and review is not None
        and boundary is not None
        and handoff is not None
        and risk is not None
        else None
    )
    runbook = (
        read_runbook(index, history, review, boundary, handoff, risk, decision)
        if args.include_runbook
        and history is not None
        and review is not None
        and boundary is not None
        and handoff is not None
        and risk is not None
        and decision is not None
        else None
    )
    troubleshooting = (
        read_troubleshooting(index, history, review, boundary, handoff, risk, decision, runbook)
        if args.include_troubleshooting
        and history is not None
        and review is not None
        and boundary is not None
        and handoff is not None
        and risk is not None
        and decision is not None
        and runbook is not None
        else None
    )
    glossary = (
        read_glossary(index, history, review, boundary, handoff, risk, decision, runbook, troubleshooting)
        if args.include_glossary
        and history is not None
        and review is not None
        and boundary is not None
        and handoff is not None
        and risk is not None
        and decision is not None
        and runbook is not None
        and troubleshooting is not None
        else None
    )
    evidence_catalog = (
        read_evidence_catalog(
            index,
            history,
            review,
            boundary,
            handoff,
            risk,
            decision,
            runbook,
            troubleshooting,
            glossary,
        )
        if args.include_evidence_catalog
        and history is not None
        and review is not None
        and boundary is not None
        and handoff is not None
        and risk is not None
        and decision is not None
        and runbook is not None
        and troubleshooting is not None
        and glossary is not None
        else None
    )
    coverage_matrix = (
        read_coverage_matrix(index, boundary, glossary, evidence_catalog)
        if args.include_coverage_matrix
        and boundary is not None
        and glossary is not None
        and evidence_catalog is not None
        else None
    )
    acceptance_checklist = (
        read_acceptance_checklist(index, evidence_catalog, coverage_matrix)
        if args.include_acceptance_checklist
        and evidence_catalog is not None
        and coverage_matrix is not None
        else None
    )
    evidence_review_sequence = (
        read_evidence_review_sequence(index, acceptance_checklist)
        if args.include_evidence_review_sequence and acceptance_checklist is not None
        else None
    )
    evidence_escalation_matrix = (
        read_evidence_escalation_matrix(index, evidence_review_sequence)
        if args.include_evidence_escalation_matrix and evidence_review_sequence is not None
        else None
    )
    evidence_drill_script = (
        read_evidence_drill_script(index, evidence_escalation_matrix)
        if args.include_evidence_drill_script and evidence_escalation_matrix is not None
        else None
    )
    evidence_gate_dependency_map = (
        read_evidence_gate_dependency_map(index, evidence_drill_script)
        if args.include_evidence_gate_dependency_map and evidence_drill_script is not None
        else None
    )
    evidence_gate_failure_triage = (
        read_evidence_gate_failure_triage(index, evidence_gate_dependency_map)
        if args.include_evidence_gate_failure_triage and evidence_gate_dependency_map is not None
        else None
    )
    evidence_gate_reviewer_faq = (
        read_evidence_gate_reviewer_faq(index, evidence_gate_failure_triage)
        if args.include_evidence_gate_reviewer_faq and evidence_gate_failure_triage is not None
        else None
    )
    evidence_glossary_crosswalk = (
        read_evidence_glossary_crosswalk(index, glossary, evidence_catalog)
        if args.include_evidence_glossary_crosswalk
        and glossary is not None
        and evidence_catalog is not None
        else None
    )
    rendered = render_metadata(
        index,
        history,
        review,
        boundary,
        handoff,
        risk,
        decision,
        runbook,
        troubleshooting,
        glossary,
        evidence_catalog,
        coverage_matrix,
        acceptance_checklist,
        evidence_review_sequence,
        evidence_escalation_matrix,
        evidence_drill_script,
        evidence_gate_dependency_map,
        evidence_gate_failure_triage,
        evidence_gate_reviewer_faq,
        evidence_glossary_crosswalk,
    )
    if args.check:
        current = OUTPUT.read_text(encoding="utf-8") if OUTPUT.is_file() else ""
        if not args.include_history:
            verify_base_metadata(index, current)
            print("Phase 18 release-readiness metadata base fields are synchronized.")
            return 0
        if not args.include_review and history is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            print("Phase 18 release-readiness metadata with Phase 19 history is synchronized.")
            return 0
        if not args.include_boundary and review is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            print("Phase 18 release-readiness metadata with Phase 19 history and Phase 20 review is synchronized.")
            return 0
        if not args.include_handoff and boundary is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, and Phase 21 boundary matrix is synchronized."
            )
            return 0
        if not args.include_risk and handoff is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, and Phase 22 handoff packet is synchronized."
            )
            return 0
        if not args.include_decision and risk is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "and Phase 23 risk register is synchronized."
            )
            return 0
        if not args.include_runbook and decision is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, and Phase 24 decision summary is synchronized."
            )
            return 0
        if troubleshooting is None and runbook is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook is synchronized."
            )
            return 0
        if glossary is None and troubleshooting is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, Phase 25 operator "
                "runbook, and Phase 26 troubleshooting index is synchronized."
            )
            return 0
        if evidence_catalog is None and glossary is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary is synchronized."
            )
            return 0
        if coverage_matrix is None and evidence_glossary_crosswalk is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_evidence_glossary_crosswalk_metadata(evidence_glossary_crosswalk, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 37 evidence glossary crosswalk is synchronized."
            )
            return 0
        if coverage_matrix is None and evidence_catalog is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, "
                "Phase 27 glossary, and Phase 28 evidence catalog is synchronized."
            )
            return 0
        if acceptance_checklist is None and coverage_matrix is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix is synchronized."
            )
            return 0
        if evidence_review_sequence is None and acceptance_checklist is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, and Phase 30 acceptance checklist is synchronized."
            )
            return 0
        if evidence_escalation_matrix is None and evidence_review_sequence is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, Phase 30 acceptance checklist, and "
                "Phase 31 review sequence is synchronized."
            )
            return 0
        if evidence_drill_script is None and evidence_escalation_matrix is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
            verify_evidence_escalation_matrix_metadata(evidence_escalation_matrix, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, Phase 30 acceptance checklist, "
                "Phase 31 review sequence, and Phase 32 escalation matrix is synchronized."
            )
            return 0
        if evidence_gate_dependency_map is None and evidence_drill_script is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
            verify_evidence_escalation_matrix_metadata(evidence_escalation_matrix, current)
            verify_evidence_drill_script_metadata(evidence_drill_script, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, Phase 30 acceptance checklist, "
                "Phase 31 review sequence, Phase 32 escalation matrix, and "
                "Phase 33 drill script is synchronized."
            )
            return 0
        if evidence_gate_failure_triage is None and evidence_gate_dependency_map is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
            verify_evidence_escalation_matrix_metadata(evidence_escalation_matrix, current)
            verify_evidence_drill_script_metadata(evidence_drill_script, current)
            verify_evidence_gate_dependency_map_metadata(evidence_gate_dependency_map, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, Phase 30 acceptance checklist, "
                "Phase 31 review sequence, Phase 32 escalation matrix, "
                "Phase 33 drill script, and Phase 34 gate dependency map is synchronized."
            )
            return 0
        if evidence_gate_reviewer_faq is None and evidence_gate_failure_triage is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
            verify_evidence_escalation_matrix_metadata(evidence_escalation_matrix, current)
            verify_evidence_drill_script_metadata(evidence_drill_script, current)
            verify_evidence_gate_dependency_map_metadata(evidence_gate_dependency_map, current)
            verify_evidence_gate_failure_triage_metadata(evidence_gate_failure_triage, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, Phase 30 acceptance checklist, "
                "Phase 31 review sequence, Phase 32 escalation matrix, "
                "Phase 33 drill script, Phase 34 gate dependency map, and "
                "Phase 35 gate failure triage is synchronized."
            )
            return 0
        if evidence_glossary_crosswalk is None and evidence_gate_reviewer_faq is not None:
            verify_base_metadata(index, current)
            verify_history_metadata(history, current)
            verify_review_metadata(review, current)
            verify_boundary_metadata(boundary, current)
            verify_handoff_metadata(handoff, current)
            verify_risk_metadata(risk, current)
            verify_decision_metadata(decision, current)
            verify_runbook_metadata(runbook, current)
            verify_troubleshooting_metadata(troubleshooting, current)
            verify_glossary_metadata(glossary, current)
            verify_evidence_catalog_metadata(evidence_catalog, current)
            verify_coverage_matrix_metadata(coverage_matrix, current)
            verify_acceptance_checklist_metadata(acceptance_checklist, current)
            verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
            verify_evidence_escalation_matrix_metadata(evidence_escalation_matrix, current)
            verify_evidence_drill_script_metadata(evidence_drill_script, current)
            verify_evidence_gate_dependency_map_metadata(evidence_gate_dependency_map, current)
            verify_evidence_gate_failure_triage_metadata(evidence_gate_failure_triage, current)
            verify_evidence_gate_reviewer_faq_metadata(evidence_gate_reviewer_faq, current)
            print(
                "Phase 18 release-readiness metadata with Phase 19 history, "
                "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
                "Phase 23 risk register, Phase 24 decision summary, and "
                "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
                "Phase 27 glossary, Phase 28 evidence catalog, and "
                "Phase 29 coverage matrix, Phase 30 acceptance checklist, "
                "Phase 31 review sequence, Phase 32 escalation matrix, "
                "Phase 33 drill script, Phase 34 gate dependency map, "
                "Phase 35 gate failure triage, and Phase 36 gate reviewer FAQ is synchronized."
            )
            return 0
        if current != rendered:
            raise SystemExit(
                "releaseReadiness.ts is out of sync; run the Phase 18 metadata generator "
                "with --include-history --include-review --include-boundary "
                "--include-handoff --include-risk --include-decision "
                "--include-runbook --include-troubleshooting --include-glossary "
                "--include-evidence-catalog --include-coverage-matrix "
                "--include-acceptance-checklist --include-evidence-review-sequence "
                "--include-evidence-escalation-matrix --include-evidence-drill-script "
                "--include-evidence-gate-dependency-map --include-evidence-gate-failure-triage "
                "--include-evidence-gate-reviewer-faq --include-evidence-glossary-crosswalk."
            )
        verify_decision_metadata(decision, current)
        verify_runbook_metadata(runbook, current)
        verify_troubleshooting_metadata(troubleshooting, current)
        verify_glossary_metadata(glossary, current)
        verify_evidence_catalog_metadata(evidence_catalog, current)
        verify_coverage_matrix_metadata(coverage_matrix, current)
        verify_acceptance_checklist_metadata(acceptance_checklist, current)
        verify_evidence_review_sequence_metadata(evidence_review_sequence, current)
        verify_evidence_escalation_matrix_metadata(evidence_escalation_matrix, current)
        verify_evidence_drill_script_metadata(evidence_drill_script, current)
        verify_evidence_gate_dependency_map_metadata(evidence_gate_dependency_map, current)
        verify_evidence_gate_failure_triage_metadata(evidence_gate_failure_triage, current)
        verify_evidence_gate_reviewer_faq_metadata(evidence_gate_reviewer_faq, current)
        verify_evidence_glossary_crosswalk_metadata(evidence_glossary_crosswalk, current)
        print(
            "Phase 18 release-readiness metadata with Phase 19 history, "
            "Phase 20 review, Phase 21 boundary matrix, Phase 22 handoff packet, "
            "Phase 23 risk register, Phase 24 decision summary, and "
            "Phase 25 operator runbook, Phase 26 troubleshooting index, and "
            "Phase 27 glossary, Phase 28 evidence catalog, and "
            "Phase 29 coverage matrix, Phase 30 acceptance checklist, "
            "Phase 31 review sequence, Phase 32 escalation matrix, "
            "Phase 33 drill script, Phase 34 gate dependency map, and "
            "Phase 35 gate failure triage, Phase 36 gate reviewer FAQ, and "
            "Phase 37 evidence glossary crosswalk is synchronized."
        )
        return 0

    OUTPUT.write_text(rendered, encoding="utf-8")
    print(f"Wrote {OUTPUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
