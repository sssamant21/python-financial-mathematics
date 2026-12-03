import math,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_07 import scenario_report
from section_21_09 import build_report,validate_component_semantics
# Zero flow gives B(t)=B(0)*exp(-t). At 800 years its magnitude is below
# half the smallest binary64 subnormal, but its sign is unchanged.
for initial in (-1.,1.):
    report=build_report()
    account=report["account"]=scenario_report(initial,-1.,0.,800.)
    expected=math.copysign(0.,initial)
    assert account["ending_balance"].hex()==expected.hex()
    assert validate_component_semantics(report)
    for bad in (-expected,math.copysign(math.ulp(0.),initial)):
        account["ending_balance"]=bad
        try: validate_component_semantics(report)
        except ValueError: pass
        else: raise AssertionError(("accepted incorrect rounded endpoint",bad.hex()))
print("two signed zero endpoints accepted; opposite signs and adjacent nonzero values rejected")
