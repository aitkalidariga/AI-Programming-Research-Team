import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class SampleDataTests(unittest.TestCase):

    def test_sample_data(self):
        path = ROOT / "data/sample/frequency_speed_sample.csv"

        with path.open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))

        self.assertTrue(5 <= len(rows) <= 10)

        for row in rows:
            self.assertTrue(2 <= int(row["frequency"]) <= 5)
            self.assertTrue(1 <= int(row["speed"]) <= 5)
            self.assertGreater(int(row["count"]), 0)

if __name__ == "__main__":
    unittest.main()
