import csv
import tempfile
import unittest
from pathlib import Path

from audit import Counts, DATA, pool, ratio, read_counts, report


class AuditTest(unittest.TestCase):
    def setUp(self):
        self.data = read_counts()

    def test_both_arms_match_the_paper(self):
        text, checked = (pool(list(group)) for group in zip(*self.data.values()))
        self.assertEqual(text, Counts(200, 60, 18, 8))
        self.assertEqual(checked, Counts(200, 60, 0, 8))
        self.assertEqual((text.matches, checked.matches), (174, 192))

    def test_gate_denominator(self):
        s = report(self.data, 'gate')
        self.assertIn('34/40 (85.0%)', s)
        self.assertIn('6/12 (50.0%)', s)
        self.assertIn('0/28 (0.0%)', s)

    def test_each_task_reconciles(self):
        self.assertEqual({name: (a.matches, b.matches) for name, (a, b) in self.data.items()},
                         {'seat': (28, 40), 'gate': (34, 34), 'shuttle': (40, 40),
                          'departure': (32, 38), 'stop': (40, 40)})
        self.assertIn('8/60 (13.3%)', report(self.data))

    def test_undefined_rate(self):
        self.assertEqual(ratio(0, 0), 'n/a')

    def test_bad_counts(self):
        for counts in [(40, 41, 0, 0), (40, 12, 29, 0), (40, 12, 0, 13), (40, 12, -1, 0)]:
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                Counts(*counts)

    def test_duplicate_missing_and_extra_fields(self):
        with DATA.open(newline='', encoding='utf-8') as src:
            rows = list(csv.reader(src))
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'bad.csv'
            for bad in (rows + [rows[1]], rows[:-1], rows[:-1] + [rows[-1] + ['x']]):
                with path.open('w', newline='', encoding='utf-8') as out:
                    csv.writer(out).writerows(bad)
                with self.assertRaises(ValueError):
                    read_counts(path)


if __name__ == '__main__':
    unittest.main()
