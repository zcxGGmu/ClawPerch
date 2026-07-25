import { describe, expect, it } from "vitest";

import {
  SOURCE_CONFIG_SCHEMA_VERSION,
  validateSourceConfig,
  type SourceConfig,
} from "../src";

function disabledConfig(): SourceConfig {
  return {
    schemaVersion: SOURCE_CONFIG_SCHEMA_VERSION,
    mode: "local-readonly",
    privacy: "strict",
    providers: {
      openclaw: {
        enabled: false,
        kind: "openclaw-local-state",
        rootPath: "",
        timeoutMs: 1500,
      },
      codex: {
        enabled: false,
        kind: "codex-session-index",
        sessionRoots: [],
        timeoutMs: 1500,
      },
      localScanner: {
        enabled: false,
        kind: "local-scanner-readonly",
        allowlistedRoots: [],
        maxDepth: 4,
        maxFiles: 500,
        includeGlobs: ["**/*"],
        excludeGlobs: [".git/**", "node_modules/**", "target/**", ".env*", "**/*secret*"],
        timeoutMs: 1500,
      },
      logs: {
        enabled: false,
        kind: "sanitized-evidence-log",
        allowlistedRoots: [],
        timeoutMs: 1000,
      },
    },
  };
}

describe("Source Config v1 contract", () => {
  it("accepts the disabled local-readonly default", () => {
    expect(validateSourceConfig(disabledConfig()).ok).toBe(true);
  });

  it("rejects non-strict privacy", () => {
    const config = disabledConfig();
    config.privacy = "debug" as SourceConfig["privacy"];

    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });

  it("rejects enabled OpenClaw without a root path", () => {
    const config = disabledConfig();
    config.providers.openclaw.enabled = true;

    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });

  it("rejects local scanner budgets outside Phase 8 bounds", () => {
    const config = disabledConfig();
    config.providers.localScanner.maxDepth = 0;
    config.providers.localScanner.maxFiles = 5001;

    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });

  it("rejects forbidden marker strings anywhere in source config", () => {
    const config = disabledConfig();
    config.providers.codex.sessionRoots = ["/tmp/API_KEY_SHOULD_NOT_LEAK"];

    expect(validateSourceConfig(config)).toMatchObject({ ok: false });
  });
});
