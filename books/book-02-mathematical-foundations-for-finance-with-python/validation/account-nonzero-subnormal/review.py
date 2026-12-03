import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_07 import scenario_report
from section_21_09 import build_report, validate_component_semantics
unit=math.ulp(0.)
for sign in (-1,1):
    # At zero rate, B(1/2) = initial + flow/2 = ±(2+1)*2^-1074.
    r=build_report()
    account=r["account"]=scenario_report(sign*2*unit,0.,sign*2*unit,.5)
    expected=sign*3*unit
    assert account["ending_balance"]==expected and validate_component_semantics(r)
    for bad in (0.,-0.,-expected,sign*2*unit,sign*4*unit):
        account["ending_balance"]=bad
        try: validate_component_semantics(r)
        except ValueError: pass
        else: raise AssertionError(("accepted altered endpoint",expected.hex(),bad.hex()))
print("both nonzero subnormal endpoints accepted; ten substitutions rejected")
