import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import { FeatureErrorBoundary } from "./FeatureErrorBoundary";

function BrokenFeature() {
  throw new Error("RAW_PROMPT_SHOULD_NOT_LEAK: unexpected feature crash");
  return <div />;
}

describe("FeatureErrorBoundary", () => {
  it("shows a sanitized feature fallback and allows retry without leaking raw error text", () => {
    const onReset = vi.fn();
    const consoleError = vi.spyOn(console, "error").mockImplementation(() => {});

    render(
      <FeatureErrorBoundary featureName="Agent Fleet" onReset={onReset}>
        <BrokenFeature />
      </FeatureErrorBoundary>,
    );

    const alert = screen.getByRole("alert", { name: "Agent Fleet 错误" });

    expect(alert).toHaveTextContent("Agent Fleet 暂时不可用");
    expect(alert).toHaveTextContent("已隐藏原始错误，保留上次安全状态。");
    expect(alert).not.toHaveTextContent("RAW_PROMPT_SHOULD_NOT_LEAK");
    expect(alert).not.toHaveTextContent("unexpected feature crash");

    fireEvent.click(screen.getByRole("button", { name: "重试 Agent Fleet" }));

    expect(onReset).toHaveBeenCalledTimes(1);
    consoleError.mockRestore();
  });
});
