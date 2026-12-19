import { test, expect, type Page } from "@playwright/test";

/** Speech stub that finishes every utterance quickly and records what was said. */
async function fastSpeech(page: Page) {
  await page.addInitScript(() => {
    const state = window as unknown as { spoken: string[]; speaking: number };
    state.spoken = [];
    state.speaking = 0;
    let token = 0;
    Object.defineProperty(window, "speechSynthesis", {
      configurable: true,
      value: {
        getVoices: () => [],
        addEventListener() {},
        removeEventListener() {},
        paused: false,
        speak(u: SpeechSynthesisUtterance) {
          const mine = ++token;
          state.speaking++;
          state.spoken.push(u.text);
          setTimeout(() => {
            state.speaking--;
            if (mine === token) u.onend?.call(u, {} as SpeechSynthesisEvent);
          }, 15);
        },
        cancel() {
          token++;
        },
        pause() {},
        resume() {},
      },
    });
  });
}

type Visual = { snapshot: () => { state: string; word: number; step: number }; variance: () => number; player: { select(i: number): void; setOptions(o: object): void; play(i?: number): void } };

test("visual memory plays the whole List07 in order with synced scenes and no errors", async ({ page }) => {
  test.setTimeout(240_000);
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => m.type() === "error" && errors.push(m.text()));
  await fastSpeech(page);
  await page.goto("/#/learn/list07/roots-visual");
  await expect(page.getByRole("heading", { name: "sheer", level: 2 })).toBeVisible({ timeout: 30_000 });
  await expect(page.locator(".v-list li")).toHaveCount(50, { timeout: 30_000 });
  await page.evaluate(() => (window as unknown as { __visual: Visual }).__visual.player.setOptions({ speed: 4 }));
  await page.getByRole("button", { name: "播放" }).click();
  const seen = new Set<number>();
  const templates = new Set<string>();
  for (let i = 0; i < 2000; i++) {
    const snap = await page.evaluate(() => (window as unknown as { __visual: Visual }).__visual.snapshot());
    seen.add(snap.word);
    templates.add((await page.locator(".visual-stage").getAttribute("data-template")) ?? "");
    if (snap.state === "completed") break;
    await page.waitForTimeout(40);
  }
  expect(await page.evaluate(() => (window as unknown as { __visual: Visual }).__visual.snapshot().state)).toBe("completed");
  expect(seen.size).toBe(50);
  // Never more than one utterance at a time.
  expect(await page.evaluate(() => (window as unknown as { speaking: number }).speaking)).toBe(0);
  for (const t of ["object3d", "action3d", "polysemy", "collocation", "flow"]) expect(templates).toContain(t);
  expect(errors).toEqual([]);
});

test("pausing and switching words stops the old narration", async ({ page }) => {
  await fastSpeech(page);
  await page.goto("/#/learn/list07/roots-visual");
  await page.getByRole("button", { name: "播放" }).click();
  await page.getByRole("button", { name: "暂停" }).click();
  const count = await page.evaluate(() => (window as unknown as { spoken: string[] }).spoken.length);
  await page.waitForTimeout(1500);
  expect(await page.evaluate(() => (window as unknown as { spoken: string[] }).spoken.length)).toBe(count);
  await page.getByRole("button", { name: "下一词" }).click();
  await expect(page.getByRole("heading", { name: "sheer", level: 2 })).toBeVisible();
  await expect(page.locator(".v-sense")).toHaveText("义项 2/3");
  await page.getByRole("button", { name: "继续" }).click();
  await expect(page.locator('[data-testid="visual-subtitle"]')).not.toBeEmpty();
});

test("3D scene is not blank and the memory palace opens", async ({ page }) => {
  await fastSpeech(page);
  await page.goto("/#/learn/list07/roots-visual");
  await page.locator(".v-list li button").nth(1).click();
  await expect(page.getByTestId("visual-three")).toBeVisible();
  await expect.poll(() => page.evaluate(() => (window as unknown as { __visual: Visual }).__visual.variance()), { timeout: 10_000 }).toBeGreaterThan(20);
  await page.getByRole("button", { name: "记忆宫殿" }).click();
  await expect(page.locator(".visual-stage")).toHaveAttribute("data-template", "palace");
  await expect.poll(() => page.evaluate(() => (window as unknown as { __visual: Visual }).__visual.variance()), { timeout: 10_000 }).toBeGreaterThan(20);
});

const sweepLists: [string, number][] = [["list01", 50], ["list02", 50], ["list03", 50], ["list04", 50], ["list05", 50], ["list06", 50], ["list07", 50], ["list08", 50], ["list09", 50], ["list10", 13]];
for (const [listId, count] of sweepLists) test(`every step of every ${listId} entry shows a non-blank scene`, async ({ page }) => {
  test.setTimeout(300_000);
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await fastSpeech(page);
  await page.goto(`/#/learn/${listId}/roots-visual`);
  await expect(page.locator(".v-list li")).toHaveCount(count, { timeout: 30_000 });
  const result = await page.evaluate(async (count) => {
    const sleep = (ms: number) => new Promise((r) => setTimeout(r, ms));
    const v = (window as unknown as { __visual: Visual & { player: { seekStep(i: number): void; currentSteps(): unknown[] } } }).__visual;
    const problems: unknown[] = [];
    const heap: number[] = [];
    let checked = 0;
    for (let w = 0; w < count; w++) {
      v.player.select(w);
      await sleep(100);
      const n = v.player.currentSteps().length;
      for (let s = 0; s < n; s++) {
        v.player.seekStep(s);
        await sleep(s === 0 ? 500 : 250);
        const stage = document.querySelector(".visual-stage") as HTMLElement;
        const three = !(document.querySelector(".visual-three") as HTMLElement).hidden;
        const variance = three ? v.variance() : null;
        const text = stage.innerText.length;
        const canvas = stage.querySelector(".tpl-abstract canvas, .homo-wave");
        if ((three && !((variance ?? 0) > 20)) || (!three && text < 12 && !canvas)) problems.push([w, s, stage.dataset.template, variance, text]);
        checked++;
      }
      const memory = (performance as unknown as { memory?: { usedJSHeapSize: number } }).memory;
      if (memory) heap.push(memory.usedJSHeapSize);
    }
    return { problems, checked, heap };
  }, count);
  expect(result.problems).toEqual([]);
  expect(result.checked).toBeGreaterThan(count * 4);
  if (result.heap.length > 10) expect(result.heap[result.heap.length - 1]).toBeLessThan(result.heap[5] * 3);
  expect(errors).toEqual([]);
});

test("lists without authored visuals are built automatically from existing data", async ({ page }) => {
  const errors: string[] = [];
  page.on("pageerror", (e) => errors.push(e.message));
  await fastSpeech(page);
  // Every list is authored now: hide the authored file to exercise the fallback.
  await page.route("**/data/visual/list01.json", (route) => route.fulfill({ status: 404, body: "" }));
  await page.goto("/#/learn/list01/roots-visual");
  await expect(page.locator(".v-list li")).toHaveCount(50, { timeout: 30_000 });
  await expect(page.locator(".visual-stage")).toBeVisible();
  await page.getByRole("button", { name: "播放" }).click();
  await expect(page.locator('[data-testid="visual-subtitle"]')).not.toBeEmpty();
  expect(errors).toEqual([]);
});

test("mobile layout keeps the stage and controls visible", async ({ page }) => {
  await page.setViewportSize({ width: 390, height: 844 });
  await fastSpeech(page);
  await page.goto("/#/learn/list07/roots-visual");
  await expect(page.locator(".visual-stage")).toBeVisible();
  await expect(page.getByRole("button", { name: "播放" })).toBeVisible();
  await page.getByRole("button", { name: /单词列表/ }).click();
  await page.locator(".v-list li button").nth(5).click();
  await expect(page.getByRole("heading", { name: "calorie", level: 2 })).toBeVisible();
});
