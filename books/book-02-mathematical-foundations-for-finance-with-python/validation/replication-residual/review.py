from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report,validate_component_semantics,solve_2x2
r = build_report()
m,t = [[3,0],[0,1]],[10**16,2]
x=solve_2x2(m,t)
# Nearest half-integer to 10^16/3 at this exponent ends in .5.
assert x["residual"] == (0.5,0) and x["solution"][0].as_integer_ratio()==(6666666666666667,2)
r["replication"].update(inputs={"matrix":m,"target":t},**x)
validate_component_semantics(r)
r["replication"]["residual"]=(0,0)
try: validate_component_semantics(r)
except ValueError as e: assert "residual 0" in str(e)
else: raise AssertionError("accepted erased residual")
print("accepted exact half-unit residual; rejected erased residual")
