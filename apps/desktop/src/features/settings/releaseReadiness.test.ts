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
});
