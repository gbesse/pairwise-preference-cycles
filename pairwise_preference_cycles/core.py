import itertools
from .common import identifier,integer

def run(data):
 ids=data['candidates'];comparisons=data['comparisons']
 if not isinstance(ids,list)or not 2<=len(ids)<=8 or len(ids)!=len(set(ids))or len(comparisons)>1000:raise ValueError('bounds')
 for name in ids:identifier(name)
 votes={}
 for c in comparisons:
  a=c['winner'];b=c['loser'];n=integer(c.get('count',1),0,1000000)
  if a not in ids or b not in ids or a==b:raise ValueError('comparison')
  votes[a,b]=votes.get((a,b),0)+n
 ordered=sorted(ids);cycles=[];missing=[];ties=[]
 for a,b in itertools.combinations(ordered,2):
  forward, reverse = votes.get((a,b),0), votes.get((b,a),0)
  if forward + reverse == 0:
   missing.append([a,b])
  elif forward == reverse:
   ties.append({'pair':[a,b],'votes_per_candidate':forward})
 def beats(a,b):return votes.get((a,b),0)>votes.get((b,a),0)
 for a,b,c in itertools.combinations(ordered,3):
  for cycle in ((a,b,c),(a,c,b)):
   if all(beats(x,y)for x,y in zip(cycle,cycle[1:]+cycle[:1])):cycles.append(list(cycle))
 best=None;solutions=[];count=0
 for perm in itertools.permutations(ordered):
  loss=sum(votes.get((perm[j],perm[i]),0)for i in range(len(perm))for j in range(i+1,len(perm)))
  if best is None or loss<best:best=loss;solutions=[list(perm)];count=1
  elif loss==best:
   count+=1
   if len(solutions)<50:solutions.append(list(perm))
 return {'majority_three_cycles':cycles,'missing_pairs':missing,'observed_ties':ties,'minimum_disagreement_votes':best,'optimal_rankings':solutions,'optimal_ranking_count':count,'rankings_truncated':count>50,'model':'bounded_exact_kemeny_vote_disagreement_no_universal_model_quality_order'}
