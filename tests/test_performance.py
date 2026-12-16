import json
import unittest
from pathlib import Path

import numpy as np

from src.performance_benchmark import baseline, proposed
from src.uncertainty import spearman_ci, rank_biserial_ci

ROOT = Path(__file__).resolve().parents[1]


class PerformanceTests(unittest.TestCase):

    def test_method_equivalence(self):
        data = json.loads(
            (ROOT / "data/survey_aggregates.json")
            .read_text(encoding="utf-8")
        )
        rows = data["pairs"]["speed"]
        self.assertEqual(baseline(rows), proposed(rows))

    def test_spearman_ci(self):
        x = [1, 2, 3, 4, 5]
        ci, valid = spearman_ci(
            x, x, np.random.default_rng(42)
        )
        np.testing.assert_allclose(ci, [1, 1])
        self.assertGreater(valid, 0)

    def test_rank_biserial_ci(self):
        ci, valid = rank_biserial_ci(
            [4, 5], [1, 2], np.random.default_rng(42)
        )
        np.testing.assert_allclose(ci, [1, 1])
        self.assertEqual(valid, 5000)


if __name__ == "__main__":
    unittest.main()
