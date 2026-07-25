import { invoke } from "@tauri-apps/api/core";
import { beforeEach, describe, expect, it, vi } from "vitest";
import {
  createBrowserSourceConfigService,
  createIpcSourceConfigService,
  DEFAULT_SOURCE_CONFIG,
} from "./sourceConfigService";

vi.mock("@tauri-apps/api/core", () => ({
  invoke: vi.fn(),
}));

const invokeMock = vi.mocked(invoke);

describe("sourceConfigService", () => {
  beforeEach(() => {
    invokeMock.mockReset();
  });

  it("maps get_source_config IPC envelopes into validated source config", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: DEFAULT_SOURCE_CONFIG,
      requestId: "source-config-load-1",
      completedAt: "2026-07-25T08:00:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.load()).resolves.toMatchObject({
      ok: true,
      config: DEFAULT_SOURCE_CONFIG,
      requestId: "source-config-load-1",
    });
    expect(invokeMock).toHaveBeenCalledWith("get_source_config");
  });

  it("rejects malformed source config IPC data before rendering", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: { ...DEFAULT_SOURCE_CONFIG, privacy: "debug" },
      requestId: "source-config-load-2",
      completedAt: "2026-07-25T08:01:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.load()).resolves.toMatchObject({
      ok: false,
      error: { code: "ValidationFailed", retryable: false },
    });
  });

  it("saves source config through save_source_config IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: DEFAULT_SOURCE_CONFIG,
      requestId: "source-config-save-1",
      completedAt: "2026-07-25T08:02:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.save(DEFAULT_SOURCE_CONFIG)).resolves.toMatchObject({ ok: true });
    expect(invokeMock).toHaveBeenCalledWith("save_source_config", { config: DEFAULT_SOURCE_CONFIG });
  });

  it("previews canonical source paths through IPC", async () => {
    invokeMock.mockResolvedValue({
      ok: true,
      data: { canonicalPath: "/tmp/project", allowed: true },
      requestId: "source-config-preview-1",
      completedAt: "2026-07-25T08:03:00Z",
    });

    const service = createIpcSourceConfigService();

    await expect(service.previewPath("/tmp/project")).resolves.toMatchObject({
      ok: true,
      canonicalPath: "/tmp/project",
    });
  });

  it("browser fallback persists source config without touching real providers", async () => {
    const storage = createMemoryStorage();
    const first = createBrowserSourceConfigService(storage, () => "2026-07-25T08:04:00Z");
    const next = {
      ...DEFAULT_SOURCE_CONFIG,
      providers: {
        ...DEFAULT_SOURCE_CONFIG.providers,
        openclaw: {
          ...DEFAULT_SOURCE_CONFIG.providers.openclaw,
          rootPath: "/tmp/openclaw",
        },
      },
    };

    await expect(first.save(next)).resolves.toMatchObject({ ok: true, config: next });

    const second = createBrowserSourceConfigService(storage, () => "2026-07-25T08:05:00Z");
    await expect(second.load()).resolves.toMatchObject({ ok: true, config: next });
  });
});

function createMemoryStorage(): Storage {
  const values = new Map<string, string>();

  return {
    get length() {
      return values.size;
    },
    clear() {
      values.clear();
    },
    getItem(key: string) {
      return values.get(key) ?? null;
    },
    key(index: number) {
      return Array.from(values.keys())[index] ?? null;
    },
    removeItem(key: string) {
      values.delete(key);
    },
    setItem(key: string, value: string) {
      values.set(key, value);
    },
  };
}
