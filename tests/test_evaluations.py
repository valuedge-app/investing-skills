import unittest,csv
from pathlib import Path
from collections import Counter

class EvaluationData(unittest.TestCase):
    def test_routes(self):
        with open('evaluations/prompts.csv') as f: data=list(csv.DictReader(f))
        self.assertEqual(len(set(r['prompt'].casefold() for r in data)),170)
        self.assertEqual(Counter(r['primary_route'] for r in data),{k:10 for k in ['none']+[p.parent.name for p in Path('skills').glob('*/SKILL.md')]})
        self.assertTrue(all(r['review_focus'] and r['product_rule'] for r in data))
