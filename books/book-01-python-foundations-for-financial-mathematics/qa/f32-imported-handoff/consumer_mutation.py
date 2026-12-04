"""One reader may edit its own scenario without changing another reader's valuation."""
import runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name("review.py")))
idx=h["inputs"]
args=(idx,idx["A"]["as_of"],"A",0,"0")
first=h["resolve"](*args)
first["annual_contribution"]="25.00"
first["return_scenarios"][1]="0.5"
second=h["resolve"](*args)
def next_balance(rec):
    return h["env"]["fv"]([(0,100),(1,float(rec["annual_contribution"]))],float(rec["return_scenarios"][1]),1)
assert next_balance(first)==175 and next_balance(second)==100, "reader mutation changed stored scenario"
print("Reader sensitivity value 175; next reader retains original 100")
