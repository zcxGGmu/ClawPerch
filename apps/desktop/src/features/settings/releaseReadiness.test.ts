import { describe, expect, it } from "vitest";

import { releaseReadiness } from "./releaseReadiness";

describe("releaseReadiness generated metadata", () => {
  it("records deterministic offline sync provenance", () => {
    expect(releaseReadiness.sourceSchemaVersion).toBe("clawperch.safety-gate-index.v1");
    expect(releaseReadiness.sourceUpdatedAt).toBe("2026-07-26");
    expect(releaseReadiness.generatedBy).toBe("scripts/generate_phase18_release_readiness_metadata.py");
    expect(releaseReadiness.syncModeLabel).toBe(
      "静态同步版本 clawperch.release-readiness.generated.v1",
    );
  });

  it("keeps gate commands synchronized with the indexed safety chain", () => {
    expect(releaseReadiness.gates.map((gate) => gate.command)).toEqual([
      "pnpm verify:phase16-safety-index-gate",
      "pnpm verify:phase15-safety-handoff-gate",
      "pnpm verify:phase14-safety-chain-gate",
      "pnpm verify:phase13-ci-safety-refresh-gate",
      "pnpm verify:phase12-safety-manifest-gate",
      "pnpm verify:phase11-age-retention-gate",
      "pnpm verify:phase10-ci-gate",
      "pnpm verify:phase9-diagnostics-gate",
      "pnpm verify:phase8-release-gate",
    ]);
  });

  it("records sanitized release-readiness history provenance", () => {
    expect(releaseReadiness.historySchemaVersion).toBe(
      "clawperch.release-readiness-history.v1",
    );
    expect(releaseReadiness.historyCountLabel).toBe("发布历史 11 项");
    expect(releaseReadiness.historyEntries.map((entry) => entry.phase)).toEqual([
      18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8,
    ]);
    expect(releaseReadiness.historyEntries).toEqual([
      {
        phase: 18,
        label: "Phase 18 / Release readiness metadata sync",
        category: "static-metadata-sync",
        checkpoint: "222c145 feat: 同步 Phase 18 发布就绪元数据",
        gateCommand: "pnpm verify:phase18-release-readiness-sync-gate",
        status: "complete",
      },
      {
        phase: 17,
        label: "Phase 17 / Settings release readiness panel",
        category: "read-only-settings-ui",
        checkpoint: "368fa65 feat: 添加 Phase 17 发布就绪面板",
        gateCommand: "pnpm verify:phase17-release-readiness-gate",
        status: "complete",
      },
      {
        phase: 16,
        label: "Phase 16 / Safety gate index",
        category: "release-hardening",
        checkpoint: "32e40ae test: 添加 Phase 16 安全门禁索引一致性",
        gateCommand: "pnpm verify:phase16-safety-index-gate",
        status: "complete",
      },
      {
        phase: 15,
        label: "Phase 15 / Safety handoff freshness",
        category: "handoff-freshness",
        checkpoint: "e9f9895 test: 添加 Phase 15 安全交接新鲜度门禁",
        gateCommand: "pnpm verify:phase15-safety-handoff-gate",
        status: "complete",
      },
      {
        phase: 14,
        label: "Phase 14 / Safety evidence chain",
        category: "evidence-chain",
        checkpoint: "a55581c test: 对齐 Phase 14 安全门禁证据链",
        gateCommand: "pnpm verify:phase14-safety-chain-gate",
        status: "complete",
      },
      {
        phase: 13,
        label: "Phase 13 / CI safety refresh",
        category: "ci-wiring",
        checkpoint: "c1ba964 ci: 刷新 Phase 13 安全门禁链路",
        gateCommand: "pnpm verify:phase13-ci-safety-refresh-gate",
        status: "complete",
      },
      {
        phase: 12,
        label: "Phase 12 / Safety manifest",
        category: "sanitized-evidence",
        checkpoint: "1a7f71d feat: 添加 Phase 12 安全门禁证据清单",
        gateCommand: "pnpm verify:phase12-safety-manifest-gate",
        status: "complete",
      },
      {
        phase: 11,
        label: "Phase 11 / Age retention",
        category: "diagnostic-retention",
        checkpoint: "533dcf9 feat: 添加 Phase 11 诊断年龄保留策略",
        gateCommand: "pnpm verify:phase11-age-retention-gate",
        status: "complete",
      },
      {
        phase: 10,
        label: "Phase 10 / CI gate",
        category: "ci-release-gate",
        checkpoint: "81ba141 ci: 添加 Phase 10 发布门禁自动化",
        gateCommand: "pnpm verify:phase10-ci-gate",
        status: "complete",
      },
      {
        phase: 9,
        label: "Phase 9 / Diagnostic retention",
        category: "diagnostic-status",
        checkpoint: "ff51673 feat: 添加诊断保留发布门禁",
        gateCommand: "pnpm verify:phase9-diagnostics-gate",
        status: "complete",
      },
      {
        phase: 8,
        label: "Phase 8 / Read-only real-source release gate",
        category: "read-only-real-source",
        checkpoint: "493a086 test: 巩固 Phase 8 真实来源发布门禁",
        gateCommand: "pnpm verify:phase8-release-gate",
        status: "complete",
      },
    ]);
    expect(releaseReadiness.historyEntries[0]).toEqual(
      expect.objectContaining({
        label: "Phase 18 / Release readiness metadata sync",
        gateCommand: "pnpm verify:phase18-release-readiness-sync-gate",
        status: "complete",
      }),
    );
    expect(releaseReadiness.historyEntries[releaseReadiness.historyEntries.length - 1]).toEqual(
      expect.objectContaining({
        label: "Phase 8 / Read-only real-source release gate",
        gateCommand: "pnpm verify:phase8-release-gate",
        status: "complete",
      }),
    );
  });

  it("records sanitized release-readiness review checklist provenance", () => {
    expect(releaseReadiness.reviewSchemaVersion).toBe("clawperch.release-readiness-review.v1");
    expect(releaseReadiness.reviewCountLabel).toBe("发布核对 5 项");
    expect(releaseReadiness.reviewItems.map((item) => item.id)).toEqual([
      "current-gate-chain",
      "metadata-sync",
      "history-snapshot",
      "blocked-scope-review",
      "handoff-freshness",
    ]);
    expect(releaseReadiness.reviewItems[0]).toEqual(
      expect.objectContaining({
        label: "确认当前安全门禁链仍然同步",
        evidenceCommand: "pnpm verify:phase19-release-readiness-history-gate",
        requiredStatus: "passed",
      }),
    );
    expect(releaseReadiness.reviewItems[releaseReadiness.reviewItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "确认状态交接和启动提示保持最新",
        evidenceCommand: "pnpm verify:phase15-safety-handoff-gate",
        requiredStatus: "passed",
      }),
    );
  });

  it("records sanitized release-readiness boundary matrix provenance", () => {
    expect(releaseReadiness.boundarySchemaVersion).toBe(
      "clawperch.release-readiness-boundary-matrix.v1",
    );
    expect(releaseReadiness.boundaryCountLabel).toBe("边界矩阵 6 项");
    expect(releaseReadiness.boundaryItems.map((item) => item.id)).toEqual([
      "fixture-determinism",
      "local-scanner-boundary",
      "command-broker-boundary",
      "raw-payload-boundary",
      "release-metadata-boundary",
      "ci-artifact-boundary",
    ]);
    expect(releaseReadiness.boundaryItems[0]).toEqual(
      expect.objectContaining({
        label: "Fixture mode deterministic",
        blockedState: "real providers disabled by default",
        evidenceCommand: "pnpm verify:phase8-release-gate",
      }),
    );
    expect(releaseReadiness.boundaryItems[2]).toEqual(
      expect.objectContaining({
        label: "Command Broker dangerous commands blocked",
        evidenceCommand: "pnpm verify:phase16-safety-index-gate",
      }),
    );
  });

  it("records sanitized release handoff packet provenance", () => {
    expect(releaseReadiness.handoffSchemaVersion).toBe("clawperch.release-handoff-packet.v1");
    expect(releaseReadiness.handoffCountLabel).toBe("交接包 7 项");
    expect(releaseReadiness.handoffItems.map((item) => item.id)).toEqual([
      "release-notes",
      "manual-qa-checklist",
      "safety-gate-index",
      "release-history",
      "release-review-checklist",
      "boundary-matrix",
      "startup-handoff",
    ]);
    expect(releaseReadiness.handoffItems[0]).toEqual(
      expect.objectContaining({
        label: "Release notes",
        artifactPath: "docs/release/clawperch-v5-mvp-release-notes.md",
        evidenceCommand: "pnpm verify:v5-release",
      }),
    );
    expect(releaseReadiness.handoffItems[releaseReadiness.handoffItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "Next startup prompt",
        artifactPath: "tasks/next-startup-prompt.md",
        evidenceCommand: "pnpm verify:phase15-safety-handoff-gate",
      }),
    );
  });

  it("records sanitized release risk register provenance", () => {
    expect(releaseReadiness.riskSchemaVersion).toBe("clawperch.release-risk-register.v1");
    expect(releaseReadiness.riskCountLabel).toBe("风险登记 6 项");
    expect(releaseReadiness.riskItems.map((item) => item.id)).toEqual([
      "fixture-mode-release-default",
      "local-scanner-scope",
      "command-boundary",
      "raw-payload-boundary",
      "release-metadata-drift",
      "export-artifact-boundary",
    ]);
    expect(releaseReadiness.riskItems[0]).toEqual(
      expect.objectContaining({
        label: "Fixture mode remains release default",
        severity: "medium",
        evidenceCommand: "pnpm verify:phase8-release-gate",
      }),
    );
    expect(releaseReadiness.riskItems[releaseReadiness.riskItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "Export/archive behavior remains blocked",
        evidenceCommand: "pnpm verify:phase22-release-handoff-packet-gate",
      }),
    );
  });

  it("records sanitized release decision summary provenance", () => {
    expect(releaseReadiness.decisionSchemaVersion).toBe(
      "clawperch.release-decision-summary.v1",
    );
    expect(releaseReadiness.decisionLabel).toBe("release-candidate-ready-for-review");
    expect(releaseReadiness.decisionCountLabel).toBe("决策摘要 5 项");
    expect(releaseReadiness.decisionItems.map((item) => item.id)).toEqual([
      "gate-chain-green",
      "risk-register-reviewed",
      "handoff-artifacts-ready",
      "blocked-scopes-unchanged",
      "manual-qa-bounded",
    ]);
    expect(releaseReadiness.decisionItems[0]).toEqual(
      expect.objectContaining({
        label: "Safety gate chain remains green",
        status: "ready",
        evidenceCommand: "pnpm verify:phase23-release-risk-register-gate",
      }),
    );
    expect(releaseReadiness.decisionItems[releaseReadiness.decisionItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "Manual QA remains bounded",
        evidenceCommand: "pnpm verify:v5-release",
      }),
    );
  });

  it("records sanitized release operator runbook provenance", () => {
    expect(releaseReadiness.runbookSchemaVersion).toBe(
      "clawperch.release-operator-runbook.v1",
    );
    expect(releaseReadiness.runbookCountLabel).toBe("操作手册 6 项");
    expect(releaseReadiness.runbookItems.map((item) => item.id)).toEqual([
      "confirm-startup-state",
      "review-decision-summary",
      "review-risk-register",
      "review-handoff-packet",
      "run-release-candidate-gate",
      "confirm-sensitive-boundary",
    ]);
    expect(releaseReadiness.runbookItems[0]).toEqual(
      expect.objectContaining({
        label: "Confirm startup state",
        evidenceCommand: "pnpm verify:phase15-safety-handoff-gate",
      }),
    );
    expect(releaseReadiness.runbookItems[releaseReadiness.runbookItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "Confirm sensitive boundary",
        evidenceCommand: "pnpm verify:sensitive",
      }),
    );
  });

  it("records sanitized release troubleshooting index provenance", () => {
    expect(releaseReadiness.troubleshootingSchemaVersion).toBe(
      "clawperch.release-troubleshooting-index.v1",
    );
    expect(releaseReadiness.troubleshootingCountLabel).toBe("排障索引 6 项");
    expect(releaseReadiness.troubleshootingItems.map((item) => item.id)).toEqual([
      "gate-chain-failure",
      "metadata-drift-failure",
      "sensitive-boundary-failure",
      "handoff-freshness-failure",
      "release-candidate-smoke-failure",
      "operator-sequence-gap",
    ]);
    expect(releaseReadiness.troubleshootingItems[0]).toEqual(
      expect.objectContaining({
        label: "Gate chain failure",
        evidenceCommand: "pnpm verify:phase25-release-operator-runbook-gate",
      }),
    );
    expect(
      releaseReadiness.troubleshootingItems[releaseReadiness.troubleshootingItems.length - 1],
    ).toEqual(
      expect.objectContaining({
        label: "Operator sequence gap",
        evidenceCommand: "pnpm verify:phase25-release-operator-runbook-gate",
      }),
    );
  });

  it("records sanitized release readiness glossary provenance", () => {
    expect(releaseReadiness.glossarySchemaVersion).toBe(
      "clawperch.release-readiness-glossary.v1",
    );
    expect(releaseReadiness.glossaryCountLabel).toBe("术语表 7 项");
    expect(releaseReadiness.glossaryItems.map((item) => item.id)).toEqual([
      "fixture-mode",
      "local-readonly-provider",
      "local-scanner-allowlist",
      "command-broker-dangerous-block",
      "raw-payload-redaction",
      "static-release-metadata",
      "handoff-freshness",
    ]);
    expect(releaseReadiness.glossaryItems[0]).toEqual(
      expect.objectContaining({
        term: "Fixture mode",
        evidenceCommand: "pnpm verify:phase8-release-gate",
      }),
    );
    expect(releaseReadiness.glossaryItems[releaseReadiness.glossaryItems.length - 1]).toEqual(
      expect.objectContaining({
        term: "Handoff freshness",
        evidenceCommand: "pnpm verify:phase15-safety-handoff-gate",
      }),
    );
  });

  it("records sanitized release evidence catalog provenance", () => {
    expect(releaseReadiness.evidenceCatalogSchemaVersion).toBe(
      "clawperch.release-evidence-catalog.v1",
    );
    expect(releaseReadiness.evidenceCatalogCountLabel).toBe("证据目录 6 项");
    expect(releaseReadiness.evidenceCatalogItems.map((item) => item.id)).toEqual([
      "gate-chain-evidence",
      "static-metadata-evidence",
      "handoff-evidence",
      "release-candidate-evidence",
      "sensitive-boundary-evidence",
      "troubleshooting-evidence",
    ]);
    expect(releaseReadiness.evidenceCatalogItems[0]).toEqual(
      expect.objectContaining({
        label: "Gate chain evidence",
        artifactPath: "docs/release/clawperch-v5-safety-gate-index.json",
        evidenceCommand: "pnpm verify:phase16-safety-index-gate",
      }),
    );
    expect(
      releaseReadiness.evidenceCatalogItems[releaseReadiness.evidenceCatalogItems.length - 1],
    ).toEqual(
      expect.objectContaining({
        label: "Troubleshooting evidence",
        artifactPath: "docs/release/clawperch-v5-release-troubleshooting-index.json",
        evidenceCommand: "pnpm verify:phase26-release-troubleshooting-index-gate",
      }),
    );
  });

  it("records sanitized release evidence coverage matrix provenance", () => {
    expect(releaseReadiness.coverageMatrixSchemaVersion).toBe(
      "clawperch.release-evidence-coverage-matrix.v1",
    );
    expect(releaseReadiness.coverageMatrixCountLabel).toBe("覆盖矩阵 6 项");
    expect(releaseReadiness.coverageMatrixItems.map((item) => item.id)).toEqual([
      "runtime-boundary-coverage",
      "scanner-boundary-coverage",
      "command-boundary-coverage",
      "privacy-redaction-coverage",
      "artifact-boundary-coverage",
      "handoff-coverage",
    ]);
    expect(releaseReadiness.coverageMatrixItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime boundary coverage",
        coveredBoundary: "fixture default and disabled real providers",
      }),
    );
    expect(
      releaseReadiness.coverageMatrixItems[releaseReadiness.coverageMatrixItems.length - 1],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff coverage",
        gateCommands: [
          "pnpm verify:phase15-safety-handoff-gate",
          "pnpm verify:phase26-release-troubleshooting-index-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence acceptance checklist provenance", () => {
    expect(releaseReadiness.acceptanceChecklistSchemaVersion).toBe(
      "clawperch.release-evidence-acceptance-checklist.v1",
    );
    expect(releaseReadiness.acceptanceChecklistCountLabel).toBe("验收清单 6 项");
    expect(releaseReadiness.acceptanceChecklistItems.map((item) => item.id)).toEqual([
      "runtime-evidence-acceptance",
      "scanner-evidence-acceptance",
      "command-evidence-acceptance",
      "privacy-evidence-acceptance",
      "artifact-evidence-acceptance",
      "handoff-evidence-acceptance",
    ]);
    expect(releaseReadiness.acceptanceChecklistItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime evidence acceptance",
        coverageMatrixItemId: "runtime-boundary-coverage",
      }),
    );
    expect(
      releaseReadiness.acceptanceChecklistItems[
        releaseReadiness.acceptanceChecklistItems.length - 1
      ],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff evidence acceptance",
        evidenceCommands: [
          "pnpm verify:phase30-release-evidence-acceptance-checklist-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence review sequence provenance", () => {
    expect(releaseReadiness.reviewSequenceSchemaVersion).toBe(
      "clawperch.release-evidence-review-sequence.v1",
    );
    expect(releaseReadiness.reviewSequenceCountLabel).toBe("评审顺序 6 项");
    expect(releaseReadiness.reviewSequenceItems.map((item) => item.id)).toEqual([
      "runtime-evidence-review",
      "scanner-evidence-review",
      "command-evidence-review",
      "privacy-evidence-review",
      "artifact-evidence-review",
      "handoff-evidence-review",
    ]);
    expect(releaseReadiness.reviewSequenceItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime evidence review",
        acceptanceChecklistItemId: "runtime-evidence-acceptance",
        reviewOrder: 1,
      }),
    );
    expect(releaseReadiness.reviewSequenceItems[releaseReadiness.reviewSequenceItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "Handoff evidence review",
        evidenceCommands: [
          "pnpm verify:phase31-release-evidence-review-sequence-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence escalation matrix provenance", () => {
    expect(releaseReadiness.escalationMatrixSchemaVersion).toBe(
      "clawperch.release-evidence-escalation-matrix.v1",
    );
    expect(releaseReadiness.escalationMatrixCountLabel).toBe("升级矩阵 6 项");
    expect(releaseReadiness.escalationMatrixItems.map((item) => item.id)).toEqual([
      "runtime-evidence-escalation",
      "scanner-evidence-escalation",
      "command-evidence-escalation",
      "privacy-evidence-escalation",
      "artifact-evidence-escalation",
      "handoff-evidence-escalation",
    ]);
    expect(releaseReadiness.escalationMatrixItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime evidence escalation",
        reviewSequenceItemId: "runtime-evidence-review",
        escalationOrder: 1,
      }),
    );
    expect(
      releaseReadiness.escalationMatrixItems[
        releaseReadiness.escalationMatrixItems.length - 1
      ],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff evidence escalation",
        evidenceCommands: [
          "pnpm verify:phase32-release-evidence-escalation-matrix-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence drill script provenance", () => {
    expect(releaseReadiness.drillScriptSchemaVersion).toBe(
      "clawperch.release-evidence-drill-script.v1",
    );
    expect(releaseReadiness.drillScriptCountLabel).toBe("演练脚本 6 项");
    expect(releaseReadiness.drillScriptItems.map((item) => item.id)).toEqual([
      "runtime-evidence-drill",
      "scanner-evidence-drill",
      "command-evidence-drill",
      "privacy-evidence-drill",
      "artifact-evidence-drill",
      "handoff-evidence-drill",
    ]);
    expect(releaseReadiness.drillScriptItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime evidence drill",
        escalationMatrixItemId: "runtime-evidence-escalation",
        drillOrder: 1,
      }),
    );
    expect(releaseReadiness.drillScriptItems[releaseReadiness.drillScriptItems.length - 1]).toEqual(
      expect.objectContaining({
        label: "Handoff evidence drill",
        evidenceCommands: [
          "pnpm verify:phase33-release-evidence-drill-script-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence gate dependency map provenance", () => {
    expect(releaseReadiness.gateDependencyMapSchemaVersion).toBe(
      "clawperch.release-evidence-gate-dependency-map.v1",
    );
    expect(releaseReadiness.gateDependencyMapCountLabel).toBe("门禁依赖 6 项");
    expect(releaseReadiness.gateDependencyMapItems.map((item) => item.id)).toEqual([
      "runtime-gate-dependency",
      "scanner-gate-dependency",
      "command-gate-dependency",
      "privacy-gate-dependency",
      "artifact-gate-dependency",
      "handoff-gate-dependency",
    ]);
    expect(releaseReadiness.gateDependencyMapItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime gate dependency",
        drillScriptItemId: "runtime-evidence-drill",
        gateOrder: 1,
      }),
    );
    expect(
      releaseReadiness.gateDependencyMapItems[
        releaseReadiness.gateDependencyMapItems.length - 1
      ],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff gate dependency",
        upstreamGateCommands: [
          "pnpm verify:phase33-release-evidence-drill-script-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence gate failure triage provenance", () => {
    expect(releaseReadiness.gateFailureTriageSchemaVersion).toBe(
      "clawperch.release-evidence-gate-failure-triage.v1",
    );
    expect(releaseReadiness.gateFailureTriageCountLabel).toBe("失败分诊 6 项");
    expect(releaseReadiness.gateFailureTriageItems.map((item) => item.id)).toEqual([
      "runtime-gate-triage",
      "scanner-gate-triage",
      "command-gate-triage",
      "privacy-gate-triage",
      "artifact-gate-triage",
      "handoff-gate-triage",
    ]);
    expect(releaseReadiness.gateFailureTriageItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime gate triage",
        gateDependencyMapItemId: "runtime-gate-dependency",
        triageOrder: 1,
      }),
    );
    expect(
      releaseReadiness.gateFailureTriageItems[
        releaseReadiness.gateFailureTriageItems.length - 1
      ],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff gate triage",
        evidenceCommands: [
          "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
          "pnpm verify:phase34-release-evidence-gate-dependency-map-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence gate reviewer FAQ provenance", () => {
    expect(releaseReadiness.gateReviewerFaqSchemaVersion).toBe(
      "clawperch.release-evidence-gate-reviewer-faq.v1",
    );
    expect(releaseReadiness.gateReviewerFaqCountLabel).toBe("评审 FAQ 6 项");
    expect(releaseReadiness.gateReviewerFaqItems.map((item) => item.id)).toEqual([
      "runtime-gate-reviewer-faq",
      "scanner-gate-reviewer-faq",
      "command-gate-reviewer-faq",
      "privacy-gate-reviewer-faq",
      "artifact-gate-reviewer-faq",
      "handoff-gate-reviewer-faq",
    ]);
    expect(releaseReadiness.gateReviewerFaqItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime gate reviewer FAQ",
        gateFailureTriageItemId: "runtime-gate-triage",
        faqOrder: 1,
      }),
    );
    expect(
      releaseReadiness.gateReviewerFaqItems[
        releaseReadiness.gateReviewerFaqItems.length - 1
      ],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff gate reviewer FAQ",
        evidenceCommands: [
          "pnpm verify:phase36-release-evidence-gate-reviewer-faq-gate",
          "pnpm verify:phase35-release-evidence-gate-failure-triage-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });

  it("records sanitized release evidence glossary crosswalk provenance", () => {
    expect(releaseReadiness.evidenceGlossaryCrosswalkSchemaVersion).toBe(
      "clawperch.release-evidence-glossary-crosswalk.v1",
    );
    expect(releaseReadiness.evidenceGlossaryCrosswalkCountLabel).toBe(
      "术语交叉索引 6 项",
    );
    expect(releaseReadiness.evidenceGlossaryCrosswalkItems.map((item) => item.id)).toEqual([
      "runtime-term-crosswalk",
      "scanner-term-crosswalk",
      "command-term-crosswalk",
      "privacy-term-crosswalk",
      "metadata-term-crosswalk",
      "handoff-term-crosswalk",
    ]);
    expect(releaseReadiness.evidenceGlossaryCrosswalkItems[0]).toEqual(
      expect.objectContaining({
        label: "Runtime evidence term crosswalk",
        glossaryTermId: "fixture-mode",
        evidenceCatalogItemId: "gate-chain-evidence",
        crosswalkOrder: 1,
      }),
    );
    expect(
      releaseReadiness.evidenceGlossaryCrosswalkItems[
        releaseReadiness.evidenceGlossaryCrosswalkItems.length - 1
      ],
    ).toEqual(
      expect.objectContaining({
        label: "Handoff evidence term crosswalk",
        evidenceCommands: [
          "pnpm verify:phase37-release-evidence-glossary-crosswalk-gate",
          "pnpm verify:phase28-release-evidence-catalog-gate",
          "pnpm verify:phase15-safety-handoff-gate",
        ],
      }),
    );
  });
});
