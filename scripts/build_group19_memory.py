"""Build authored workbook-19 memory content while preserving all earlier records."""
import json
from pathlib import Path
from generate_roots_lessons import build as build_roots
from generate_dialogue_lessons import build as build_dialogues

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'public/data'
FIRST, LAST = 388, 463


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def build():
    groups = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(DATA.glob('list*.json'))]
    notes = json.loads((ROOT / 'data-source/group19-roots.json').read_text(encoding='utf-8'))
    short_dialogues = {}
    for raw in (ROOT / 'data-source/group19-dialogues.txt').read_text(encoding='utf-8').splitlines():
        number, en, zh, q, qzh, a, azh = raw.split('|')
        short_dialogues[f'v{int(number):06d}'] = dict(collocationEn=en, collocationZh=zh, questionEn=q,
                                                     answerEn=a, contextZh=qzh + ' / ' + azh)
    scenes = {}
    for block in (ROOT / 'data-source/group19-scenes.txt').read_text(encoding='utf-8').split('# '):
        if not block.strip():
            continue
        word, *lines = block.strip().splitlines()
        scenes[word] = [dict(zip(('en', 'zh'), line.split('|'))) for line in lines]
        assert len(scenes[word]) == 7, word
    roots_path = ROOT / 'data-source/roots-lessons.json'
    dialogue_path = ROOT / 'data-source/dialogue-lessons.json'
    roots_source = json.loads(roots_path.read_text(encoding='utf-8'))
    dialogue_source = json.loads(dialogue_path.read_text(encoding='utf-8'))
    roots = {row['wordId']: row for row in roots_source['lessons']}
    dialogues = {row['wordId']: row for row in dialogue_source['lessons']}
    for group in groups:
        seen = {}
        for word in group['items']:
            number = int(word['id'][1:])
            key = word['word'].lower()
            previous = seen.get(key)
            if FIRST <= number <= LAST:
                meaning = word['meaning']
                text = (f"{meaning}。{word['collocation']['en']} 表示{word['collocation']['zh']}。" if previous else notes[word['word']])
                roots[word['id']] = dict(wordId=word['id'], word=word['word'], listId=group['id'], text=text,
                                         firstOccurrence=previous is None, sharedWith=previous)
                if word['word'] == 'thermometer':
                    roots[word['id']]['sources'] = ['https://www.etymonline.com/word/thermometer']
                if word['word'] == 'appropriate':
                    roots[word['id']]['sources'] = ['https://dictionary.cambridge.org/dictionary/english/appropriate']
                dialogues[word['id']] = dict(wordId=word['id'], word=word['word'], listId=group['id'],
                    ipa=word['ipa']['us'], wordLine=json.dumps(word['word'], ensure_ascii=False), meaning=meaning,
                    **short_dialogues[word['id']])
            seen.setdefault(key, word['id'])
    roots_source['lessons'] = list(roots.values())
    dialogue_source['lessons'] = list(dialogues.values())
    write_json(roots_path, roots_source)
    write_json(dialogue_path, dialogue_source)
    build_roots()
    build_dialogues()
    labels = ['TOEIC 商务应用', '日常生活', '旅行见闻', '校园学习', '科技观察', '故事与文化', '社区活动']
    for group in groups:
        newer = [w for w in group['items'] if FIRST <= int(w['id'][1:]) <= LAST]
        if not newer:
            continue
        older = [w for w in group['items'] if int(w['id'][1:]) < FIRST]
        folder = DATA / 'memory' / group['id']
        folder.mkdir(parents=True, exist_ok=True)
        for mode, size in [('listening', 5), ('scenarios', 30)]:
            path = folder / (mode + '.txt')
            old_count = len(older) if mode == 'listening' else len({w['word'].lower() for w in older})
            lines = path.read_text(encoding='utf-8').splitlines()[:old_count * size] if path.exists() else []
            assert len(lines) == old_count * size
            seen = {w['word'].lower() for w in older}
            for word in newer:
                quoted = json.dumps(word['word'], ensure_ascii=False)
                if mode == 'listening':
                    lines += [f"Speaker 1: {word['ipa']['uk']} ,{word['ipa']['us']}",
                              'Speaker 1: ' + ','.join([quoted] * 3),
                              f"Speaker 2: {word['meaning']}。常见搭配：{word['collocation']['en']}，{word['collocation']['zh']}。",
                              f"Speaker 2: {word['example']['zh']}", f"Speaker 1: {word['example']['en']}"]
                elif word['word'].lower() not in seen:
                    seen.add(word['word'].lower())
                    meanings = list(dict.fromkeys(w['meaning'] for w in group['items'] if w['word'] == word['word']))
                    lines += [f'Speaker 1: {quoted}', 'Speaker 2: ' + '；'.join(meanings) + '。']
                    for i, scene in enumerate(scenes[word['word']]):
                        lines += [f"Speaker 2: 场景{i+1}：{labels[i]}，{scene['zh']}", f"Speaker 1: {scene['en']}",
                                  f"Speaker 2: {scene['zh']}", f"Speaker 1: {scene['en']}"]
            path.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    authored = json.loads((ROOT / 'data-source/learning-stories.json').read_text(encoding='utf-8'))
    extension = json.loads((ROOT / 'data-source/group19-stories.json').read_text(encoding='utf-8'))
    # Keep the existing art-center story before the new health-weekend chapters.
    authored['list08']['scenarios'] = authored['list08']['scenarios'][:7] + extension['list08Extension']
    for lid in ('list09', 'list10'):
        authored[lid] = extension[lid]
    write_json(ROOT / 'data-source/learning-stories.json', authored)
    print(f'Built memory content for {sum(FIRST <= int(w["id"][1:]) <= LAST for g in groups for w in g["items"])} new records.')


if __name__ == '__main__':
    build()
