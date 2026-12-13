"""Check the complete published dialogue set and important editorial regressions."""
import unittest
from generate_dialogue_lessons import ROOT, FIELDS, SPEAKERS, load_lessons
from generate_learning import pattern


class DialogueLessonsTests(unittest.TestCase):
    def test_every_sense_has_aligned_nonrepeating_dialogue(self):
        lessons, vocab = load_lessons()
        pairs = set()
        for group in vocab:
            published = (ROOT / 'public/data/memory' / group['id'] / 'dialogue.txt').read_text(encoding='utf-8').splitlines()
            self.assertEqual(len(published), len(group['items']) * 8)
            for index, word in enumerate(group['items']):
                row = lessons[word['id']]
                expected = [f'Speaker {speaker}: {row[field]}' for speaker, field in zip(SPEAKERS, FIELDS)]
                self.assertEqual(published[index * 8:index * 8 + 8], expected)
                self.assertRegex(row['answerEn'], pattern(word['word']))
                self.assertNotRegex(row['meaning'], r'^(?:n|v|adj|adv|vt|vi)\.')
                self.assertIn(' / ', row['contextZh'])
                for key, delimiter in [('collocationEn', ';'), ('collocationZh', '；')]:
                    parts = [s.strip().lower() for s in row[key].split(delimiter)]
                    self.assertTrue(2 <= len(parts) <= 4)
                    self.assertEqual(len(parts), len(set(parts)))
                pair = (row['questionEn'], row['answerEn'])
                self.assertNotIn(pair, pairs)
                pairs.add(pair)

    def test_meaning_and_context_corrections_remain(self):
        rows, _ = load_lessons()
        self.assertIn('shoes', rows['v000314']['questionEn'])
        self.assertIn('feet were bare', rows['v000314']['answerEn'])
        self.assertIn('boundary', rows['v000374']['answerEn'])
        self.assertIn('界限', rows['v000374']['contextZh'])
        self.assertIn('纸质拉炮', rows['v000308']['meaning'])
        self.assertIn("Aesop's fables", rows['v000130']['answerEn'])


if __name__ == '__main__':
    unittest.main()
