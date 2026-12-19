"""Prepare and register independently generated photographs for workbook 19."""
import argparse
import hashlib
import json
from pathlib import Path
from save_vocabulary_image import save

ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / 'docs/vocabulary-images-group19.json'


def prepare():
    scenes = json.loads((ROOT / 'data-source/group19-image-scenes.json').read_text(encoding='utf-8'))
    jobs = []
    for p in sorted((ROOT / 'public/data').glob('list*.json')):
        for word in json.loads(p.read_text(encoding='utf-8'))['items']:
            if not 388 <= int(word['id'][1:]) <= 463:
                continue
            prompt = (f'One new independent photorealistic vocabulary learning photograph illustrating exactly: "{word["example"]["en"]}" '
                      f'Target sense: {word["word"]}, {word["meaning"]}. {scenes[str(int(word["id"][1:]))]} '
                      'Ultra-wide landscape 21:9, all essential subjects in the central 80% for a 2100x900 crop. '
                      'Natural editorial camera photography, believable anatomy and physical objects. '
                      'No captions, labels, overlaid text, watermarks, borders, collage or continuation from earlier images.')
            jobs.append(dict(id=word['id'], listId=p.stem, word=word['word'], meaning=word['meaning'],
                             example=word['example']['en'], prompt=prompt,
                             output=f'public/images/{p.stem}/{word["id"]}.webp', status='pending'))
    if not AUDIT.exists():
        AUDIT.write_text(json.dumps(dict(generator='built-in image_gen', format='2100x900 WebP quality85', jobs=jobs), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return jobs


def register(word_id, source):
    audit = json.loads(AUDIT.read_text(encoding='utf-8'))
    job = next(row for row in audit['jobs'] if row['id'] == word_id)
    save(source, job['output'])
    target = ROOT / job['output']
    job.update(status='completed', sourceImage=str(source), actualSize=[2100, 900], bytes=target.stat().st_size,
               sha256=hashlib.sha256(target.read_bytes()).hexdigest())
    job.pop('blockedReason', None)
    audit_temp = AUDIT.with_suffix('.tmp')
    audit_temp.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    audit_temp.replace(AUDIT)
    path = ROOT / 'public/data' / (job['listId'] + '.json')
    vocab = json.loads(path.read_text(encoding='utf-8'))
    word = next(w for w in vocab['items'] if w['id'] == word_id)
    word['images'] = [dict(id='generated-' + word_id, src=job['output'].removeprefix('public/'),
                           alt=word['example']['en'], widthPercent=100, height=330, heightMode='auto',
                           aspectRatio='original', objectFit='cover', objectPosition='center', rotation=0, zoom=1)]
    target_temp = path.with_suffix('.tmp')
    target_temp.write_text(json.dumps(vocab, ensure_ascii=False, indent=2), encoding='utf-8')
    target_temp.replace(path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('word_id', nargs='?')
    parser.add_argument('source', nargs='?', type=Path)
    args = parser.parse_args()
    if args.word_id:
        register(args.word_id, args.source)
    else:
        prepare()
