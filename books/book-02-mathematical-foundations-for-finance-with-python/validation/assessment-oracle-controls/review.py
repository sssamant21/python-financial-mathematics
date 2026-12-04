"""Q48–51: independent benchmarks, same-date split, and deliberate negative controls."""
from pathlib import Path
import sys,math
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_03 import present_value
from section_21_07 import transition
def close(x,y): return math.isclose(x,y,abs_tol=1e-9,rel_tol=1e-12)
def pv(flows): return present_value(flows,math.log(2),"continuous")
for label,fn,expected in [
    ("chapter",pv,(True,True)),
    ("always zero",lambda f:0.,(True,False)),
    ("ignores dates",lambda f:sum(x for x,_ in f),(True,False)),
    ("per-row fee",lambda f:pv(f)-len(f),(False,False))]:
    whole=fn([(100,1)]); split=fn([(125,1),(-25,1)])
    checks=(close(whole,split),close(whole,50))
    assert checks==expected,(label,checks)
    print(label,"split/known value",checks)
assert transition(1000,0,200,3)==1000+3*200
# math.isclose uses the larger tolerance. Relative tolerance is dimensionless;
# the absolute floor is denominated in the same currency units as the PV.
assert close(5e-10,0) and not close(2e-9,0)
assert close(1e9+.0005,1e9) and not close(1e9+.002,1e9)
print("independent account benchmark and near-zero/large-scale tolerance controls pass")
