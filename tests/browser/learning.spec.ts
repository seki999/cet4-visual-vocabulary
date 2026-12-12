import { test, expect, chromium, type Page } from "@playwright/test";
import { readFileSync } from "node:fs";
import type { Manifest } from "../../src/types";

const manifest: Manifest = JSON.parse(readFileSync("public/data/manifest.json", "utf8"));

async function speech(page: Page) {
  await page.addInitScript(() => {
    const state = window as unknown as { spoken: string[]; finish: () => void };
    state.spoken = [];
    let active: SpeechSynthesisUtterance | undefined;
    state.finish = () =>
      active?.onend?.call(active, {} as SpeechSynthesisEvent);
    Object.defineProperty(window, "speechSynthesis", {
      configurable: true,
      value: {
        getVoices: () => [],
        addEventListener() {},
        removeEventListener() {},
        speak(u: SpeechSynthesisUtterance) {
          active = u;
          state.spoken.push(u.text);
        },
        cancel() {
          active = undefined;
        },
        pause() {},
        resume() {},
      },
    });
  });
}

test("all dashboards and six learning routes per List load without missing assets", async ({
  page,
}) => {
  const failures: string[] = [];
  page.on("pageerror", (e) => failures.push(e.message));
  page.on("response", (r) => {
    if (r.status() >= 400) failures.push(r.url());
  });
  const modes = [
    "listening",
    "speaking",
    "roots",
    "dialogue",
    "scenarios",
    "toeic",
  ];
  for (const { id } of manifest.lists) {
    await page.goto(`/#/learn/${id}`);
    await expect(page.locator(".learning-mode-card")).toHaveCount(6);
    for (const mode of modes) {
      await page.goto(`/#/learn/${id}/${mode}`);
      await expect(page.locator(".mode-heading h1")).toBeVisible();
      await expect(page.locator(".learning-player")).toBeVisible();
      await expect(page.getByText("正在加载学习内容…")).toHaveCount(0);
    }
  }
  expect(failures).toEqual([]);
});

test("player pause, continue, active highlight and route cleanup preserve a single voice", async ({
  page,
}) => {
  await speech(page);
  await page.goto("/#/learn/list07/listening");
  await page.getByLabel("学习内容", { exact: true }).fill("Speaker 1: hello");
  const player = page.locator(".learning-player");
  await player.getByRole("button", { name: "播放", exact: true }).click();
  await expect(
    player.getByRole("button", { name: "暂停", exact: true }),
  ).toBeVisible();
  await expect(page.locator(".reading").first()).toBeVisible();
  await player.getByRole("button", { name: "暂停", exact: true }).click();
  await expect(
    player.getByRole("button", { name: "继续", exact: true }),
  ).toBeVisible();
  await player.getByRole("button", { name: "继续", exact: true }).click();
  await page
    .getByRole("navigation", { name: "切换学习模式" })
    .getByRole("link", { name: "词根词缀记忆" })
    .click();
  await expect(
    player.getByRole("button", { name: "播放", exact: true }),
  ).toBeVisible();
  await page.getByLabel("学习内容", { exact: true }).fill("Speaker 1: root");
  await player.getByRole("button", { name: "播放", exact: true }).click();
  await player.getByRole("button", { name: "停止", exact: true }).click();
  expect(
    await page.evaluate(
      () => (window as unknown as { spoken: string[] }).spoken.length,
    ),
  ).toBe(2);
});

test("mobile layout, theme and manually assessed practice survive refresh", async ({
  page,
}) => {
  await page.setViewportSize({ width: 360, height: 800 });
  await page.goto("/#/learn/list07/speaking");
  await page.getByRole("button", { name: "切换深浅主题" }).click();
  await page.getByLabel("实际识别结果 / 手动转写").fill("sheer");
  await page.getByRole("button", { name: "评价手动转写" }).click();
  await expect(
    page.getByText("转写匹配度 100%", { exact: false }),
  ).toBeVisible();
  await page.reload();
  await expect(page.getByText("最近练习记录（1）")).toBeVisible();
  await expect(page.locator(".learning-shell")).toHaveAttribute(
    "data-theme",
    "dark",
  );
  expect(
    await page.evaluate(
      () => document.documentElement.scrollWidth <= innerWidth,
    ),
  ).toBe(true);
});

test("exam hides study answers, restores active session and grades unanswered questions", async ({
  page,
}) => {
  await speech(page);
  await page.goto("/#/learn/list07/toeic");
  await page.getByLabel("考试题数").fill("2");
  await page.getByRole("button", { name: "开始模拟考试" }).click();
  await expect(page.locator(".exam-panel")).toBeVisible();
  await expect(page.locator(".answer-explanation")).toHaveCount(0);
  await page.reload();
  await expect(page.locator(".exam-panel")).toBeVisible();
  await page.getByRole("button", { name: "交卷", exact: true }).click();
  await expect(page.locator(".answer-explanation")).toHaveCount(2);
  await expect(page.getByText(/0 \/ 2/).first()).toBeVisible();
  expect(
    await page.evaluate(() => localStorage.getItem("cet4-active-exam-list07")),
  ).toBeNull();
});

test("real MediaRecorder captures a fake microphone, recognition persists and tracks close", async () => {
  const browser = await chromium.launch({
    args: [
      "--use-fake-device-for-media-stream",
      "--use-fake-ui-for-media-stream",
    ],
    executablePath: process.env.PLAYWRIGHT_CHROMIUM_EXECUTABLE,
  });
  try {
    const context = await browser.newContext({ permissions: ["microphone"] });
    const page = await context.newPage();
    await page.addInitScript(() => {
      const state = window as unknown as {
        streams: MediaStream[];
        recognitionError?: string;
      };
      state.streams = [];
      const original = navigator.mediaDevices.getUserMedia.bind(
        navigator.mediaDevices,
      );
      navigator.mediaDevices.getUserMedia = async (constraints) => {
        const stream = await original(constraints);
        state.streams.push(stream);
        return stream;
      };
      class Recognition {
        onresult?: (e: unknown) => void;
        onerror?: (e: unknown) => void;
        onend?: () => void;
        timer?: ReturnType<typeof setTimeout>;
        start() {
          this.timer = setTimeout(() => {
            if (state.recognitionError)
              this.onerror?.({ error: state.recognitionError });
            else
              this.onresult?.({
                results: [
                  { 0: { transcript: "sheer" }, isFinal: true, length: 1 },
                ],
                resultIndex: 0,
              });
            this.onend?.();
          }, 600);
        }
        stop() {
          clearTimeout(this.timer);
          this.onend?.();
        }
        abort() {
          clearTimeout(this.timer);
        }
      }
      Object.defineProperty(window, "SpeechRecognition", {
        value: Recognition,
        configurable: true,
      });
    });
    await page.goto("http://127.0.0.1:5175/#/learn/list07/speaking");
    await page.getByLabel("我了解并同意使用麦克风及浏览器识别服务").check();
    await page.getByRole("button", { name: "开始录音与识别" }).click();
    await expect(page.locator(".assessment-result")).toContainText("100%");
    await expect(page.getByLabel("本次录音回听")).toHaveAttribute(
      "src",
      /^blob:/,
    );
    expect(
      await page.evaluate(() =>
        (window as unknown as { streams: MediaStream[] }).streams.every((s) =>
          s.getTracks().every((t) => t.readyState === "ended"),
        ),
      ),
    ).toBe(true);
    await page.evaluate(() => {
      (window as unknown as { recognitionError: string }).recognitionError =
        "network";
    });
    await page.getByRole("button", { name: "开始录音与识别" }).click();
    await expect(page.getByText(/网络/).last()).toBeVisible();
    await expect(
      page.getByRole("button", { name: "开始录音与识别" }),
    ).toBeEnabled();
    await page.reload();
    await expect(page.getByText("最近练习记录（1）")).toBeVisible();
    await page.getByText("最近练习记录（1）").click();
    await page.getByRole("button", { name: "回听", exact: true }).click();
    await expect(page.getByLabel("本次录音回听")).toHaveAttribute(
      "src",
      /^blob:/,
    );
  } finally {
    await browser.close();
  }
});

test("microphone permission refusal leaves a working manual fallback", async ({
  page,
}) => {
  await page.addInitScript(() => {
    Object.defineProperty(navigator.mediaDevices, "getUserMedia", {
      value: () =>
        Promise.reject(new DOMException("denied", "NotAllowedError")),
    });
  });
  await page.goto("/#/learn/list07/speaking");
  await page.getByLabel("我了解并同意使用麦克风及浏览器识别服务").check();
  await page.getByRole("button", { name: "开始录音与识别" }).click();
  await expect(page.getByText(/麦克风权限被拒绝/)).toBeVisible();
  await expect(
    page.getByRole("button", { name: "开始录音与识别" }),
  ).toBeEnabled();
  await page.getByLabel("实际识别结果 / 手动转写").fill("sheer");
  await page.getByRole("button", { name: "评价手动转写" }).click();
  await expect(page.locator(".assessment-result")).toContainText("100%");
});

test("ZIP backup restores favorites and settings after storage is cleared", async ({
  page,
}, testInfo) => {
  await page.goto("/#/learn/list07/speaking");
  await page
    .getByRole("button", { name: "☆ 收藏", exact: true })
    .first()
    .click();
  await page.getByRole("button", { name: "切换深浅主题" }).click();
  await page.getByRole("link", { name: "学习报告", exact: true }).click();
  const downloadEvent = page.waitForEvent("download");
  await page.getByRole("button", { name: "导出学习备份 ZIP" }).click();
  const download = await downloadEvent;
  const path = testInfo.outputPath("learning-backup.zip");
  await download.saveAs(path);
  await page.evaluate(() => localStorage.removeItem("cet4-learning-v1"));
  await page.reload();
  await expect(page.locator(".learning-shell")).toHaveAttribute(
    "data-theme",
    "light",
  );
  await page.locator("input[type=file]").setInputFiles(path);
  await expect(page.getByText(/导入完成/)).toBeVisible();
  await expect(page.locator(".learning-shell")).toHaveAttribute(
    "data-theme",
    "dark",
  );
  await page.goto("/#/learn/list07/speaking");
  await expect(
    page.getByRole("button", { name: "★ 已收藏", exact: true }),
  ).toHaveCount(1);
});

test("website content and local drafts stay separate across lists and modes", async ({ page }) => {
  for (const mode of ["listening", "roots", "dialogue", "scenarios"]) {
    await page.route("**/data/memory/list06/" + mode + ".txt", (route) => route.fulfill({
      contentType: "text/plain", body: "Speaker 1: Published " + mode,
    }));
    await page.goto("/#/learn/list06/" + mode);
    const editor = page.getByLabel("学习内容", { exact: true });
    await expect(editor).toHaveValue("Speaker 1: Published " + mode);
    await expect(page.locator(".learning-player").getByRole("button", { name: "播放", exact: true })).toBeEnabled();
    await editor.fill("Speaker 1: My " + mode);
    await page.reload();
    await expect(editor).toHaveValue("Speaker 1: My " + mode);
  }
  await page.route("**/data/memory/list07/listening.txt", (route) => route.fulfill({ status: 404 }));
  await page.goto("/#/learn/list07/listening");
  await expect(page.getByLabel("学习内容", { exact: true })).toHaveValue("");
  await expect(page.getByText(/暂无此模式的内置内容/)).toBeVisible();
  await page.goto("/#/learn/list06/listening");
  const editor = page.getByLabel("学习内容", { exact: true });
  await expect(editor).toHaveValue("Speaker 1: My listening");
  await expect(page.getByRole("button", { name: "恢复网站内容" })).toBeEnabled();
  page.once("dialog", (dialog) => dialog.accept());
  await page.getByRole("button", { name: "清空", exact: true }).click();
  await page.reload();
  await expect(editor).toHaveValue("");
  await expect(page.getByText(/此浏览器中的自定义内容/)).toBeVisible();
  page.once("dialog", (dialog) => dialog.accept());
  await page.getByRole("button", { name: "恢复网站内容" }).click();
  await expect(editor).toHaveValue("Speaker 1: Published listening");
});

test("expired exam automatically submits after a restored deadline", async ({
  page,
}) => {
  await speech(page);
  await page.goto("/#/learn/list07/toeic");
  await page.getByLabel("考试题数").fill("1");
  await page.getByRole("button", { name: "开始模拟考试" }).click();
  await expect(page.locator(".exam-panel")).toBeVisible();
  await page.evaluate(() => {
    const key = "cet4-active-exam-list07";
    const exam = JSON.parse(localStorage.getItem(key)!);
    exam.deadline = Date.now() - 1;
    localStorage.setItem(key, JSON.stringify(exam));
  });
  await page.reload();
  await expect(page.locator(".exam-result")).toContainText("0 / 1");
});

test("legacy listening skips IPA and the second repeated-word row", async ({ page }) => {
  await speech(page);
  await page.goto("/#/learn/list06/listening");
  await page.getByLabel("学习内容", { exact: true }).fill([
    "Speaker 1: /ˈtreɪtə/ ,/ˈtreɪtər/",
    'Speaker 1: "Traitor","Traitor","Traitor"',
    "Speaker 2: 名词，叛徒。",
    'Speaker 1: "Traitor","Traitor","Traitor","Traitor","Traitor","Traitor"',
    "Speaker 2: 他是个叛徒。",
    "Speaker 1: He is a traitor.",
  ].join("\n"));
  await expect(page.getByText(/已识别 1 组五行内容/)).toBeVisible();
  await page.getByText("朗读与过滤设置", { exact: true }).click();
  await page.getByLabel("单词 × 3", { exact: true }).uncheck();
  await page.locator(".learning-player").getByRole("button", { name: "播放", exact: true }).click();
  await expect.poll(() => page.evaluate(() => (window as unknown as { spoken: string[] }).spoken[0])).toBe("名词,叛徒。".replace(",", "，"));
});

test("two-line roots format preserves duplicate words and independent playback controls", async ({ page }) => {
  await speech(page);
  await page.goto("/#/learn/list06/roots");
  const editor = page.getByLabel("学习内容", { exact: true });
  const pair = 'Speaker 1: "predict","predict","predict"\nSpeaker 2: 动词，预测。';
  await editor.fill(pair + "\n" + pair);
  await expect(page.getByText(/已识别 2 组三行/)).toBeVisible();
  await page.getByText("朗读与过滤设置", { exact: true }).click();
  await page.getByLabel("词根单词 × 1", { exact: true }).uncheck();
  await page.locator(".learning-player").getByRole("button", { name: "播放", exact: true }).click();
  await expect.poll(() => page.evaluate(() => (window as unknown as { spoken: string[] }).spoken[0])).toBe("动词，预测。");
  await page.reload();
  await expect(editor).toHaveValue(pair + "\n" + pair);
});

test("eight-line dialogue recognizes senses, skips IPA and filters question and answer independently", async ({ page }) => {
  await speech(page);
  await page.goto("/#/learn/list06/dialogue");
  const editor = page.getByLabel("学习内容", { exact: true });
  const block = ["Speaker 1: [əˈkaʊnt]", "Speaker 1: account, account, account",
    "Speaker 2: 账户", "Speaker 2: 开设账户；银行账户",
    "Speaker 1: open an account; bank account", "Speaker 2: 我该如何付款？/ 请记在我的账上。",
    "Speaker 1: How can I pay for this?", "Speaker 1: Please charge it to my account."].join("\n");
  await editor.fill(block + "\n" + block);
  await expect(page.getByText(/已识别 2 组八行内容/)).toBeVisible();
  await page.getByText("朗读与过滤设置", { exact: true }).click();
  for (const label of ["对话单词 × 1", "中文核心词义", "中文搭配", "英文搭配", "中文问答", "英文提问"]) {
    await page.getByLabel(label, { exact: true }).uncheck();
  }
  await page.locator(".learning-player").getByRole("button", { name: "播放", exact: true }).click();
  await expect.poll(() => page.evaluate(() => (window as unknown as { spoken: string[] }).spoken[0])).toBe("Please charge it to my account.");
  await page.reload();
  await expect(editor).toHaveValue(block + "\n" + block);
});

test("seven scenarios accept 30 lines, retain both English readings and filter scenes", async ({ page }) => {
  await speech(page);
  await page.goto("/#/learn/list06/scenarios");
  const editor = page.getByLabel("学习内容", { exact: true });
  const rows = ['Speaker 1: "volcano"', "Speaker 2: 名词，火山。"];
  for (let i = 1; i <= 7; i++) {
    rows.push("Speaker 2: 场景" + i + "：" + (i === 7 ? "TOEIC通知" : "情景"),
      "Speaker 1: We visited a volcano.", "Speaker 2: 我们参观了火山。",
      "Speaker 1: We visited a volcano.");
  }
  await editor.fill(rows.join("\n"));
  await expect(page.getByText(/已识别 1 组30行内容/)).toBeVisible();
  await page.getByLabel("场景播放范围").selectOption("7");
  await expect(page.getByText(/0 \/ 4|1 \/ 4/).last()).toBeVisible();
  await page.getByText("朗读与过滤设置", { exact: true }).click();
  await page.getByLabel("中文场景描述", { exact: true }).uncheck();
  await page.getByLabel("英文例句第一次", { exact: true }).uncheck();
  await page.getByLabel("例句中文翻译", { exact: true }).uncheck();
  await page.locator(".learning-player").getByRole("button", { name: "播放", exact: true }).click();
  await expect.poll(() => page.evaluate(() => (window as unknown as { spoken: string[] }).spoken[0])).toBe("We visited a volcano.");
  await page.reload();
  await expect(editor).toHaveValue(rows.join("\n"));
});


test("learning content occupies at least 70 percent on wide desktop screens", async ({ page }) => {
  for (const width of [1920, 3840]) {
    await page.setViewportSize({width, height:1080});
    await page.goto("/#/learn/list06/roots");
    await expect(page.getByLabel("学习内容", {exact:true})).toContainText("/dʒeɪl/");
    const main=await page.locator(".learning-main").boundingBox();
    const card=await page.locator(".learning-main > .learning-card").first().boundingBox();
    expect(main!.width / width).toBeGreaterThanOrEqual(0.7);
    expect(card!.width / width).toBeGreaterThanOrEqual(0.7);
    const value=await page.getByLabel("学习内容",{exact:true}).inputValue();
    expect(value.split("\n").slice(0,2)).toEqual(['Speaker 1: /dʒeɪl/', 'Speaker 1: "gaol"']);
  }
});


test("spoken rows stay centered above the player through advancement, scroll and resize", async ({page}) => {
  await speech(page);
  await page.setViewportSize({width:1440,height:900});
  await page.goto("/#/learn/list06/roots");
  await page.getByLabel("学习内容",{exact:true}).fill(Array.from({length:8},(_,i)=>`Speaker 1: "word${i}"\nSpeaker 2: 第${i}条中文讲解。`).join("\n"));
  const rows=page.locator('.learning-card > p[id^="learning-custom-"]');
  const assertCentered=async()=>expect.poll(()=>page.evaluate(()=>{
    const row=document.querySelector('.learning-card > p.reading')!;
    const rect=row.getBoundingClientRect();
    const bottom=document.querySelector('.learning-player')!.getBoundingClientRect().top;
    return Math.abs(rect.top+rect.height/2-bottom/2);
  })).toBeLessThan(3);
  await rows.nth(4).getByRole('button').click();
  await assertCentered();
  await page.evaluate(()=>window.scrollBy(0,250));
  await assertCentered();
  await page.evaluate(()=>(window as unknown as {finish:()=>void}).finish());
  await expect(rows.nth(5)).toHaveClass('reading');
  await assertCentered();
  await page.setViewportSize({width:390,height:844});
  await assertCentered();
  await rows.last().getByRole('button').click();
  await assertCentered();
});


test("dialogue hides part-of-speech prefixes in the editor, rendered rows and speech", async ({page})=>{
  await speech(page);
  await page.goto("/#/learn/list06/dialogue");
  const editor=page.getByLabel("学习内容",{exact:true});
  const block=['Speaker 1: /dʒeɪl/','Speaker 1: "gaol"','Speaker 2: n.，监狱','Speaker 2: 被送进监狱；在监狱服刑','Speaker 1: be sent to gaol; serve time in gaol','Speaker 2: 记录写了什么？/ 他被送进了监狱。','Speaker 1: What does it say?','Speaker 1: He was sent to gaol.'].join('\n');
  await editor.fill(block);
  await expect(editor).toHaveValue(block.replace('n.，',''));
  const row=page.locator('#learning-custom-2');
  await expect(row).toContainText('Speaker 2: 监狱');
  await row.getByRole('button').click();
  await expect.poll(()=>page.evaluate(()=>(window as unknown as {spoken:string[]}).spoken[0])).toBe('监狱');
  await page.reload();
  await expect(editor).toHaveValue(block.replace('n.，',''));
});
