import { render, screen } from "@testing-library/react";
import { describe, expect, it } from "vitest";
import { App } from "../app/App";

describe("App", () => {
  it("renders the ClawPerch desktop shell in fixture mode", async () => {
    render(<App />);

    expect(screen.getByRole("heading", { name: "ClawPerch" })).toBeInTheDocument();
    expect(screen.getByText("Fixture 模式")).toBeInTheDocument();
    expect(await screen.findByRole("heading", { name: "Agent Fleet" })).toBeInTheDocument();
  });
});
