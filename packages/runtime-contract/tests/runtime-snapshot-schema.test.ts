import { describe, expect, it } from "vitest";

import v48Snapshot from "../../../docs/prototypes/clawperch-sci-fi-v4/interactive-agent-fleet/agent_runtime_state.json";
import { validateRuntimeSnapshot } from "../src/validate";

function cloneFixture() {
  return structuredClone(v48Snapshot);
}

describe("Runtime Snapshot v2 schema", () => {
  it("accepts the V4.8 generated snapshot", () => {
    expect(validateRuntimeSnapshot(v48Snapshot).ok).toBe(true);
  });

  it("rejects a missing privacyMode", () => {
    const invalid = { ...v48Snapshot };
    delete (invalid as Record<string, unknown>).privacyMode;

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects an unknown Agent status", () => {
    const invalid = cloneFixture();
    invalid.agents[0].status = "unknown_status";

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects a malformed command risk level", () => {
    const invalid = cloneFixture();
    invalid.commandTemplates[0].riskLevel = "critical";

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects a missing source health provider", () => {
    const invalid = cloneFixture();
    delete (invalid.sourceHealth as Record<string, unknown>).logs;

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects non-boolean heartbeat stale and offline flags", () => {
    const invalid = cloneFixture();
    (invalid.agents[0].heartbeat as Record<string, unknown>).stale = "false";
    (invalid.agents[0].heartbeat as Record<string, unknown>).offline = 0;

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects events without a summary", () => {
    const invalid = cloneFixture();
    delete (invalid.events[0] as Record<string, unknown>).summary;

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects a malformed cost summary", () => {
    const invalid = cloneFixture();
    (invalid.costSummary as Record<string, unknown>).costUsdToday = "4.67";

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects dangerous commands marked executable in fixture data", () => {
    const invalid = cloneFixture();
    invalid.commandTemplates.push({
      id: "execute-shell-command",
      label: "执行 shell",
      targetKind: "command",
      riskLevel: "dangerous",
      requiresApproval: true,
      expectedTransition: "Dangerous command should stay blocked.",
      rollbackActionId: null,
      copy: "危险命令不得执行。",
      executable: true,
    } as (typeof invalid.commandTemplates)[number]);

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });

  it("rejects an unknown major schema version", () => {
    const invalid = cloneFixture();
    invalid.schemaVersion = "clawperch.agent-runtime-state.v3";

    expect(validateRuntimeSnapshot(invalid).ok).toBe(false);
  });
});
