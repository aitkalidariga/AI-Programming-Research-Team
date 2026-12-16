import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from benchmark import holm, expand, validate
from prepare_data import encode

class AnalysisTests(unittest.TestCase):
    def test_holm(self):
        self.assertEqual(holm([0.01,0.04,0.02,0.8]),[0.04,0.08,0.06,0.8])
    def test_expansion(self):
        self.assertEqual(expand([[2,3,2],[4,5,1]]),([2,2,4],[3,3,5]))
    def test_language(self):
        self.assertEqual(encode('frequency','Жиі'),encode('frequency','Часто'))
        self.assertIsNone(encode('speed','Не использую ИИ'))
    def test_real_input(self):
        d=json.loads((ROOT/'data/survey_aggregates.json').read_text(encoding='utf-8'))
        validate(d)
        self.assertEqual(d['consenting'],67)
        self.assertEqual(d['ai_users'],62)
