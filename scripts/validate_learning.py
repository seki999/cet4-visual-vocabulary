"""Validate schema, English evidence, actual tested targets, assets and coverage."""
import json
import sys
from pathlib import Path
from jsonschema import Draft202012Validator
from generate_learning import pattern

ROOT = Path(__file__).resolve().parents[1]


def validate():
    schema = json.loads((ROOT / "schemas/learning.schema.json").read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema)
    manifest = json.loads((ROOT / "public/data/manifest.json").read_text(encoding="utf-8"))
    errors, reports = [], []
    for entry in manifest["lists"]:
        lid = entry["id"]
        vocabulary = json.loads((ROOT / "public" / entry["file"]).read_text(encoding="utf-8"))["items"]
        words = {word["id"]: word for word in vocabulary}
        path = ROOT / "public/data/learning" / f"{lid}.json"
        if not path.is_file():
            errors.append(f"{lid}: missing learning file")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        schema_errors = list(validator.iter_errors(data))
        for error in schema_errors:
            errors.append(f"{lid} {list(error.absolute_path)}: {error.message}")
        if schema_errors:
            continue
        if data.get("listId") != lid:
            errors.append(f"{lid}: listId mismatch")
        coverage = {word_id: dict(wordId=word_id, word=word["word"], meaning=word["meaning"],
                                 scenes=[], dialogueLines=0, mentionedQuestions=0, testedQuestions=0,
                                 reviewedEtymology=False) for word_id, word in words.items()}
        ids = set()

        def unique(value):
            if value in ids:
                errors.append(f"{lid}: duplicate ID {value}")
            ids.add(value)

        def check_ids(values, location):
            for word_id in values:
                if word_id not in words:
                    errors.append(f"{lid} {location}: unknown or other-list wordId {word_id}")

        def check_line(line, location):
            check_ids(line["wordIds"], location)
            for word_id in line["wordIds"]:
                if word_id in words and not pattern(words[word_id]["word"]).search(line["en"]):
                    errors.append(f"{lid} {location}: declared {word_id} {words[word_id]['word']} absent from English line")

        def check_image(src):
            target = (ROOT / "public" / src).resolve()
            if not target.is_relative_to((ROOT / "public/images").resolve()) or not target.is_file():
                errors.append(f"{lid}: invalid or missing image {src}")

        for root in data["roots"]:
            check_ids([root["wordId"]], "root")
            if root["reviewed"] and (not root["etymology"] or not root["sources"]):
                errors.append(f"{lid}: reviewed root must have etymology and sources")
            if root["wordId"] in coverage:
                coverage[root["wordId"]]["reviewedEtymology"] = root["reviewed"]
        if len({row["wordId"] for row in data["roots"]}) != len(data["roots"]):
            errors.append(f"{lid}: duplicate root entries")
        for dialogue in data["dialogues"]:
            unique(dialogue["id"])
            if {character["speaker"] for character in dialogue["characters"]} != {"1", "2"}:
                errors.append(f"{lid}: dialogue needs two distinct speakers")
            for line in dialogue["lines"]:
                unique("dialogue-" + line["id"])
                check_line(line, dialogue["id"])
                for word_id in line["wordIds"]:
                    if word_id in coverage:
                        coverage[word_id]["dialogueLines"] += 1
        for scene in data["scenarios"]:
            unique(scene["id"])
            if scene.get('image'):
                check_image(scene['image'])
            elif scene.get('imagePending') is not True:
                errors.append(f'{lid}: missing scene image must be explicitly pending')
            counts = {}
            for line in scene["lines"]:
                unique(line["id"])
                check_line(line, scene["id"])
                for word_id in line["wordIds"]:
                    if word_id in words:
                        counts[word_id] = counts.get(word_id, 0) + len(pattern(words[word_id]["word"]).findall(line["en"]))
            for word_id, count in counts.items():
                coverage[word_id]["scenes"].append(dict(id=scene["id"], title=scene["title"], count=count))
            check_ids([note["wordId"] for note in scene["notes"]], scene["id"])
            for q in scene["questions"]:
                if q["answer"] >= len(q["options"]):
                    errors.append(f"{lid}: scenario answer index out of range")
        parts = set()
        for q in data["toeic"]:
            unique(q["id"])
            parts.add(q["part"])
            check_ids(q["wordIds"], q["id"])
            check_ids(q["testedWordIds"], q["id"])
            if not set(q["testedWordIds"]).issubset(q["wordIds"]):
                errors.append(f"{lid}: tested IDs must also be related IDs")
            if q["answer"] >= len(q["options"]):
                errors.append(f"{lid}: quiz answer index out of range")
                continue
            if len(q["options"]) != len(set(q["options"])):
                errors.append(f"{lid}: duplicate answer choices")
            if q["part"] <= 4 and not q["transcript"]:
                errors.append(f"{lid}: listening item has no transcript")
            if q["part"] == 1 and not q.get("image"):
                errors.append(f"{lid}: Part 1 has no photograph")
            if q["part"] >= 6 and not q["passage"]:
                errors.append(f"{lid}: reading item has no passage")
            if q.get("image"):
                check_image(q["image"])
            if q["part"] in (5, 6):
                if not q["testedWordIds"] or "____" not in q["prompt"] + q["passage"]:
                    errors.append(f"{lid}: cloze must declare tested targets and contain a blank")
                for word_id in q["testedWordIds"]:
                    if word_id in words and not pattern(words[word_id]["word"]).fullmatch(q["options"][q["answer"]]):
                        errors.append(f"{lid}: correct cloze answer does not assess {word_id}")
            for word_id in q["wordIds"]:
                if word_id in coverage:
                    coverage[word_id]["mentionedQuestions"] += 1
            for word_id in q["testedWordIds"]:
                if word_id in coverage:
                    coverage[word_id]["testedQuestions"] += 1
        for word_id, row in coverage.items():
            if not row["scenes"]:
                errors.append(f"{lid}: scenario omission {word_id} {row['word']}")
            if not row["dialogueLines"]:
                errors.append(f"{lid}: dialogue omission {word_id} {row['word']}")
            if not row["testedQuestions"]:
                errors.append(f"{lid}: target not actually assessed {word_id} {row['word']}")
        pending_parts = set(data.get('pendingParts', []))
        if pending_parts - {1} or pending_parts & parts or parts | pending_parts != set(range(1, 8)):
            errors.append(f"{lid}: TOEIC Parts 1–7 not all available")
        if not any("TOEIC" in scene["kind"] for scene in data["scenarios"]):
            errors.append(f"{lid}: no business scenario")
        reports.append(dict(listId=lid, words=len(words), scenarios=len(data["scenarios"]),
                            reviewedRoots=sum(row["reviewedEtymology"] for row in coverage.values()),
                            basicRootCards=len(data["roots"]), dialogueCovered=sum(bool(row["dialogueLines"]) for row in coverage.values()),
                            scenarioCovered=sum(bool(row["scenes"]) for row in coverage.values()),
                            testedCovered=sum(bool(row["testedQuestions"]) for row in coverage.values()),
                            questions=len(data["toeic"]), parts=sorted(parts),
                            pendingParts=sorted(pending_parts), pendingSceneImages=sum(s.get('imagePending', False) for s in data['scenarios']),
                            pendingEditorialQuestions=sum(not q["reviewed"] for q in data["toeic"]),
                            vocabulary=list(coverage.values())))
    report = dict(schemaVersion=1, lists=reports, totalWords=sum(row["words"] for row in reports),
                  etymologyPending=sum(row["words"] - row["reviewedRoots"] for row in reports), errors=errors,
                  counting="wordId-aware English-body matching with common inflections. Repeated homographs in a tagged line share lexical occurrence counts. TOEIC tested IDs are counted separately from related mentions.")
    (ROOT / "docs/learning-coverage.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    for row in reports:
        print(f"{row['listId']}: {row['scenarioCovered']}/{row['words']} scene, {row['dialogueCovered']}/{row['words']} dialogue, {row['testedCovered']}/{row['words']} assessed, roots {row['reviewedRoots']}/{row['words']} reviewed")
    for error in errors:
        print(error)
    return len(errors)


if __name__ == "__main__":
    sys.exit(1 if validate() else 0)
