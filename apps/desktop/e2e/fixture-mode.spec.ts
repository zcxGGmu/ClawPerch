import { mkdir, writeFile } from "node:fs/promises";
import { test, expect, type Page } from "@playwright/test";

const ARTIFACT_ROOT = "e2e/.artifacts";

test.describe("ClawPerch fixture mode journeys", () => {
  test.beforeEach(async ({ page }) => {
    await page.goto("/");
    await expect(page.getByRole("region", { name: "Agent Fleet" })).toBeVisible();
  });

  test("launches fixture mode and renders the base Agent Mission Control surface", async ({ page }) => {
    await expect(page.getByRole("heading", { name: "ClawPerch" })).toBeVisible();
    await expect(page.getByTestId("runtime-mode-badge")).toHaveText("Fixture 模式");
    await expect(page.getByRole("region", { name: "任务管线" })).toBeVisible();
    await expect(page.getByRole("feed", { name: "活动流" })).toBeVisible();
    await expect(page.getByRole("region", { name: "治理面板" })).toBeVisible();
    await expect(page.getByTestId("agent-row")).toHaveCount(8);

    await saveDom(page, "fixture-base");
    await page.screenshot({
      fullPage: true,
      path: `${ARTIFACT_ROOT}/screenshots/fixture-base.png`,
    });
  });

  test("renders 20-Agent and 50-Agent compact density without expanding rows", async ({ page }) => {
    await page.getByLabel("密度场景").selectOption({ label: "20 Agents" });
    await expect(page.getByTestId("agent-row")).toHaveCount(20);
    await expect(page.getByText("63,000 tokens · $1.41")).toHaveCount(0);

    await page.getByLabel("密度场景").selectOption({ label: "50 Agents" });
    await expect(page.getByTestId("agent-row")).toHaveCount(50);
    await expect(page.getByText("队列 gateway")).toHaveCount(0);

    await page.screenshot({
      fullPage: true,
      path: `${ARTIFACT_ROOT}/screenshots/agent-density-50.png`,
    });
  });

  test("filters offline Agents and opens failed-command detail", async ({ page }) => {
    await page.getByRole("combobox", { name: "状态" }).selectOption("offline");

    await expect(page.getByTestId("agent-row")).toHaveCount(1);
    await expect(page.getByRole("button", { name: /选择 OPS-1/ })).toBeVisible();

    await page.getByRole("combobox", { name: "状态" }).selectOption("");
    await page.getByRole("button", { name: /选择 ROUTER/ }).click();

    await expect(page.getByRole("complementary", { name: "Agent 详情" })).toContainText("ROUTER");
    await expect(page.getByRole("complementary", { name: "Agent 详情" })).toContainText(
      "Gateway 502，命令发送失败",
    );
    await expect(page.getByRole("list", { name: "可用命令预览" })).toContainText("重试命令");
    await expect(page.getByRole("list", { name: "可用命令预览" })).toContainText(
      "Guarded · 无需审批",
    );

    await page.getByRole("button", { name: "预览 查看日志" }).click();
    await expect(page.getByRole("dialog", { name: "命令预览" })).toContainText(
      "打开摘要化日志证据",
    );
    await expect(page.getByRole("dialog", { name: "命令预览" })).not.toContainText(
      "FULL_COMMAND_SHOULD_NOT_LEAK",
    );
    await saveDom(page, "command-preview");
  });

  test("preserves selected detail when a filter hides the selected Agent", async ({ page }) => {
    await page.getByRole("button", { name: /选择 ROUTER/ }).click();
    await page.getByRole("combobox", { name: "状态" }).selectOption("running");

    await expect(page.getByRole("complementary", { name: "Agent 详情" })).toContainText("ROUTER");
    await expect(page.getByText("当前筛选隐藏了此 Agent，详情仍保留。")).toBeVisible();
    await expect(page.getByRole("listbox", { name: "Agent 行列表" })).not.toContainText("ROUTER");

    await saveDom(page, "filtered-detail-preserved");
  });
});

async function saveDom(page: Page, name: string) {
  await mkdir(`${ARTIFACT_ROOT}/dom`, { recursive: true });
  await writeFile(`${ARTIFACT_ROOT}/dom/${name}.html`, await page.content(), "utf8");
}
