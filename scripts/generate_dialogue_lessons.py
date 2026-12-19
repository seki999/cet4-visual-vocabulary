"""Build the eight-line dialogue lessons from the shared authoring source."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('ipa', 'wordLine', 'meaning', 'collocationZh', 'collocationEn', 'contextZh', 'questionEn', 'answerEn')
SPEAKERS = '11221211'


def load_lessons():
    rows = json.loads((ROOT / 'data-source/dialogue-lessons.json').read_text(encoding='utf-8'))['lessons']
    lessons = {row['wordId']: row for row in rows}
    vocab = [json.loads(p.read_text(encoding='utf-8')) for p in sorted((ROOT / 'public/data').glob('list*.json'))]
    assert len(lessons) == len(rows) == sum(len(v['items']) for v in vocab)
    for group in vocab:
        for word in group['items']:
            row = lessons[word['id']]
            assert (row['word'], row['listId']) == (word['word'], group['id'])
            assert all(row[key].strip() and '\n' not in row[key] for key in FIELDS)
            assert row['wordLine'] == json.dumps(word['word'], ensure_ascii=False)
            assert len(re.findall(r"[\w]+(?:['’\-][\w]+)*", row['answerEn'])) <= 7
            assert len(row['collocationEn'].split(';')) == len(re.split('[；;]', row['collocationZh']))
    return lessons, vocab


def build():
    lessons, vocab = load_lessons()
    for group in vocab:
        lines = [f'Speaker {speaker}: {lessons[word["id"]][field]}'
                 for word in group['items'] for speaker, field in zip(SPEAKERS, FIELDS)]
        folder = ROOT / 'public/data/memory' / group['id']
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'dialogue.txt').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(f'Built {len(lessons)} dialogue lessons; all sense records preserved.')


if __name__ == '__main__':
    build()
