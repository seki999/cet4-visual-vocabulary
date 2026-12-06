import { test, expect } from "@playwright/test";
import { readFileSync } from "node:fs";
import { defaults } from "../../src/store";
import type { List, Manifest } from "../../src/types";

const manifest: Manifest = JSON.parse(
  readFileSync("public/data/manifest.json", "utf8"),
);
const lists: List[] = manifest.lists.map((entry) =>
  JSON.parse(readFileSync(`public/${entry.file}`, "utf8")),
);

test("all words display Excel parts of speech after meanings, while speech reads only meanings", async ({
  page,
}) => {
  await page.addInitScript(
    (settings) => {
      localStorage.setItem(
        "cet4-settings-v1",
        JSON.stringify({
          version: 6,
          state: { listId: "list01", positions: {}, settings },
        }),
      );
      const state = window as unknown as {
        SpeechSynthesisUtterance: typeof SpeechSynthesisUtterance;
        spoken: string[];
      };
      state.SpeechSynthesisUtterance =
        class {} as typeof SpeechSynthesisUtterance;
      state.spoken = [];
      Object.defineProperty(window, "speechSynthesis", {
        value: {
          getVoices: () => [],
          addEventListener: () => {},
          removeEventListener: () => {},
          cancel: () => {},
          pause: () => {},
          resume: () => {},
          speak: (utterance: SpeechSynthesisUtterance) => {
            state.spoken.push(utterance.text);
          },
        },
      });
    },
    { ...defaults, order: ["meaning"], wake: false },
  );
  await page.goto("/");
  for (const list of lists) {
    await page.getByRole("button", { name: new RegExp(list.title) }).click();
    await expect(page.locator("h1")).toContainText(list.title);
    const expected = list.items.map(
      (word) => `${word.meaning} ${word.partOfSpeech}`,
    );
    await expect(page.locator(".field-meaning > span")).toHaveText(expected);
    await page.getByRole("button", { name: "纯图片", exact: true }).click();
    await expect(
      page.locator('.card .overlay [data-field="meaning"]'),
    ).toHaveText(expected);
    await page.getByRole("button", { name: "播放", exact: true }).click();
    await expect
      .poll(() =>
        page.evaluate(() =>
          (window as unknown as { spoken: string[] }).spoken.at(-1),
        ),
      )
      .toBe(list.items[0].meaning);
    await page.getByRole("button", { name: "停止", exact: true }).click();
    await page.getByRole("button", { name: "图文", exact: true }).click();
  }
  await page.getByRole("textbox", { name: "搜索词汇" }).fill("strive");
  await expect(page.locator(".search-results button")).toHaveText(
    `strive ${lists[0].items[0].meaning} ${lists[0].items[0].partOfSpeech}List 01`,
  );
});
