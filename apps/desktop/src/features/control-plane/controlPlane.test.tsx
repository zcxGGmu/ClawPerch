import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { cleanup, render, screen, within } from "@testing-library/react";
import { afterEach, describe, expect, it, vi } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import type { SourceHealthHistoryService } from "../../services/sourceHealthService";
import { ActivityStream } from "./ActivityStream";
import { GovernancePanel } from "./GovernancePanel";
import { TaskPipeline } from "./TaskPipeline";

const runtimeSnapshot = baseRuntimeSnapshot as RuntimeSnapshot;

afterEach(() => {
  cleanup();
});

describe("Control plane panels", () => {
  it("renders the highest-risk task pipeline with owner, queue, and next action context", () => {
    render(<TaskPipeline snapshot={runtimeSnapshot} />);

    const pipeline = screen.getByRole("region", { name: "任务管线" });
    const items = within(pipeline).getAllByTestId("task-pipeline-item");

    expect(items[0]).toHaveTextContent("恢复 ROUTER 连接器");
    expect(items[0]).toHaveTextContent("ROUTER");
    expect(items[0]).toHaveTextContent("urgent");
    expect(items[0]).toHaveTextContent("gateway");
    expect(items[0]).toHaveTextContent("重试命令");

    expect(items[1]).toHaveTextContent("整理 OpenClaw Agent 状态");
    expect(items[1]).toHaveTextContent("SCOUT");
    expect(items[1]).toHaveTextContent("等待 owner approval");
  });

  it("renders a sanitized activity stream ordered by operational severity", () => {
    render(<ActivityStream snapshot={runtimeSnapshot} />);

    const stream = screen.getByRole("feed", { name: "活动流" });
    const events = within(stream).getAllByTestId("activity-event");

    expect(events[0]).toHaveTextContent("命令发送失败，ROUTER 保持 failed 状态。");
    expect(events[0]).toHaveTextContent("Gateway 返回 502 摘要。");
    expect(events[1]).toHaveTextContent("成本风险：今日成本超过 V4.8 mock 阈值。");
    expect(stream).not.toHaveTextContent("RAW_PROMPT_SHOULD_NOT_LEAK");
    expect(stream).not.toHaveTextContent("FULL_COMMAND_SHOULD_NOT_LEAK");
  });

  it("renders governance signals with source health and cost-risk context", () => {
    render(<GovernancePanel snapshot={runtimeSnapshot} />);

    const panel = screen.getByRole("region", { name: "治理面板" });

    expect(within(panel).getByText("Risk 2")).toBeInTheDocument();
    expect(within(panel).getByText("Warn 2")).toBeInTheDocument();
    expect(within(panel).getByText("成本风险")).toBeInTheDocument();
    expect(within(panel).getByText("Evidence Logs Fixture")).toBeInTheDocument();
    expect(within(panel).getByText("degraded")).toBeInTheDocument();
    expect(within(panel).getByText("$4.67 / $4.00")).toBeInTheDocument();
  });

  it("renders source health history for real providers without raw logs, paths, or prompts", async () => {
    const historyService: SourceHealthHistoryService = {
      load: vi.fn().mockResolvedValue({
        ok: true,
        history: [
          {
            runId: "adapter-run-2",
            mode: "local-readonly",
            status: "ok",
            provider: "openclaw",
            state: "healthy",
            label: "OpenClaw Local State",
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
            sanitizedMessage: "sanitized adapter run summary",
            startedAt: "2026-07-26T01:05:00Z",
            completedAt: "2026-07-26T01:05:01Z",
          },
          {
            runId: "adapter-run-1",
            mode: "local-readonly",
            status: "degraded",
            provider: "codex",
            state: "degraded",
            label: "Codex Sessions",
            reason: "timeout after configured budget",
            sanitizedMessage: "source degraded",
            startedAt: "2026-07-26T01:00:00Z",
            completedAt: "2026-07-26T01:00:01Z",
          },
          {
            runId: "adapter-run-1",
            mode: "local-readonly",
            status: "degraded",
            provider: "localScanner",
            state: "offline",
            label: "Local Scanner",
            reason: "root missing at /Users/zq/private/raw-workspace RAW_PROMPT_SHOULD_NOT_LEAK",
            sanitizedMessage: "FULL_LOG_BODY_SHOULD_NOT_LEAK",
            startedAt: "2026-07-26T01:00:00Z",
            completedAt: "2026-07-26T01:00:01Z",
          },
        ],
        completedAt: "2026-07-26T01:06:00Z",
      }),
    };

    render(<GovernancePanel snapshot={runtimeSnapshot} sourceHealthHistoryService={historyService} />);

    const history = await screen.findByRole("region", { name: "来源健康历史" });

    expect(within(history).getByText("OpenClaw Local State")).toBeInTheDocument();
    expect(within(history).getByText("healthy")).toBeInTheDocument();
    expect(within(history).getByText("Codex disabled")).toBeInTheDocument();
    expect(within(history).getByText("unknown")).toBeInTheDocument();
    expect(within(history).getByText("Codex Sessions")).toBeInTheDocument();
    expect(within(history).getByText("degraded")).toBeInTheDocument();
    expect(within(history).getByText("Local Scanner")).toBeInTheDocument();
    expect(within(history).getByText("offline")).toBeInTheDocument();
    expect(history).not.toHaveTextContent("RAW_PROMPT_SHOULD_NOT_LEAK");
    expect(history).not.toHaveTextContent("FULL_LOG_BODY_SHOULD_NOT_LEAK");
    expect(history).not.toHaveTextContent("/Users/zq/private/raw-workspace");
  });
});
