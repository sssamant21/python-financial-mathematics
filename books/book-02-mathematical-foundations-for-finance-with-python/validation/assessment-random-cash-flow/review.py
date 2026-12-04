"""Supplemental exact enumeration for conceptual Q54/Q58; no market calibration."""
from fractions import Fraction as F
from random import Random

def payoff(pair):
    return max(sum(pair)-1,0)

# Same two equiprobable marginal Bernoulli cash flows, different joint laws.
together = [(0,0),(1,1)]
opposite = [(0,1),(1,0)]
for states in (together, opposite):
    assert [sum(s[i] for s in states) for i in (0,1)] == [1,1]
assert [sum(F(payoff(s),2) for s in states) for states in (together,opposite)] == [F(1,2),0]
# Replaying draws cannot identify which dependence model is appropriate.
def sample(states):
    rng = Random(412)
    return [payoff(states[rng.randrange(2)]) for _ in range(64)]
assert sample(together) == sample(together) != sample(opposite)
# Even for a single payoff (0,1), normalized weights change the expectation.
assert [sum(w*x for w,x in zip((1-p,p),(0,1))) for p in (F(1,2),F(1,4))] == [F(1,2),F(1,4)]
print("Same marginals, exact expected payoffs 1/2 versus 0; replay supplies no pricing measure")
