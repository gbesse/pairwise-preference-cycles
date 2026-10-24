import unittest
from pairwise_preference_cycles import run
class Tests(unittest.TestCase):
 def test_condorcet_cycle_has_multiple_optimal_orders(self):
  r=run({'candidates':['a','b','c'],'comparisons':[{'winner':a,'loser':b,'count':4}for a,b in [('a','b'),('b','c'),('c','a')]]});self.assertEqual(r['majority_three_cycles'],[['a','b','c']]);self.assertEqual(r['minimum_disagreement_votes'],4);self.assertEqual(r['optimal_ranking_count'],3)
 def test_transitive_votes_have_unique_zero_loss_order(self):
  r=run({'candidates':['a','b','c'],'comparisons':[{'winner':a,'loser':b}for a,b in [('a','b'),('b','c'),('a','c')]]});self.assertEqual(r['optimal_rankings'],[['a','b','c']]);self.assertEqual(r['minimum_disagreement_votes'],0)
 def test_no_comparisons_means_unknown_not_tie_evidence(self):
  r=run({'candidates':['a','b','c'],'comparisons':[]});self.assertEqual(len(r['missing_pairs']),3);self.assertEqual(r['optimal_ranking_count'],6)
 def test_all_reverse_votes_count_in_disagreement(self):
  r=run({'candidates':['a','b'],'comparisons':[{'winner':'a','loser':'b','count':5},{'winner':'b','loser':'a','count':3}]});self.assertEqual(r['minimum_disagreement_votes'],3);self.assertEqual(r['optimal_rankings'],[['a','b']])
