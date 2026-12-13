"""Compact authoring helpers for visual memory scenes.

Each data-source/visual/authoring/<list>.py file calls W(...) once per record. Narration binds are
given by segment number; scripts/visual_author.py turns them into the cue text that the engine
matches, using the segments that scripts/visual-brief.ts prints, and writes
data-source/visual/<list>.visual.json.
"""

ENTRIES = {}


def P(id="senses", active=None, center=None, senses=None):
    """Polysemy branches. Empty senses are filled from every record with the same spelling;
    active defaults to this record's place among them."""
    return {"id": id, "template": "polysemy", "center": center, "senses": [
        {"label": s[0], "zh": s[1], **({"note": s[2]} if len(s) > 2 else {})} for s in (senses or [])], "active": active}


def F(id, nodes, edges):
    """Flow chart. nodes: "id|text|zh; ...", edges: "a>b|label; ..."."""
    ns = []
    for part in nodes.split(";"):
        bits = [b.strip() for b in part.split("|")]
        ns.append({"id": bits[0], "text": bits[1], **({"zh": bits[2]} if len(bits) > 2 and bits[2] else {})})
    es = []
    for part in edges.split(";"):
        ends, label = [b.strip() for b in part.split("|")]
        a, b = [x.strip() for x in ends.split(">")]
        es.append({"from": a, "to": b, "label": label})
    return {"id": id, "template": "flow", "nodes": ns, "edges": es}


def M(id, base, parts, steps):
    """Morph split: parts [(text, kind, meaning)], steps [(result, rule, highlight?)]."""
    return {"id": id, "template": "morph", "base": base,
            "parts": [{"text": t, "kind": k, "meaning": m} for t, k, m in parts],
            "steps": [{"result": s[0], "rule": s[1], **({"highlight": s[2]} if len(s) > 2 else {})} for s in steps]}


def T(id, root, zh, branches):
    """3D growth tree: branches [(word, zh, rule?)]."""
    return {"id": id, "template": "tree3d", "root": root, "zh": zh,
            "branches": [{"word": b[0], "zh": b[1], **({"rule": b[2]} if len(b) > 2 else {})} for b in branches]}


def m(id, kind, pos, label, info, s=None, r=None, **options):
    spec = {"id": id, "kind": kind, "pos": list(pos), "label": label, "info": info}
    if s is not None:
        spec["scale"] = s
    if r is not None:
        spec["rot"] = r
    if options:
        spec["options"] = options
    return spec


def b(focus=None, action=None, caption=None):
    beat = {"focus": focus}
    if action:
        beat["action"] = action
    if caption:
        beat["caption"] = caption
    return beat


def O(id, models, beats, ground=None, sky=None, act=False):
    """3D scene (object3d, or action3d with act=True)."""
    scene = {"id": id, "template": "action3d" if act else "object3d", "models": models, "beats": beats}
    if ground:
        scene["ground"] = ground
    if sky:
        scene["sky"] = sky
    return scene


def A(id, kind, **labels):
    return {"id": id, "template": "abstract", "kind": kind, "labels": labels}


def H(id, cards, same, note):
    """Sound comparison: cards [(text, ipa, zh)]."""
    return {"id": id, "template": "homophone", "cards": [{"text": t, "ipa": i, "zh": z} for t, i, z in cards], "same": same, "note": note}


def R(id, center, zh, **groups):
    """Relation graph: groups synonym=[(w, zh)], antonym=..., contrast=..., relative=..., related=..."""
    return {"id": id, "template": "relations", "center": center, "zh": zh,
            "groups": [{"type": k, "words": [{"w": w[0], **({"zh": w[1]} if len(w) > 1 else {})} for w in v]} for k, v in groups.items()]}


def W(wid, scenes, binds, emblem=None, intro=None, d=None):
    """One record. binds: [(segment number, scene id, beat)]; d: derivatives [(word, zh)]."""
    ENTRIES[wid] = {"scenes": scenes, "binds": binds, "emblem": emblem, "intro": intro, "d": d}
