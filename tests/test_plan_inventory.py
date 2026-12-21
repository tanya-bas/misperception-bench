import unittest
from collections import Counter

from scripts.plan_inventory import plan


class InventoryPlan(unittest.TestCase):
    def test_correctness_items_only_predict_public_shares(self):
        counts = Counter()
        restricted = set()
        for row, condition in plan():
            metric = row['human_statistic']
            counts[condition] += 1
            if metric in ('Share correct', 'Correct first choice'):
                restricted.add(row['question_id'])
                self.assertIn(condition, ('memory_check', 'people'))
                self.assertTrue(row['fieldwork_answer'])
                self.assertTrue(0 <= float(row['human_response_pct']) <= 100)
        self.assertEqual(len(restricted), 82)
        self.assertEqual(counts, dict(plain=2121, official=2121, memory_check=3086, people=3086))
