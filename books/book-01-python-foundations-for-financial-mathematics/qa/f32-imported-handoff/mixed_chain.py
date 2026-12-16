"""Identical represented factors, different intermediate range."""
from fractions import Fraction
from pathlib import Path
import math, runpy
h=runpy.run_path(str(Path(__file__).with_name("interval_link.py")))
answers=[]
for exponents in ((0,512,1024,1004),(0,512,492,1004)):
    rows=[dict(h['first'][0],close=str(2**e),observation_date=f'2026-01-0{d}',
               available_at=f'2026-01-0{d}T22:00:00Z') for d,e in enumerate(exponents,5)]
    pairs=list(zip(rows,rows[1:]))
    rates=[h['link']([p]) for p in pairs]
    assert rates==[float(Fraction(2)**(j-i)-1) for i,j in zip(exponents,exponents[1:])]
    factors=[1+Fraction(r) for r in rates]
    assert (math.isinf(float(factors[0])*float(factors[1])))==(exponents[2]==1024)
    result=h['link'](pairs)
    assert result==float(math.prod(factors)-1)
    answers.append(result)
assert answers==[float(2**1004)]*2
print("Both orders returned 2^1004; only gains-first overflowed a naive binary64 prefix.")
