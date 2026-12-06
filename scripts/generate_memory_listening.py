"""Build six-line listening scripts from the checked-in paired vocabulary examples."""
import json
from pathlib import Path

from generate_learning import OVERRIDES, pattern

DATA = Path(__file__).resolve().parents[1] / "public/data"

def build():
    manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    total = 0
    for row in manifest["lists"]:
        list_id = row["id"]
        vocabulary = json.loads((DATA / f"{list_id}.json").read_text(encoding="utf-8"))
        lines = []
        for record in vocabulary["items"]:
            word = record["word"]
            en, zh = OVERRIDES.get(record["id"], (record["example"]["en"], record["example"]["zh"]))
            if not pattern(word).search(en):
                raise ValueError(f"Example missing {word}: {en}")
            pos = {"n.": "名词", "v.": "动词", "vt.": "及物动词", "vi.": "不及物动词",
                   "adj.": "形容词", "adv.": "副词", "prep.": "介词", "conj.": "连词"}.get(
                   record["partOfSpeech"], record["partOfSpeech"])
            repeated = json.dumps(word, ensure_ascii=False)
            uk, us = record["ipa"]["uk"], record["ipa"]["us"]
            coll = record["collocation"]
            lines.extend([
                f"Speaker 1: {uk} ,{us}",
                "Speaker 1: " + ",".join([repeated] * 3),
                f"Speaker 2: {pos}，{record['meaning']}。常见搭配：{coll['en']}，{coll['zh']}。",
                "Speaker 1: " + ",".join([repeated] * 6),
                f"Speaker 2: {zh}",
                f"Speaker 1: {en}",
            ])
            total += 1
        target = DATA / "memory" / list_id / "listening.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Built {total} listening groups for {len(manifest['lists'])} lists.")

if __name__ == "__main__":
    build()
