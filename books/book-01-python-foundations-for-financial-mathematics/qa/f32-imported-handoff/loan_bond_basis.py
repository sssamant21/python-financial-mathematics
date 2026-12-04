"""One USD maturity amount across annual account, monthly loan and zero-coupon bond."""
import contextlib, io, math, runpy
from pathlib import Path
qa=Path(__file__).resolve().parents[1]
with contextlib.redirect_stdout(io.StringIO()):
    account=runpy.run_path(str(qa/"f32-imported-handoff/review.py"))
    models=runpy.run_path(str(qa/"f32-loan-bond-integration-2026-12-01/review.py"))
# 100 USD at a 12.5% annual effective rate grows to 112.5 USD after one year.
terminal=account["env"]["fv"]([(0,100)],.125,1)
assert terminal==112.5
r=models["loan"].monthly_rate_from_annual_effective(.125)
nominal=12*r
assert math.isclose((1+r)**12,1.125,abs_tol=2e-15,rel_tol=0)
pv=models["bond"].price(terminal,0,12,nominal,12)
assert math.isclose(pv,100,abs_tol=1e-12,rel_tol=0)
# Wrong convention: nominal APR 12.5% implies a different annual growth factor.
wrong=models["bond"].price(terminal,0,12,.125,12)
assert math.isclose(wrong,112.5/(1+.125/12)**12,abs_tol=1e-12,rel_tol=0) and wrong<100
print("USD 112.5 at month 12: converted nominal yield gives PV 100; unconverted yield gives",wrong)
