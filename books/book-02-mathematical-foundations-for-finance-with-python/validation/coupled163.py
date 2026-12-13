"""Compare a nearly rank-one symmetric spectrum to 100-digit quadratic roots."""
from decimal import Decimal as D, localcontext
from math import inf, nextafter
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "chapter-16/code"))
from section_16_03 import classify_hessian_2x2 as classify

with localcontext() as ctx:
    ctx.prec = 100
    b = 2.0**-30
    for c in (nextafter(b*b, inf), b*b, nextafter(b*b, 0.0)):
        for sign in (1, -1):
            for a, z in ((sign, sign*c), (sign*c, sign)):
                x, y, w = map(D, (a, b, z))
                gap = ((x-w)**2 + 4*y*y).sqrt()
                roots = tuple(float((x+w+t*gap)/2) for t in (1,-1))
                expected = ("positive definite" if roots[1]>0 else "negative definite"
                            if roots[0]<0 else "indefinite" if roots[0]*roots[1]<0
                            else ("positive" if sign>0 else "negative")+" semidefinite or numerically inconclusive")
                result = classify(a,b,z)
                assert result["eigenvalues"] == roots, (roots,result)
                assert result["category"] == expected
                assert result["determinant"] == float(x*w-y*y)
print("12 near-rank-one spectra, determinants and classifications passed")
