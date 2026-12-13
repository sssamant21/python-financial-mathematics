"""Supplemental single-provider selection across instruments and dates."""
import json, runpy
from pathlib import Path
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name("asof_ties.py")))
p,select=h["p"],h["select"]
first,last=json.loads(p["example"]())
rows=[first,last,dict(last,close="105",available_at="2026-01-07T22:00:00Z"),
      dict(first,instrument="B",close="200"),dict(last,instrument="B",close="190")]
for ordered in (rows,rows[::-1]):
    groups={}
    for r in ordered:
        key=tuple(r[k] for k in ("instrument","currency","price_type","observation_date"))
        groups.setdefault(key,[]).append(r)
    assert len(groups)==4
    for cut,a_return in [(last["available_at"],Fraction(3,200)),(rows[2]["available_at"],Fraction(1,20))]:
        for instrument,expected in [(first["instrument"],a_return),("B",Fraction(-1,20))]:
            pair=[select(groups[k],cut) for k in sorted(groups) if k[0]==instrument]
            out,_=p["run_pipeline"](json.dumps(pair).encode(),cut)
            assert Fraction(json.loads(out)["simple_return"])==expected
print("Eight instrument/cutoff/order returns passed")
