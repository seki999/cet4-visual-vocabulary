"""Verify list/sense order, speaker formatting, and public learning coverage."""
import json
import re
import sys
from pathlib import Path

from generate_learning import pattern

DATA = Path(__file__).resolve().parents[1] / "public/data"
SEQUENCE = {"listening": "11221", "roots": "112", "dialogue": "11221211", "scenarios": "12" + "2121" * 7}
LINE = re.compile(r"^Speaker ([12]): (\S.*)$")
IPA_PAIR = re.compile(r"^/[^/]+/\s*,\s*/[^/]+/$")
IPA = re.compile(r"^\[[^\]]+\]$|^/[^/]+/$")

def words_for(records, mode):
    words = [r["word"] for r in records]
    return list(dict.fromkeys(words)) if mode == "scenarios" else words

def contents(path):
    for index, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = LINE.fullmatch(line)
        if not match:
            raise ValueError(f"{path.name}: invalid format on line {index}")
        yield match[1], match[2]

def check(path, mode, expected):
    rows = list(contents(path))
    seq = SEQUENCE[mode]
    if len(rows) != len(expected) * len(seq):
        raise ValueError(f"expected {len(expected)} {mode} groups, got {len(rows)}/{len(seq)} lines")
    for n, word in enumerate(expected):
        sl = rows[n * len(seq):(n + 1) * len(seq)]
        who, body = zip(*sl)
        if "".join(who) != seq:
            raise ValueError(f"{word}: wrong speaker sequence in group {n+1}")
        idx = 1 if mode in ("listening", "roots", "dialogue") else 0
        parts = [x.strip().strip('\"“”') for x in body[idx].split(",")]
        count = 3 if mode == "listening" else 1
        if parts != [word] * count:
            raise ValueError(f"expected {word} in group {n+1}: {body[idx]}")
        if mode == "listening":
            if not IPA_PAIR.fullmatch(body[0]):
                raise ValueError(f"{word}: wrong listening IPA or repeats")
        if mode in ("listening", "dialogue") and not pattern(word).search(body[-1]):
            raise ValueError(f"{word}: no target word in English example/answer")
        if mode == "roots" and not IPA.fullmatch(body[0]):
            raise ValueError(f"{word}: missing root IPA")
        if mode == "dialogue":
            if not IPA.fullmatch(body[0]) or len(re.findall(r"[\w]+(?:['’\-][\w]+)*", body[7])) > 7:
                raise ValueError(f"{word}: invalid IPA or answer over 7 words")
            en, zh = len(body[4].split(";")), len(re.split(r"[；;]", body[3]))
            if not 2 <= en <= 4 or zh != en:
                raise ValueError(f"{word}: expected 2–4 aligned collocations, got {en}/{zh}")
        if mode == "scenarios":
            names = body[2::4]
            examples = body[3::4]
            if (examples != body[5::4] or len(set(examples)) != 7
                    or any(not pattern(word).search(example) for example in examples)
                    or any(not x.startswith("场景") for x in names)
                    or not any("TOEIC" in x.upper() or "托业" in x for x in names)):
                raise ValueError(f"{word}: duplicate/mismatched examples or missing scene labels")
    return len(expected)

def main():
    manifest = json.loads((DATA / "manifest.json").read_text(encoding="utf-8"))
    totals = {mode: 0 for mode in SEQUENCE}
    errors = []
    selected = set(sys.argv[1:])
    for entry in manifest["lists"]:
        lid = entry["id"]
        records = json.loads((DATA / f"{lid}.json").read_text(encoding="utf-8"))["items"]
        for mode in SEQUENCE:
            if selected and mode not in selected and lid not in selected:
                continue
            try:
                totals[mode] += check(DATA / "memory" / lid / (mode + ".txt"), mode, words_for(records, mode))
            except (OSError, ValueError) as error:
                errors.append(f"{lid}/{mode}: {error}")
    print(totals)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
