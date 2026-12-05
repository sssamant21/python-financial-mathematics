"""Exact source FV vs a supplemental once-per-month cent ledger."""
from pathlib import Path
from fractions import Fraction
import math,runpy
fv=runpy.run_path(str(Path(__file__).with_name("review.py")))["env"]["fv"]
for payments in [[(0,100)],[(0,40),(0,60)],[(0,60),(0,40)],[(0,40),(1,60)]]:
    due=450
    flows=[(0,450)]+[(t,-p) for t,p in payments]
    corrections=[]
    for t in range(2):
        base=due-sum(p for date,p in payments if date==t)
        exact=Fraction(base,100)
        posted=round(exact)
        corrections.append((t+1,float(posted-exact)))
        due=base+posted
    delayed=any(t==1 for t,p in payments)
    # Same-date: 350 -> 354 -> 358; delayed: 410 -> 414, then 354 -> 358.
    assert due==358
    raw=fv(flows+[(2,-due)],.01,2)
    # Even with identical posted closes, moving 60 cents costs 60*.01*1.01.
    assert math.isclose(raw,-.359 if delayed else -.965,abs_tol=1e-12)
    assert abs(fv(flows+[(2,-due)]+corrections,.01,2))<1e-12
    print(payments,"closing cents",due,"raw residual cents",round(raw,3))
