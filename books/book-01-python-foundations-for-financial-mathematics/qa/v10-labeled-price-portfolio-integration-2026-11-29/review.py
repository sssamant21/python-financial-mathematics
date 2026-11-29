from pathlib import Path
from fractions import Fraction as F
from datetime import datetime,timezone,timedelta
from itertools import permutations
import re,hashlib,types,sys,copy
from adapter import portfolio_snapshot
base=Path(__file__).resolve().parents[2]/"chapter-21"
pkg=types.ModuleType("financial_toolkit");pkg.__path__=[];sys.modules[pkg.__name__]=pkg
def load(section,name):
    p=next(base.glob(section+"-*"));raw=p.read_bytes();print(section,"SHA256",hashlib.sha256(raw).hexdigest())
    code=re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0]
    m=types.ModuleType("financial_toolkit."+name);sys.modules[m.__name__]=m;exec(compile(code,str(p),"exec"),m.__dict__);return m
r=load("21.09","returns");p=load("21.10","portfolio");v=load("21.13","validation")
start=datetime(2026,1,1,tzinfo=timezone.utc);end=start+timedelta(days=1);cutoff=end+timedelta(hours=1)
def record(label,price,when,source="fixture-v1",currency="USD"):
    return dict(instrument=label,price=price,observed_at=when,available_at=when,source=source,currency=currency)
rows=[dict(instrument=k,first=record(k,a,start),second=record(k,b,end),basis="raw_price") for k,a,b in [("A",100.,110.),("B",100.,95.),("C",50.,60.)]]
weights={"A":.5,"B":.3,"C":.2}
def run(rows,weights=weights):return portfolio_snapshot(rows,weights,start,end,cutoff,"USD",v.validate_price_record,v.validated_price_return,p.portfolio_return)
count=0
# Independently derive the stipulated staged return from raw price ratios.
returns={row["instrument"]:float((F(row["second"]["price"])-F(row["first"]["price"]))/F(row["first"]["price"])) for row in rows}
expected=float(sum(F(weights[k])*F(returns[k]) for k in weights))
for ro in permutations(rows):
    for wo in permutations(weights):
        assert run(list(ro),{k:weights[k] for k in wo})==expected
        count+=1
def reject(rows,w=weights):
    global count
    try:run(rows,w)
    except ValueError:count+=1
    else:raise AssertionError("invalid fixture accepted")
reject([{}]);reject([None]);reject(rows[:-1]);reject([rows[0],rows[0],rows[2]])
for field,value in [("currency","EUR"),("instrument","OTHER"),("observed_at",end+timedelta(hours=1)),("available_at",cutoff+timedelta(seconds=1)),("source","different")]:
    bad=copy.deepcopy(rows);bad[0]["second"][field]=value;reject(bad)
bad=copy.deepcopy(rows);bad[0]["first"]["observed_at"]=start-timedelta(days=1);reject(bad)
bad=copy.deepcopy(rows);bad[0]["basis"]="adjusted";reject(bad)
reject(rows,{"A":.5,"B":.3,"D":.2})
bad=copy.deepcopy(rows);bad[0]["first"]["price"]=1e308;bad[0]["second"]["price"]=1e-308;reject(bad)
# Actual native validators accept different source labels; adapter rejects by declared fixture policy.
a,b=rows[0]["first"],dict(rows[0]["second"],source="different")
assert v.validated_price_return(a,b,cutoff)==returns["A"];count+=1
print("PASS",count,"predicates; 36 independent record/weight orders; staged oracle",expected)
