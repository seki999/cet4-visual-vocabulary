"""Build sense-specific roots lessons from the shared, editable authoring source."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_lessons():
    rows = json.loads((ROOT / 'data-source/roots-lessons.json').read_text(encoding='utf-8'))['lessons']
    lessons = {row['wordId']: row for row in rows}
    vocab = [json.loads(p.read_text(encoding='utf-8')) for p in sorted((ROOT / 'public/data').glob('list*.json'))]
    assert len(lessons) == len(rows) == sum(len(v['items']) for v in vocab)
    for group in vocab:
        seen = {}
        for word in group['items']:
            row = lessons[word['id']]
            assert (row['word'], row['listId']) == (word['word'], group['id'])
            assert row['text'].strip() and '\n' not in row['text']
            assert row['sharedWith'] == seen.get(word['word'].lower())
            seen.setdefault(word['word'].lower(), word['id'])
    return lessons, vocab


def build():
    lessons, vocab = load_lessons()
    for group in vocab:
        lines = []
        for word in group['items']:
            lines += [f"Speaker 1: {word['ipa']['us']}",
                      'Speaker 1: ' + json.dumps(word['word'], ensure_ascii=False),
                      'Speaker 2: ' + lessons[word['id']]['text']]
        folder = ROOT / 'public/data/memory' / group['id']
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'roots.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'Built {len(lessons)} roots lessons; all sense records preserved.')


if __name__ == '__main__':
    build()
