import { expect, test } from "@playwright/test";
import { readFileSync } from "node:fs";
const manifest = JSON.parse(readFileSync("public/data/manifest.json", "utf8")) as { lists: Array<{ id: string; file: string }> };

for (const list of manifest.lists) {
  test(list.id + " loads all four built-in learning texts", async ({ page }) => {
    const records = JSON.parse(readFileSync("public/" + list.file, "utf8")).items as Array<{ word: string }>;
    for (const mode of ["listening", "roots", "dialogue", "scenarios"]) {
      await page.goto("/#/learn/" + list.id + "/" + mode);
      await expect(page.getByText("正在使用网站内置内容。", { exact: true })).toBeVisible({ timeout: 15_000 });
      const count = mode === "scenarios" ? new Set(records.map(row => row.word)).size : records.length;
      await expect(page.getByText(new RegExp(`已识别 ${count} 组.*；0 行非标准格式`))).toBeVisible();
      await expect(page.locator(".learning-player").getByRole("button", { name: "播放", exact: true })).toBeEnabled();
      if (mode === "scenarios") {
        await expect(page.getByText("完整场景：" + (count * 7) + "；英文重复不一致：0；未标注 TOEIC 的单词组：0。")).toBeVisible();
      }
    }
  });
}
