import { describe, expect, it } from "vitest";
import { readFileSync } from "node:fs";
import { parseListening } from "../src/learning/listeningFormat";
import { parseRoots } from "../src/learning/rootsFormat";
import { parseDialogue } from "../src/learning/dialogueFormat";
import { playbackDefaults } from "../src/learning/types";

describe("simplified memory scripts", () => {
  it("keeps the initial three words and omits the second repeated-word row in legacy listening", () => {
    const parsed = parseListening('Speaker 1: /dʒeɪl/ ,/dʒeɪl/\nSpeaker 1: "gaol","gaol","gaol"\nSpeaker 2: 监狱\nSpeaker 1: "gaol","gaol","gaol","gaol","gaol","gaol"\nSpeaker 2: 一座旧监狱\nSpeaker 1: An old gaol.', playbackDefaults);
    expect(parsed.groups).toBe(1);
    expect(parsed.items).toHaveLength(5);
    expect(parsed.items.map(x => x.repeatCount)).toEqual([1,3,1,1,1]);
  });
  it("keeps source IPA visible but silent and reads roots and dialogue words once", () => {
    const roots = parseRoots('Speaker 1: "gaol","gaol","gaol"\nSpeaker 2: 监狱', playbackDefaults, {gaol:'/dʒeɪl/'});
    expect(roots.items.map(x => [x.displayText,x.speechText,x.repeatCount])).toEqual([
      ['/dʒeɪl/','',1], ['"gaol"','gaol',1], ['监狱','监狱',1],
    ]);
    const dialogue = parseDialogue(readFileSync('public/data/memory/list06/dialogue.txt','utf8'), playbackDefaults);
    expect(dialogue.groups).toBe(50);
    expect(dialogue.unmatched).toBe(0);
    expect(dialogue.items.every(x => x.repeatCount === 1)).toBe(true);
  });
});
