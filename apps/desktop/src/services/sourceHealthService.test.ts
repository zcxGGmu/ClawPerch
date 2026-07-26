import { invoke } from "@tauri-apps/api/core";
import { beforeEach, describe, expect, it, vi } from "vitest";
import {
  createFixtureSourceHealthHistoryService,
  createIpcSourceHealthHistoryService,
} from "./sourceHealthService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

describe("sourceHealthService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

  it("loads sanitized source health history through the IPC boundary", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: [
        {
          runId: "adapter-run-2",
          mode: "local-readonly",
          status: "ok",
          provider: "openclaw",
          state: "healthy",
          label: "OpenClaw Local State",
          reason: null,
          errorCode: null,
          sanitizedMessage: "sanitized adapter run summary",
          startedAt: "2026-07-26T01:05:00Z",
          completedAt: "2026-07-26T01:05:01Z",
        },
        {
          runId: "adapter-run-2",
          mode: "local-readonly",
          status: "ok",
          provider: "codex",
          state: "unknown",
          label: "Codex disabled",
          reason: null,
          errorCode: null,
          sanitizedMessage: "sanitized adapter run summary",
          startedAt: "2026-07-26T01:05:00Z",
          completedAt: "2026-07-26T01:05:01Z",
        },
      ],
      requestId: "source-health-history-1",
      completedAt: "2026-07-26T01:06:00Z",
    });

    const service = createIpcSourceHealthHistoryService();

    await expect(service.load({ limit: 6 })).resolves.toMatchObject({
      ok: true,
      history: [
        {
          runId: "adapter-run-2",
          provider: "openclaw",
          state: "healthy",
          label: "OpenClaw Local State",
        },
        {
          runId: "adapter-run-2",
          provider: "codex",
          state: "unknown",
          label: "Codex disabled",
        },
      ],
      requestId: "source-health-history-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("get_source_health_history", { limit: 6 });
  });

  it("sanitizes malformed IPC history rows instead of leaking raw provider details", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: [
        {
          runId: "adapter-run-leak",
          mode: "local-readonly",
          status: "degraded",
          provider: "localScanner",
          state: "offline",
          label: "Local Scanner",
          reason: "root missing at /Users/zq/private/raw-workspace RAW_PROMPT_SHOULD_NOT_LEAK",
          errorCode: "SourceDegraded",
          sanitizedMessage: "source degraded at /Users/zq/private/raw-workspace",
          startedAt: "2026-07-26T01:10:00Z",
          completedAt: "2026-07-26T01:10:01Z",
        },
      ],
      requestId: "source-health-history-2",
      completedAt: "2026-07-26T01:11:00Z",
    });

    const service = createIpcSourceHealthHistoryService();
    const result = await service.load();

    expect(result.ok).toBe(true);
    expect(JSON.stringify(result)).not.toContain("RAW_PROMPT_SHOULD_NOT_LEAK");
    expect(JSON.stringify(result)).not.toContain("/Users/zq/private/raw-workspace");
  });

  it("provides deterministic fixture-mode source health history outside Tauri", async () => {
    const service = createFixtureSourceHealthHistoryService({
      now: () => "2026-07-26T01:12:00Z",
    });

    await expect(service.load()).resolves.toMatchObject({
      ok: true,
      history: expect.arrayContaining([
        expect.objectContaining({ provider: "openclaw", state: "healthy" }),
        expect.objectContaining({ provider: "localScanner", state: "warn" }),
      ]),
      completedAt: "2026-07-26T01:12:00Z",
    });
  });
});
