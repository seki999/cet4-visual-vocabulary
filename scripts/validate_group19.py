"""Reconcile workbook 19, preserved earlier records, and honest image availability."""
import hashlib
import json
import argparse
from pathlib import Path
import openpyxl
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]


def digest(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def validate(check_preserved=False):
    baseline = json.loads((ROOT / 'data-source/group19-baseline.json').read_text(encoding='utf-8'))
    groups = [json.loads(p.read_text(encoding='utf-8')) for p in sorted((ROOT / 'public/data').glob('list*.json'))]
    all_words = {w['id']: w for g in groups for w in g['items']}
    if check_preserved:
        for word_id, expected in baseline['words'].items():
            assert digest(all_words[word_id]) == expected, f'Existing vocabulary changed: {word_id}'
        for location, expected in baseline['memory'].items():
            path = ROOT / 'public/data/memory' / (location + '.txt')
            prefix = '\n'.join(path.read_text(encoding='utf-8').splitlines()[:expected['lines']]) + '\n'
            assert hashlib.sha256(prefix.encode()).hexdigest() == expected['sha256'], f'Existing memory changed: {location}'
    source = next((ROOT / 'data-source').glob('*第十九组.xlsx'))
    workbook = openpyxl.load_workbook(source, read_only=True, data_only=True)
    original = [list(row) for row in list(workbook['Vocabulary'].values)[1:] if row[0]]
    workbook.close()
    words = [w for g in groups for w in g['items'] if 388 <= int(w['id'][1:]) <= 463]
    assert len(words) == len(original) == 76
    audit = {j['id']: j for j in json.loads((ROOT / 'docs/vocabulary-images-group19.json').read_text(encoding='utf-8'))['jobs']}
    review = {j['wordId']: j for j in json.loads((ROOT / 'docs/group19-image-review.json').read_text(encoding='utf-8'))['items']}
    hashes, pending = set(), []
    for word, row in zip(words, original):
        values = [word['word'],word['partOfSpeech'],word['ipa']['uk'],word['ipa']['us'],word['meaning'],
                  word['collocation']['en'],word['collocation']['zh'],word['example']['zh'],word['example']['en']]
        assert values == [str(v).strip() for v in row], word['id']
        job = audit[word['id']]
        assert job['example'] == word['example']['en'] and job['prompt']
        if job['status'] == 'pending':
            assert not word['images'] and job['blockedReason'] == 'image_generation_usage_limit_reached'
            assert review[word['id']]['status'] == 'pending'
            pending.append(word['id'])
            continue
        assert len(word['images']) == 1 and review[word['id']]['status'] == 'reviewed'
        path = ROOT / 'public' / word['images'][0]['src']
        with Image.open(path) as image:
            assert image.size == (2100,900) and image.format == 'WEBP', word['id']
            image.load()
        sha = hashlib.sha256(path.read_bytes()).hexdigest()
        assert sha == job['sha256'] == review[word['id']]['sha256'] and sha not in hashes
        assert path.relative_to(ROOT).as_posix() == job['output']
        hashes.add(sha)
    assert not pending, f'Group 19 requires all 76 reviewed images; still pending: {pending}'
    rereview_path = ROOT / 'docs/group19-image-rereview.json'
    if rereview_path.exists():
        rereview = json.loads(rereview_path.read_text(encoding='utf-8'))
        assert {r['wordId'] for r in rereview['items']} == {w['id'] for w in words}
        for row in rereview['items']:
            assert row['status'] in ('reviewed', 'regenerated_reviewed'), row['wordId']
            current = audit[row['wordId']]
            assert row['finalSha256'] == current['sha256'] and row['finalOutput'] == current['output'], row['wordId']
            original = (ROOT / row['originalOutput']).resolve()
            assert original.is_relative_to((ROOT / 'public/images').resolve())
            assert hashlib.sha256(original.read_bytes()).hexdigest() == row['originalSha256'], row['wordId']
            assert (row['originalSha256'] == row['finalSha256']) == (row['action'] == 'retain'), row['wordId']
    report = dict(records=76, preservationChecked=check_preserved, preservedRecords=len(baseline['words']) if check_preserved else None,
                  imagesCompleted=len(hashes), imagesPending=len(pending), pendingWordIds=pending)
    (ROOT / 'docs/group19-coverage.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Group 19: 76/76 Excel rows; {len(hashes)}/76 images; {len(pending)} explicitly pending.' +
          (' 387 earlier records preserved.' if check_preserved else ''))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check-preserved', action='store_true', help='Compare the import snapshot; use only when verifying this import, not to freeze future editorial changes.')
    validate(parser.parse_args().check_preserved)
