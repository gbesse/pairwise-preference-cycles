import unittest
from pairwise_preference_cycles import run

class DecemberRegression(unittest.TestCase):
    def test_observed_ties_do_not_become_missing_edges(self):
        report=run({"candidates":["a","b","c"],"comparisons":[
            {"winner":"a","loser":"b","count":4},{"winner":"b","loser":"a","count":4},
            {"winner":"a","loser":"c","count":0}]})
        self.assertEqual(report["observed_ties"],[{"pair":["a","b"],"votes_per_candidate":4}])
        self.assertEqual(report["missing_pairs"],[["a","c"],["b","c"]])
