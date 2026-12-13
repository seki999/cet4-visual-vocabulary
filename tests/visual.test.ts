import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import { readFileSync } from "node:fs";
import vocabulary from "../public/data/list07.json";
import learning from "../public/data/learning/list07.json";
import published from "../public/data/visual/list07.json";
import authoring from "../data-source/visual/list07.visual.json";
import { buildVisualList, parseRootsGroups, segmentExplanation } from "../src/visual/build";
import { VisualPlayer, type VisualSnapshot } from "../src/visual/engine";
import { modelKinds } from "../src/visual/three/kinds";
import { builtKinds } from "../src/visual/three/models";
import { abstractKinds } from "../src/visual/abstractKinds";
import { drawnKinds } from "../src/visual/abstract";
import { registeredTemplates } from "../src/visual/registry";
import { templateIds, type VisualAuthoring, type VisualList, type VisualWord } from "../src/visual/types";
import { normalizeRootsText } from "../src/learning/rootsFormat";
import type { List } from "../src/types";
import type { RootEntry } from "../src/learning/types";

const rootsText = normalizeRootsText(readFileSync("public/data/memory/list07/roots.txt", "utf8"));

describe("visual data", () => {
  it("published List07 file is up to date with its sources", () => {
    const built = buildVisualList(vocabulary as List, learning.roots as RootEntry[], rootsText, authoring as unknown as Record<string, VisualAuthoring>);
    expect(JSON.parse(JSON.stringify(built))).toEqual(published);
  });
  it("keeps every record, IPA and narration in source order", () => {
    const groups = parseRootsGroups(rootsText);
    const data = published as VisualList;
    expect(data.words).toHaveLength(50);
    data.words.forEach((w, i) => {
      expect(w.wordId).toBe(vocabulary.items[i].id);
      expect(w.sourceIpa).toBe(groups[i].ipa);
      expect(w.steps.filter((s) => s.kind === "explain").map((s) => s.text).join("")).toBe(segmentExplanation(groups[i].explanation).join(""));
      expect(w.steps[0]).toMatchObject({ kind: "word", text: groups[i].word, lang: "en", speaker: "1" });
    });
  });
  it("gives each sense and pronunciation of one spelling its own record", () => {
    const sow = (published as VisualList).words.filter((w) => w.word === "sow");
    expect(sow.map((w) => w.sense)).toEqual([{ index: 0, count: 3 }, { index: 1, count: 3 }, { index: 2, count: 3 }]);
    expect(sow[2].ipa.us).toBe("/saʊ/");
  });
  it("uses all twelve templates across List07", () => {
    const used = new Set((published as VisualList).words.flatMap((w) => w.templates));
    expect([...used].sort()).toEqual([...templateIds].sort());
  });
  it("splits narration into semantic segments without losing text", () => {
    const text = "动词表示煎炸，过去式 fried，把 y 改为 i 加 ed；现在分词 frying 保留 y。";
    expect(segmentExplanation(text)).toEqual(["动词表示煎炸，过去式 fried，把 y 改为 i 加 ed；", "现在分词 frying 保留 y。"]);
    expect(segmentExplanation("形容词，纯粹的；完全的。")).toEqual(["形容词，纯粹的；完全的。"]);
  });
});

describe("template registry", () => {
  it("registers every template id and every procedural model and abstract kind", () => {
    expect(registeredTemplates().map((t) => t.id).sort()).toEqual([...templateIds].sort());
    expect([...builtKinds].sort()).toEqual([...modelKinds].sort());
    expect([...drawnKinds].sort()).toEqual([...abstractKinds].sort());
  });
});

function mockSynth() {
  const spoken: SpeechSynthesisUtterance[] = [];
  const synth = { cancel: vi.fn(), pause: vi.fn(), resume: vi.fn(), paused: false, getVoices: () => [], speak: (u: SpeechSynthesisUtterance) => spoken.push(u) };
  return { synth: synth as unknown as SpeechSynthesis, spoken };
}
const words = (published as VisualList).words.slice(0, 3) as VisualWord[];
function setup() {
  const { synth, spoken } = mockSynth();
  const snaps: VisualSnapshot[] = [];
  const player = new VisualPlayer(synth, (s) => snaps.push(s), (lang) => ({ lang: lang === "zh" ? "zh-CN" : "en-US", voiceURI: "", rate: 1, volume: 1 }), () => ({}) as SpeechSynthesisUtterance);
  player.setWords(words);
  const finish = () => {
    const u = spoken[spoken.length - 1];
    u.onend?.({} as SpeechSynthesisEvent);
    vi.advanceTimersByTime(1000);
  };
  return { player, spoken, snaps, synth, finish };
}

describe("visual player", () => {
  beforeEach(() => vi.useFakeTimers());
  afterEach(() => vi.useRealTimers());
  it("speaks one step at a time and advances to the next step and word", () => {
    const { player, spoken, finish } = setup();
    player.play(0);
    vi.advanceTimersByTime(50);
    expect(spoken).toHaveLength(1);
    expect(spoken[0].text).toBe("sheer");
    const steps = player.currentSteps().length;
    for (let i = 0; i < steps; i++) { finish(); }
    expect(player.snapshot.word).toBe(1);
    expect(spoken).toHaveLength(steps + 1);
  });
  it("ignores a late end event from the previous word after switching", () => {
    const { player, spoken } = setup();
    player.play(0);
    vi.advanceTimersByTime(50);
    const old = spoken[0];
    player.select(2);
    vi.advanceTimersByTime(50);
    old.onend?.({} as SpeechSynthesisEvent);
    vi.advanceTimersByTime(2000);
    expect(player.snapshot).toMatchObject({ word: 2, step: 0 });
    expect(spoken).toHaveLength(2);
  });
  it("pause cancels speech and resume restarts the same segment", () => {
    const { player, spoken, synth, finish } = setup();
    player.play(0);
    vi.advanceTimersByTime(50);
    finish();
    vi.advanceTimersByTime(50);
    player.pause();
    expect(synth.cancel).toHaveBeenCalled();
    expect(player.snapshot.state).toBe("paused");
    vi.advanceTimersByTime(60000);
    expect(spoken).toHaveLength(2);
    player.resume();
    vi.advanceTimersByTime(50);
    expect(spoken).toHaveLength(3);
    expect(spoken[2].text).toBe(spoken[1].text);
  });
  it("active recall waits, then reveals the answer automatically", () => {
    const { player, spoken, finish } = setup();
    player.setOptions({ recall: true, recallMs: 1000 });
    player.play(0);
    vi.advanceTimersByTime(50);
    finish();
    expect(player.snapshot.state).toBe("recall");
    expect(player.snapshot.revealed).toBe(false);
    vi.advanceTimersByTime(1300);
    expect(player.snapshot).toMatchObject({ state: "playing", revealed: true });
    vi.advanceTimersByTime(50);
    expect(spoken).toHaveLength(2);
  });
  it("loops the list and stops cleanly at the end without looping", () => {
    const { player, finish } = setup();
    player.play(2);
    vi.advanceTimersByTime(50);
    for (let i = 0; i < player.currentSteps().length; i++) finish();
    expect(player.snapshot.state).toBe("completed");
    player.setOptions({ loop: "list" });
    player.play(2);
    vi.advanceTimersByTime(50);
    for (let i = 0; i < player.currentSteps().length; i++) finish();
    expect(player.snapshot).toMatchObject({ state: "playing", word: 0 });
  });
  it("falls back to timers when speech synthesis is missing", () => {
    const player = new VisualPlayer(undefined, () => {}, () => ({ lang: "en-US", voiceURI: "", rate: 1, volume: 1 }));
    player.setWords(words);
    player.play(0);
    vi.advanceTimersByTime(120000);
    expect(player.snapshot.state).toBe("completed");
  });
});
