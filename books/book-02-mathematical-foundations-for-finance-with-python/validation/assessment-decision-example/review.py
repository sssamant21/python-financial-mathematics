"""Compare retained learner example to fresh source output and independent expectations."""
import json,sys,math
from decimal import Decimal as D,localcontext
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parents[1]/"chapter-21/code"))
from section_21_09 import build_report
from section_21_03 import present_value
r=json.loads((here/"report.json").read_text())
assert r==json.loads(json.dumps(build_report()))
assert (r["cash_flow"]["value"],r["sensitivity"]["first_second"],r["replication"]["solution"],
        r["allocation"]["weights"],r["account"]["ending_balance"])==(50,[-200,400],[1,2],[.75,.25],1600)
assert r["limitations"] and r["independent_review"]==r["approval"]=="pending"
with localcontext() as ctx:
    ctx.prec=60
    reference=float(D(125)*(-D(1)/4).exp())
wrong=present_value([(125,1)],.25,"continuous")
correct=present_value([(125,1)],.25,"effective_annual")
assert math.isclose(reference,wrong,rel_tol=0,abs_tol=1e-13) and correct==125/(1+.25)==100
print("five report outputs match; wrong-convention demonstration:",wrong,"corrected input:",correct,"understatement:",correct-wrong)
