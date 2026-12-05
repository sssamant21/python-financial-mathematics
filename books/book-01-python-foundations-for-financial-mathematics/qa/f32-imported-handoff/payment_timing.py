"""Compare equal nominal outlays at distinct dates on a common month-12 basis."""
from fractions import Fraction as F
from pathlib import Path
import math,runpy

ctx=runpy.run_path(str(Path(__file__).with_name("loan_bond_basis.py")))
fv=ctx["account"]["env"]["fv"]
loan=ctx["models"]["loan"]
schedule=ctx["models"]["schedule"]
for r in (F(0),F(1,100)):
    g=1+r
    # Select principal so each of 12 end-of-month installments is exactly $100.
    principal=sum(F(100)/g**k for k in range(1,13))
    rows=schedule.amortization(float(principal),float(r),12)
    assert [row["period"] for row in rows]==list(range(1,13))
    assert all(math.isclose(row["payment"],100,rel_tol=0,abs_tol=1e-10) for row in rows)
    flows=[(row["period"],row["payment"]) for row in rows]
    monthly=fv(flows,float(r),12)
    annual=fv([(1,1200)],float(g**12-1),1)
    want=sum(100*g**k for k in range(12))
    assert math.isclose(monthly,float(want),rel_tol=0,abs_tol=1e-9)
    assert annual==1200 and (monthly>annual if r else monthly==annual)
    assert math.isclose(rows[-1]["balance"],0,abs_tol=1e-10)
    print(f"monthly rate {float(r):.2%}: month-12 value {monthly:.6f}; annual deposit {annual:.2f}")
