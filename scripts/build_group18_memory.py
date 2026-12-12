"""Build the eighteenth workbook's authored offline memory scripts, preserving older entries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "public/data"
SOURCE = ROOT / "data-source/group18-learning.json"

def build():
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    extra = (ROOT / "data-source/group18-scenes-extra.txt").read_text(encoding="utf-8").strip()
    for block in extra.split("\n\n"):
        lines = block.splitlines()
        source["scenarios"][lines[0]] = [dict(zip(("en", "zh"), row.split("|", 1))) for row in lines[1:]]
    for word, scenes in source["scenarios"].items():
        if len(scenes) != 7:
            raise ValueError(f"{word}: expected seven authored scenes")
    entries = source["entries"]
    root_lessons = {row['wordId']: row['text'] for row in json.loads((ROOT / 'data-source/roots-lessons.json').read_text(encoding='utf-8'))['lessons']}
    for path in sorted(DATA.glob("list*.json")):
        records = json.loads(path.read_text(encoding="utf-8"))["items"]
        if not any(word["id"] in entries for word in records):
            continue
        folder = DATA / "memory" / path.stem
        folder.mkdir(parents=True, exist_ok=True)
        older = [word for word in records if word["id"] not in entries]
        for mode, size in (("listening", 5), ("roots", 3), ("dialogue", 8), ("scenarios", 30)):
            target = folder / (mode + ".txt")
            count = len({word["word"].lower() for word in older}) if mode == "scenarios" else len(older)
            existing = [line for line in target.read_text(encoding="utf-8").splitlines() if line.strip()] if target.exists() else []
            if len(existing) < count * size:
                raise ValueError(f"Missing older records in {target}")
            lines = existing[:count * size]
            seen = {word["word"].lower() for word in older}
            for word in records:
                if word["id"] not in entries:
                    continue
                entry = entries[word["id"]]
                quoted = json.dumps(word["word"], ensure_ascii=False)
                en, zh = word["example"]["en"], word["example"]["zh"]
                if word["id"] == "v000340":
                    en = "The worker herded the cattle back into the enclosure."
                if mode == "listening":
                    lines += [f"Speaker 1: {word['ipa']['uk']} ,{word['ipa']['us']}",
                              "Speaker 1: " + ",".join([quoted] * 3),
                              f"Speaker 2: {word['meaning']}。常见搭配：{word['collocation']['en']}，{word['collocation']['zh']}。",
                              f"Speaker 2: {zh}", f"Speaker 1: {en}"]
                elif mode == "roots":
                    lines += [f"Speaker 1: {word['ipa']['us']}", f"Speaker 1: {quoted}",
                              f"Speaker 2: {root_lessons[word['id']]}"]
                elif mode == "dialogue":
                    lines += [f"Speaker 1: {word['ipa']['us']}", f"Speaker 1: {quoted}",
                              f"Speaker 2: {word['meaning']}", f"Speaker 2: {entry['collocations']['zh']}",
                              f"Speaker 1: {entry['collocations']['en']}",
                              f"Speaker 2: {entry['question']['zh']} / {entry['answer']['zh']}",
                              f"Speaker 1: {entry['question']['en']}", f"Speaker 1: {entry['answer']['en']}"]
                elif word["word"].lower() not in seen:
                    seen.add(word["word"].lower())
                    meanings = list(dict.fromkeys(w["meaning"] for w in records if w["word"] == word["word"]))
                    lines += [f"Speaker 1: {quoted}", "Speaker 2: " + "；".join(meanings) + "。"]
                    labels = ["TOEIC 商务应用", "日常生活", "旅行见闻", "学校教育", "科技与研究", "文化与故事", "安全与应对"]
                    for index, scene in enumerate(source["scenarios"][word["word"]]):
                        lines += [f"Speaker 2: 场景{index+1}：{labels[index]}，{scene['zh']}",
                                  f"Speaker 1: {scene['en']}", f"Speaker 2: {scene['zh']}", f"Speaker 1: {scene['en']}"]
            target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    # Synchronize the aggregate authoring sources from this batch's editable notes.
    path = ROOT / "data-source/learning-stories.json"
    stories = json.loads(path.read_text(encoding="utf-8"))
    batch_stories = json.loads((ROOT / "data-source/group18-stories.json").read_text(encoding="utf-8"))
    stories["list07"]["scenarios"] = stories["list07"]["scenarios"][:7] + batch_stories["list07Extension"]
    stories["list08"] = batch_stories["list08"]
    for lid in ("list07", "list08"):
        for scene in stories[lid]["scenarios"]:
            if isinstance(scene["question"], list):
                scene["question"] = dict(zip(("prompt", "options", "answer", "explanation"), scene["question"]))
    path.write_text(json.dumps(stories, ensure_ascii=False, indent=2), encoding="utf-8")
    path = ROOT / "data-source/learning-roots.json"
    roots = [row for row in json.loads(path.read_text(encoding="utf-8")) if row["wordId"] not in entries]
    for vocab in sorted(DATA.glob("list*.json")):
        for word in json.loads(vocab.read_text(encoding="utf-8"))["items"]:
            if word["id"] in entries:
                roots.append(dict(wordId=word["id"], reviewed=False,
                                  parts=[dict(text=word["word"], kind="whole", meaning="整体词形")],
                                  etymology="", mnemonic=root_lessons[word['id']],
                                  relatives=[], synonyms=[], antonyms=[], sources=[]))
    path.write_text(json.dumps(roots, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Built four memory modes for {len(entries)} new sense-specific records.")

if __name__ == "__main__":
    build()
