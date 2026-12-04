"""Read the captured Section 21.9 CLI report, not the solver or benchmark registry."""
import json,math
from fractions import Fraction as Q
from pathlib import Path
r=json.loads(Path(__file__).with_name("section_21_09.py.stdout").read_text())
assert r["cash_flow"]["value"]==100/2
d1,d2=r["sensitivity"]["first_second"]
assert (d1,d2)==(-2*100,4*100) and Q(d1)*Q(1,10000)==-Q(1,50)
x,y=r["replication"]["solution"]
assert (x+y,x+2*y)==(3,5) and r["replication"]["residual"]==[0,0]
# Minimizing the weight objective gives 4w-3=0 for the stated decimal targets.
w=Q(3,4); z=1-w
assert r["allocation"]["weights"]==[w,z]
objective=(w-Q(7,10))**2+(z-Q(2,10))**2
assert objective==Q(1,200) and math.isclose(r["allocation"]["objective"],objective,rel_tol=0,abs_tol=1e-15)
assert r["account"]["ending_balance"]==1000+3*200
assert (r["validation_execution"],r["approval"],r["independent_review"])==("not run","pending","pending")
print("five component examples match independent calculations; payload status preserved")
