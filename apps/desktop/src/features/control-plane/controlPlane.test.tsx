import type { RuntimeSnapshot } from "@clawperch/runtime-contract";
import { render, screen, within } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import baseRuntimeSnapshot from "../../fixtures/runtime/base-runtime-snapshot.json";
import { ActivityStream } from "./ActivityStream";
import { GovernancePanel } from "./GovernancePanel";
import { TaskPipeline } from "./TaskPipeline";

const runtimeSnapshot = baseRuntimeSnapshot as RuntimeSnapshot;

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
});
