// Prints a compact authoring brief per word: source data plus numbered narration segments.
// Usage: node scripts/visual-brief.ts list01 [--json]   (--json prints {wordId: segments})
import { existsSync, readFileSync } from "node:fs";
import { matchGroups, parseRootsGroups, segmentExplanation } from "../src/visual/build.ts";

const read = (path: string) => JSON.parse(readFileSync(path, "utf8"));
const listId = process.argv[2];
const list = read(`public/data/${listId}.json`);
const learningPath = `public/data/learning/${listId}.json`;
const roots: { wordId?: string; id?: string; parts?: { text: string; kind: string; meaning: string }[]; synonyms?: string[]; antonyms?: string[] }[] =
  existsSync(learningPath) ? read(learningPath).roots : [];
let text = readFileSync(`public/data/memory/${listId}/roots.txt`, "utf8");
for (const [a, b] of read("src/learning/rootsEditorialPhrases.json") as [string, string][]) text = text.replaceAll(a, b);
const groups = matchGroups(list, parseRootsGroups(text));
if (process.argv.includes("--json")) {
  const out: Record<string, { word: string; segments: string[] }> = {};
  for (const w of list.items) out[w.id] = { word: w.word, segments: segmentExplanation(groups.get(w.id)?.explanation ?? "") };
  console.log(JSON.stringify(out));
  process.exit(0);
}
for (const w of list.items) {
  const r = roots.find((x) => (x.wordId ?? x.id) === w.id);
  const parts = (r?.parts ?? []).filter((p) => p.kind !== "whole").map((p) => `${p.text}(${p.kind}:${p.meaning})`).join(" ");
  console.log(`## ${w.id} ${w.word} ${w.partOfSpeech} | ${w.meaning} | ${w.collocation?.en ?? ""}=${w.collocation?.zh ?? ""}`);
  if (parts) console.log(`  parts: ${parts}`);
  if (r?.synonyms?.length || r?.antonyms?.length) console.log(`  syn: ${(r.synonyms ?? []).join(",")} ant: ${(r.antonyms ?? []).join(",")}`);
  const g = groups.get(w.id);
  segmentExplanation(g?.explanation ?? "").forEach((s, i) => console.log(`  ${i}. ${s}`));
}
