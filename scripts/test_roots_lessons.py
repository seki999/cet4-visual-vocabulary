"""Regression checks for reviewed explanations and sense-preserving deduplication."""
import json
import unittest
from generate_roots_lessons import ROOT, load_lessons


class RootsLessonsTests(unittest.TestCase):
    def test_every_sense_has_its_own_matching_lesson(self):
        lessons, vocab = load_lessons()
        for group in vocab:
            lines = (ROOT / 'public/data/memory' / group['id'] / 'roots.txt').read_text(encoding='utf-8').splitlines()
            structured = json.loads((ROOT / 'public/data/learning' / (group['id'] + '.json')).read_text(encoding='utf-8'))
            notes = {row['wordId']: row['mnemonic'] for row in structured['roots']}
            for index, word in enumerate(group['items']):
                row = lessons[word['id']]
                self.assertEqual(lines[index * 3 + 2], 'Speaker 2: ' + row['text'])
                self.assertEqual(notes[word['id']], row['text'])
                if row['sharedWith']:
                    self.assertIn(word['collocation']['en'], row['text'])
                    self.assertNotEqual(row['text'], lessons[row['sharedWith']]['text'])
                    self.assertLessEqual(len(row['text']), len(word['meaning']) + len(word['collocation']['en']) + len(word['collocation']['zh']) + 40)

    def test_corrected_facts_are_retained(self):
        lessons, _ = load_lessons()
        first = {row['word']: row['text'] for row in reversed(list(lessons.values())) if row['firstOccurrence']}
        self.assertIn('bore + -dom', first['boredom'])
        self.assertNotIn('旧用法', first['bachelor'])
        self.assertIn('公开朗读', first['recite'])
        self.assertIn('坐得笔直', first['bolt'])
        self.assertNotIn('首字母', first['radar'])
        self.assertIn('一人演唱', first['chorus'])


if __name__ == '__main__':
    unittest.main()
