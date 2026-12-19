"""Expand data-source/visual/authoring/<list>.py into data-source/visual/<list>.visual.json.

Usage: python scripts/visual_author.py list01 [list02 ...]
Then run: node scripts/visual-data.ts generate <list> && node scripts/visual-data.ts validate <list>
"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import visual_dsl  # noqa: E402


def segments(list_id):
    out = subprocess.run(["node", "scripts/visual-brief.ts", list_id, "--json"], cwd=ROOT, capture_output=True, check=True)
    return json.loads(out.stdout.decode("utf8"))


def author(list_id):
    visual_dsl.ENTRIES.clear()
    path = ROOT / "data-source" / "visual" / "authoring" / f"{list_id}.py"
    if path.exists():
        spec = importlib.util.spec_from_file_location(f"authoring_{list_id}", path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
    segs = segments(list_id)
    result, problems = {}, []
    for wid, entry in visual_dsl.ENTRIES.items():
        if wid not in segs:
            problems.append(f"{wid}: not in {list_id}")
            continue
        word, seg = segs[wid]["word"], segs[wid]["segments"]
        ids = list(segs)
        sense = sum(1 for other in ids[: ids.index(wid)] if segs[other]["word"].lower() == word.lower())
        scenes = []
        for scene in entry["scenes"]:
            if scene["template"] == "polysemy":
                scene = {**scene, "center": scene["center"] or word, "active": sense if scene["active"] is None else scene["active"]}
            scenes.append(scene)
        binds = []
        for n, scene_id, beat in entry["binds"]:
            if n >= len(seg):
                problems.append(f"{wid} {word}: segment {n} beyond {len(seg)}")
                continue
            cue = seg[n]
            if any(cue in earlier for earlier in seg[:n]):
                problems.append(f"{wid} {word}: segment {n} repeats an earlier one")
            binds.append([cue, scene_id, beat])
        if not binds or entry["binds"][0][0] != 0:
            problems.append(f"{wid} {word}: segment 0 must be bound")
        row = {"scenes": scenes, "binds": binds}
        if entry["emblem"]:
            row["emblem"] = entry["emblem"]
        if entry["intro"]:
            row["intro"] = list(entry["intro"])
        if entry["d"]:
            row["derivatives"] = [{"word": w, "zh": z} for w, z in entry["d"]]
        result[wid] = row
    extension = ROOT / 'data-source/visual/group19' / f'{list_id}.json'
    if extension.exists():
        extra = json.loads(extension.read_text(encoding='utf-8'))
        overlap = set(result) & set(extra)
        if overlap:
            problems.append(f'{list_id}: duplicate extension entries {sorted(overlap)}')
        result.update(extra)
    missing = [w for w in segs if w not in result]
    if missing:
        problems.append(f"{list_id}: no authoring for {', '.join(missing)}")
    out = ROOT / "data-source" / "visual" / f"{list_id}.visual.json"
    out.write_text(json.dumps(dict(sorted(result.items())), ensure_ascii=False, indent=1) + "\n", encoding="utf8", newline="\n")
    print(f"{list_id}: {len(result)} records -> {out.relative_to(ROOT)}")
    for p in problems:
        print("  problem:", p)
    return not problems


if __name__ == "__main__":
    ok = all([author(l) for l in sys.argv[1:]])
    sys.exit(0 if ok else 1)
