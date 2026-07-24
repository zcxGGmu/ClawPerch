import { describe, expect, it } from "vitest";

import {
  RUNTIME_SNAPSHOT_SCHEMA_VERSION,
  type RuntimeSnapshotValidationResult,
  validateRuntimeSnapshot,
} from "@clawperch/runtime-contract";

describe("runtime contract workspace boundary", () => {
  it("imports Runtime Snapshot validation without importing Tauri", () => {
    const result: RuntimeSnapshotValidationResult = validateRuntimeSnapshot(null);

    expect(RUNTIME_SNAPSHOT_SCHEMA_VERSION).toBe("clawperch.agent-runtime-state.v2");
    expect(result.ok).toBe(false);
  });
});
