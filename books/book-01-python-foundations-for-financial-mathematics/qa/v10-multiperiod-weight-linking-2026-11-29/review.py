from pathlib import Path
from fractions import Fraction as F
from datetime import datetime,timezone,timedelta
from itertools import product,permutations
import re,hashlib,types,sys,copy,math
base=Path(__file__).resolve().parents[2]/"chapter-21"
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"v10-labeled-price-portfolio-integration-2026-11-29"))
from adapter import portfolio_snapshot
pkg=types.ModuleType("financial_toolkit");pkg.__path__=[];sys.modules[pkg.__name__]=pkg
def load(section,name):
    p=next(base.glob(section+"-*"));raw=p.read_bytes();print(section,"SHA256",hashlib.sha256(raw).hexdigest())
    code=re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0]
    m=types.ModuleType("financial_toolkit."+name);sys.modules[m.__name__]=m;exec(compile(code,str(p),"exec"),m.__dict__);return m
r=load("21.09","returns");p=load("21.10","portfolio");v=load("21.13","validation")
def link_periods(periods):
    """Supplemental strict fictional chain, no external flows or source authentication."""
    if type(periods) is not list or not 1<=len(periods)<=20:
        raise ValueError("bounded period list")
    previous_end=None;previous_records=None;values=[]
    for item in periods:
        if type(item) is not dict or set(item)!={"start","end","cutoff","weight_snapshot","records","external_flow"}:
            raise ValueError("period schema")
        start,end,cutoff=item["start"],item["end"],item["cutoff"]
        if not all(type(t) is datetime and t.tzinfo is timezone.utc for t in (start,end,cutoff)) or not start<end<=cutoff:
            raise ValueError("fixture UTC timing")
        if previous_end is not None and start!=previous_end:
            raise ValueError("noncontiguous periods")
        if type(item["external_flow"]) is not float or item["external_flow"]!=0.:
            raise ValueError("external flows unsupported")
        w=item["weight_snapshot"]
        if type(w) is not dict or set(w)!={"weights","observed_at","available_at"}:
            raise ValueError("weight snapshot schema")
        wo,wa=w["observed_at"],w["available_at"]
        if not all(type(t) is datetime and t.tzinfo is timezone.utc for t in (wo,wa)) or not wo<=wa<=start:
            raise ValueError("weights not available at period start")
        ret=portfolio_snapshot(item["records"],w["weights"],start,end,cutoff,"USD",v.validate_price_record,v.validated_price_return,p.portfolio_return)
        first={row["instrument"]:row["first"] for row in item["records"]}
        if previous_records is not None and first!=previous_records:
            raise ValueError("boundary price records disagree")
        previous_records={row["instrument"]:row["second"] for row in item["records"]}
        previous_end=end;values.append(ret)
    return values,r.linked_return(values)
t=datetime(2026,1,1,tzinfo=timezone.utc);dates=[t+timedelta(days=i) for i in range(3)]
def record(k,price,when):return dict(instrument=k,price=price,observed_at=when,available_at=when,source="fixture-v1",currency="USD")
price={k:[record(k,x,when) for x,when in zip(xs,dates)] for k,xs in [("A",(100.,110.,99.)),("B",(100.,90.,99.))]}
periods=[]
for i,w in enumerate(({"A":.6,"B":.4},{"A":.8,"B":.2})):
    periods.append(dict(start=dates[i],end=dates[i+1],cutoff=dates[i+1],weight_snapshot=dict(weights=w,observed_at=dates[i],available_at=dates[i]),records=[dict(instrument=k,first=price[k][i],second=price[k][i+1],basis="raw_price") for k in price],external_flow=0.))
expected=[]
for item in periods:
    rr={x["instrument"]:float((F(x["second"]["price"])-F(x["first"]["price"]))/F(x["first"]["price"])) for x in item["records"]}
    expected.append(float(sum(F(w)*F(rr[k]) for k,w in item["weight_snapshot"]["weights"].items())))
linked=float(math.prod(1+F(x) for x in expected)-1)
count=0
for o1,o2,w1,w2 in product(permutations(range(2)),repeat=4):
    fixture=copy.deepcopy(periods)
    for item,order,wo in zip(fixture,(o1,o2),(w1,w2)):
        item["records"]=[item["records"][i] for i in order]
        keys=list(item["weight_snapshot"]["weights"]);item["weight_snapshot"]["weights"]={keys[i]:item["weight_snapshot"]["weights"][keys[i]] for i in wo}
    assert link_periods(fixture)==(expected,linked);count+=1
def reject(fixture):
    global count
    try:link_periods(fixture)
    except ValueError:count+=1
    else:raise AssertionError("invalid chain accepted")
for edit in ("late weights","gap","revision","flow","currency","missing weight"):
    f=copy.deepcopy(periods)
    if edit=="late weights":f[1]["weight_snapshot"]["available_at"]=dates[1]+timedelta(seconds=1)
    if edit=="gap":f[1]["start"]=dates[1]+timedelta(seconds=1)
    if edit=="revision":f[1]["records"][0]["first"]=dict(f[1]["records"][0]["first"],price=111.)
    if edit=="flow":f[1]["external_flow"]=1.
    if edit=="currency":f[1]["records"][0]["second"]["currency"]="EUR"
    if edit=="missing weight":del f[1]["weight_snapshot"]["weights"]["B"]
    reject(f)
reject(periods[::-1]);reject([])
print("PASS",count,"predicates; 16 independent order quadruples; period returns",expected,"linked",linked)
