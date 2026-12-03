from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_07 import scenario_report
from section_21_09 import build_report,validate_component_semantics
# With |r|=2^-1074 and T=1/2 the exact integral of e^(rs)
# differs from T by less than |r|; the endpoint rounds to exactly 1100.
for rate in (math.ulp(0.),-math.ulp(0.)):
    r=build_report(); account=r["account"]=scenario_report(1000,rate,200,.5)
    assert account["ending_balance"]==1100
    assert validate_component_semantics(r)
    account["ending_balance"]=1000
    try: validate_component_semantics(r)
    except ValueError: pass
    else: raise AssertionError("accepted missing flow contribution")
print("signed subnormal rates: both 1100 endpoints accepted, both missing-flow balances rejected")
