"""Independent hand values, invariants, failure cases, and exercise answers."""
from fractions import Fraction
from math import e, isclose
from pathlib import Path
import subprocess
import sys
from typing import Any
from section_1_01 import compound_value

if not __debug__:
    raise RuntimeError("run without -O: assertions are required")

def close(actual: float, expected: float) -> None:
    assert isclose(actual,expected,rel_tol=1e-12,abs_tol=1e-10),(actual,expected)

cases: list[tuple[float, float, int, float]] = [(1000,.05,1,1050),(1000,.05,2,1102.5),
       (1000,0,10,1000),(1000,.05,0,1000),(1000,-.02,1,980),
       (2000,.03,2,2121.8),(1000,5,1,6000)]
for principal,rate,periods,expected in cases:
    close(compound_value(principal,rate,periods),expected)
close(compound_value(500,.04,1)-5,515)
close(compound_value(495,.04,1),514.8)
close((compound_value(500,.04,1)-5)-compound_value(495,.04,1),.2)
close(121/1.1**2,100)
close(121*1.1**2,146.41)
close(100*1.1*.9,99)
# Recover principal and independently compare with an iterative recurrence.
scenarios=0
for principal in [0.,1.,1000.]:
    for rate in [-.02,0.,.05]:
        for periods in [0,1,2,5]:
            result=compound_value(principal,rate,periods)
            close(result/(1+rate)**periods,principal)
            iterative=principal
            for _ in range(periods):
                iterative*=1+rate
            close(result,iterative)
            scenarios+=1
class Amount(float):
    pass


invalid: list[tuple[tuple[Any, Any, Any], type[Exception]]] = [
         ((Amount(10),0,1),TypeError),((10,Amount(.1),1),TypeError),
         ((1,1,2000),ArithmeticError),((-1,.05,1),ValueError),((100,-1,1),ValueError),
         ((100,.05,-1),ValueError),((100,.05,1.5),TypeError),
         ((True,.05,1),TypeError),((100,True,1),TypeError),
         ((100,.05,True),TypeError),((100,'0.05',1),TypeError),
         ((100,float('nan'),1),ValueError),((float('inf'),.05,1),ValueError),
         ((10**1000,.05,1),ValueError),((1,1.,2000),ArithmeticError),
         ((1,-.5,2000),ArithmeticError)]
for args,error in invalid:
    try:
        compound_value(*args)
    except error:
        pass
    else:
        raise AssertionError(f"expected {error.__name__}: {args}")
# Exact rational powers avoid using the implementation's decimal algorithm.
exact_cases = 0
for amount in (1.0, 1000.0, 1e-300, 1e300):
    for change in (-0.5, -0.02, 0.0, 0.05, 1.0):
        for horizon in (0, 1, 2, 5, 20):
            target = float(Fraction(amount) * (1 + Fraction(change)) ** horizon)
            assert isclose(compound_value(amount, change, horizon), target, rel_tol=1e-15)
            exact_cases += 1
for amount, change in [(1e-300, 1.0), (1e300, -0.5)]:
    target = float(Fraction(amount) * (1 + Fraction(change)) ** 1100)
    assert compound_value(amount, change, 1100) == target
    exact_cases += 1

# (1 + 1/n)**n approaches e. These cases lose the increment in binary64.
for rate, periods in [(1e-16, 10**16), (2.0**-1074, 2**1074)]:
    assert isclose(compound_value(1, rate, periods), e, rel_tol=1e-15)
close(110 * (1 - .10), 99)
close(110 / (1 + .10), 100)
close(compound_value(1000, .05, 1) - 20 - compound_value(980, .05, 1), 1)

module = Path(__file__).with_name("section_1_01.py")
lesson = next(module.parent.parent.glob("1.01-*.md")).read_text(encoding="utf-8")
listing = lesson.split("```python\n", 1)[1].split("```", 1)[0]
assert listing == module.read_text(encoding="utf-8")
sample = lesson.split("Expected output:", 1)[1].split("```text\n", 1)[1].split("```", 1)[0]
assert subprocess.check_output([sys.executable, str(module)], text=True) == sample
print(f"PASS: {exact_cases} rational benchmarks, two small rates, listing and output")
print(f"PASS: {len(cases)} known growth cases; {scenarios} inverse/recurrence scenarios; "
      f"{len(invalid)} rejection/range cases; fee, discount, and exercise checks")
