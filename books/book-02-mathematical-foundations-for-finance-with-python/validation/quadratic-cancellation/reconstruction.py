"""Check the Frobenius norm of the returned reconstruction, entry by entry."""
from decimal import Decimal,localcontext
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import decompose
with localcontext() as ctx:
    ctx.prec=120
    caught = False
    for a in (((1,2),(2,5)),((7,3),(3,2)),((1,1),(1,5))):
        report=decompose(a)
        rec=report["reconstructed_matrix"]
        d=[Decimal(a[i][j])-Decimal.from_float(rec[i][j]) for i in range(2) for j in range(2)]
        want=float(sum(x*x for x in d).sqrt())
        assert math.isclose(report["reconstruction_error_frobenius"],want,rel_tol=3e-15,abs_tol=0)
        # A symmetric-triangle shortcut would replace one actual error with its transpose.
        shortcut=float((d[0]**2+2*d[2]**2+d[3]**2).sqrt())
        caught |= not math.isclose(shortcut,want,rel_tol=3e-15,abs_tol=0)
        print("matrix",a,"reported norm",want,"lower-triangle shortcut",shortcut)

    assert caught, "fixtures no longer distinguish triangle shortcut"
