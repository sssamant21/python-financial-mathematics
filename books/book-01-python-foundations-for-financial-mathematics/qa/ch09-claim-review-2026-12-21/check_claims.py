"""Run all exact Chapter 9 Python listings and selected independent oracles.

Usage: python -B check_claims.py BOOK_DIR
Uses only standard library; never executes manuscript shell/PowerShell commands.
Decimal expectations derive from exact decimal fixtures or represented binary
balances. Each named check is one verdict; native methods counted separately.
"""
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
from collections import Counter
from decimal import Decimal as D, getcontext
from pathlib import Path
from types import ModuleType

getcontext().prec = 90
root = Path(sys.argv[1])
paths = sorted((root / "chapter-09").glob("9.*.md"))
assert len(paths) == 17
result = Counter()
failures = []

def verdict(category, label, ok, detail=""):
    result[category + ("_pass" if ok else "_fail")] += 1
    print(category, label, "PASS" if ok else "FAIL", detail)
    if not ok:
        failures.append((category, label, str(detail)))

def close(label, actual, expected, *, rel=3e-13, absolute=1e-11, category="oracle"):
    ok = math.isclose(float(actual), float(expected), rel_tol=rel, abs_tol=absolute)
    verdict(category, label, ok, f"actual={actual!r} expected={expected}")

def equal(label, actual, expected):
    verdict("oracle", label, actual == expected, f"actual={actual!r} expected={expected!r}")

def reject(label, call):
    try:
        value = call()
    except (ValueError, TypeError) as exc:
        verdict("oracle", label, True, str(exc))
    else:
        verdict("oracle", label, False, f"accepted {value!r}")

def power(rate, t, m=1):
    return (1 + D(str(rate))/m) ** (D(str(t))*m)

def value(events, rate, target=0, m=1):
    return sum((D(str(a))*power(rate, D(str(target))-D(str(t)), m) for t,a in events), D(0))

def printed(label, displayed, expected, places):
    close(label, displayed, expected, rel=0, absolute=0.5*10**(-places)+1e-12, category="display")

modules = {}
print("Python",sys.version)
for i,p in enumerate(paths,1):
    source=p.read_text()
    blocks=re.findall(r"(?ms)^\x60{3}python[^\n]*\n(.*?)^\x60{3}[ \t]*$",source)
    assert len(blocks)==1, p
    code=blocks[0]
    print("SOURCE",p.name,hashlib.sha256(code.encode()).hexdigest())
    with tempfile.TemporaryDirectory() as temp:
        file=Path(temp)/"listing.py"
        file.write_text(code)
        compiled=subprocess.run([sys.executable,"-m","compileall","-q",str(file)], cwd=temp,capture_output=True,text=True,timeout=30)
        verdict("compile",p.name,compiled.returncode==0,compiled.stderr)
        ran=subprocess.run([sys.executable,"-B",str(file)],cwd=temp,capture_output=True,text=True,timeout=30)
        print(ran.stdout,ran.stderr,sep="\n")
        count=re.search(r"Ran (\d+) tests?",ran.stderr)
        verdict("native_suite",p.name,ran.returncode==0 and count is not None)
        if ran.returncode==0 and count:
            result["native_methods"]+=int(count.group(1))
    module=ModuleType(f"chapter9_{i}")
    sys.modules[module.__name__]=module
    exec(compile(code,p.name,"exec"),module.__dict__)
    modules[i]=module

s=modules[1]
for r,n in [(".04",3),(".05",2),("-.02",1),("0",4),(".1",0)]:
    close(f"9.1 factor {r}/{n}",s.accumulation(float(r),n),power(r,n))
    for a in (1000,-1000):
        close(f"9.1 forward {a}/{r}/{n}",s.equivalent(a,float(r),n,to_future=True),D(a)*power(r,n))
        close(f"9.1 backward {a}/{r}/{n}",s.equivalent(a,float(r),n,to_future=False),D(a)/power(r,n))
printed("9.1 later offer PV",979.59,D(1080)/power(".05",2),2)
printed("9.1 purchasing power (supplement)",1029.41,D(1050)/D("1.02"),2)

s=modules[2]
events=[s.Event("b",1,D("75"),"receipt"),s.Event("a",1,D("-5"),"fee"),s.Event("c",3,D("40"),"receipt"),s.Event("d",3,D("-40"),"fee")]
ordered,grid=s.timeline(events,horizon=4,currency="USD")
equal("9.2 order and event retention",[e.event_id for e in ordered],["a","b","c","d"])
equal("9.2 complete grid",grid,{0:D(0),1:D(70),2:D(0),3:D(0),4:D(0)})
equal("9.2 empty complete grid",s.timeline([],horizon=1,currency="USD")[1],{0:D(0),1:D(0)})
reject("9.2 duplicate",lambda:s.timeline(events+[events[0]],horizon=4,currency="USD"))

s=modules[3]
for p,r,t in [(2400,".06","1.5"),(2400,".005","18"),(3500,".042","2.25"),(8000,".03",".5"),(1000,"0","2")]:
    interest=D(p)*D(r)*D(t)
    a,b=s.simple_interest(p,float(r),float(t))
    close(f"9.3 accrued {p}/{r}/{t}",a,interest)
    close(f"9.3 maturity {p}/{r}/{t}",b,D(p)+interest)
for basis in (360,365):
    t=s.year_fraction(90,basis)
    close(f"9.3 fraction {basis}",t,D(90)/basis)
    close(f"9.3 interest {basis}",s.simple_interest(10000,.06,t)[0],D(600)*90/basis)
printed("9.3 fixed 365 display",147.95,D(600)*90/365,2)

s=modules[4]
for p,r,n in [(2000,".04",3),(1500,".03",2),(800,".02",3),(500,"-.15",3)]:
    close(f"9.4 closing {p}/{r}",s.compound_amount(p,float(r),n),D(p)*power(r,n))
    for k,opening,interest,closing in s.schedule(p,float(r),n):
        close(f"9.4 row {p}/{r}/{k} opening",opening,D(p)*power(r,k-1))
        close(f"9.4 row {p}/{r}/{k} interest",interest,D(p)*power(r,k-1)*D(r))
        close(f"9.4 row {p}/{r}/{k} closing",closing,D(p)*power(r,k))
printed("9.4 practice 800",848.9664,D(800)*power(".02",3),4)

s=modules[5]
for a,r,n in [(5000,".04",3),(-2160,".08",1),(1210,".1",2),(1000,"-.02",1),(-1000,"0",3)]:
    close(f"9.5 PV {a}/{r}",s.present_value(a,float(r),n),D(a)/power(r,n))
printed("9.5 PV display",4444.98,D(5000)/power(".04",3),2)
printed("9.5 incorrect reduction forward",4949.4016,D(4400)*power(".04",3),4)

s=modules[6]
for a,r,start,end in [(7500,".045",0,4),(8000,".045",2,4),(3000,".06",2,4),(-1000,".05",0,1),(1000,"-.02",0,2)]:
    exp=D(a)*power(r,end-start)
    close(f"9.6 target {a}/{r}/{start}",s.value_at(a,float(r),start=start,target=end),exp)
    close(f"9.6 elapsed {a}/{r}/{start}",s.future_value(a,float(r),end-start),exp)
printed("9.6 worked FV",8943.8895046875,D(7500)*power(".045",4),10)

s=modules[7]
for r,n in [(".04",0),(".04",1),(".04",2),(".04",3),("-.02",1),(".05",3)]:
    close(f"9.7 factor {r}/{n}",s.discount_factor(float(r),n),1/power(r,n))
    close(f"9.7 signed PV {r}/{n}",s.discounted_payment(-5000,float(r),n),-D(5000)/power(r,n))
close("9.7 interval",s.discount_between(.04,valuation=2,payment=5),1/power(".04",3))
printed("9.7 year 3 factor",.888996359,1/power(".04",3),9)

events=[(1,300),(2,-40),(3,120),(3,900)]
s=modules[8]
flows=[s.Flow(str(i),t,a) for i,(t,a) in enumerate(events)]
for target in (0,2,3,5):
    rows,total=s.value_flows(flows,.05,target=target)
    close(f"9.8 target {target}",total,value(events,".05",target))
    equal(f"9.8 target {target} row count",len(rows),4)
    for identifier,t,a,f,pv in rows:
        close(f"9.8 target {target} event {identifier} factor",f,power(".05",target-t))
        close(f"9.8 target {target} event {identifier} value",pv,D(str(a))*power(".05",target-t))
printed("9.8 PV total",1130.55,value(events,".05"),2)
printed("9.8 FV total",1308.75,value(events,".05",3),2)

s=modules[9]
for rate in ("0",".05",".1"):
    flows=[s.Flow(str(i),t,a) for i,(t,a) in enumerate(events)]
    close(f"9.9 scenario {rate}",s.net_present_value(1100,flows,float(rate))[1],value(events,rate)-1100)
for rate in (".1",".15",".2"):
    flows=[s.Flow("in",1,230),s.Flow("out",2,-132)]
    close(f"9.9 mixed-sign NPV {rate}",s.net_present_value(100,flows,float(rate))[1],value([(0,-100),(1,230),(2,-132)],rate))
reject("9.9 no double count",lambda:s.net_present_value(100,[s.Flow("cost",0,-100)],.05))
printed("9.9 10% scenario display",-93.99,value(events,".1")-1100,2)
printed("9.9 incremental display",-27.27,value([(0,-100),(1,80)],".1"),2)

s=modules[10]
for rate,m in [(".06",12),(".08",4),("-.1",4),(".12",12),("0",365)]:
    close(f"9.10 nominal {rate}/{m}",s.nominal_to_effective(float(rate),m),power(rate,1,m)-1)
    close(f"9.10 effective {rate}/{m}",s.effective_to_nominal(float(rate),m),m*((1+D(rate))**(D(1)/m)-1))
printed("9.10 quarterly nominal display",7.77061876,400*((D("1.08"))**(D(1)/4)-1),8)

s=modules[11]
for m in (1,2,4,12,365,1000000):
    close(f"9.11 EAR {m}",s.effective_annual(.06,m),power(".06",1,m)-1)
    close(f"9.11 FV {m}",s.future_value(10000,.06,m,1),10000*power(".06",1,m))
    close(f"9.11 fixed EAR nominal {m}",s.nominal_for_effective(.06,m),m*(D("1.06")**(D(1)/m)-1))
printed("9.11 daily rate display",6.183131,100*(power(".06",1,365)-1),6)

s=modules[12]
for amount,r,t in [(10000,".06","1"),(15000,".04","3"),(2000,".04","1.5"),(-5000,"-.03","2")]:
    close(f"9.12 FV {amount}/{r}",s.future_value(amount,float(r),float(t)),D(amount)*(D(r)*D(t)).exp())
    close(f"9.12 PV {amount}/{r}",s.present_value(amount,float(r),float(t)),D(amount)*(-D(r)*D(t)).exp())
for rate in (".05","-.05","0"):
    close(f"9.12 EAR {rate}",s.effective_annual(float(rate)),D(rate).exp()-1)
    close(f"9.12 continuous {rate}",s.continuous_from_effective(float(rate)),(1+D(rate)).ln())
close("9.12 nominal monthly continuous",s.continuous_from_nominal(.06,12),12*(1+D(".06")/12).ln())
printed("9.12 PV display",13303.81,15000*(-D(".12")).exp(),2)

s=modules[13]
for p,f,t in [(8000,9680,2),(-100,-81,2),(1000,1000,3),(400,420,1)]:
    ratio=D(f)/D(p)
    close(f"9.13 periodic {p}/{f}",s.periodic_rate(p,f,t),ratio**(D(1)/t)-1)
    close(f"9.13 effective {p}/{f}",s.effective_annual(p,f,t),ratio**(D(1)/t)-1)
    close(f"9.13 continuous {p}/{f}",s.continuous_rate(p,f,t),ratio.ln()/t)
    close(f"9.13 nominal {p}/{f}",s.nominal_annual(p,f,t,12),12*(ratio**(D(1)/(12*t))-1))
# For distinct adjacent binary64 values, ratio rounding is a material relative
# error in the inferred small rate. Absolute tolerances must not hide it.
for p in (1e16,-1e16):
    for f in (math.nextafter(p,0.0),math.nextafter(p,math.copysign(math.inf,p))):
        ratio=D.from_float(f)/D.from_float(p)
        for label,actual,expected in (
            ("periodic",s.periodic_rate(p,f,1),ratio-1),
            ("effective",s.effective_annual(p,f,1),ratio-1),
            ("continuous",s.continuous_rate(p,f,1),ratio.ln()),
            ("nominal",s.nominal_annual(p,f,1,12),12*(ratio**(D(1)/12)-1)),
        ):
            close(f"9.13 represented nearby {p!r}/{f!r} {label}",actual,expected,rel=2e-14,absolute=0)
reject("9.13 opposite balances",lambda:s.effective_annual(100,-100,1))

s=modules[14]
for p,f,r in [(1000,1210,".1"),(100,81,"-.1"),(100,200,".08"),(-100,-121,".1")]:
    close(f"9.14 effective {p}/{f}/{r}",s.effective_years(p,f,float(r)),(D(f)/D(p)).ln()/(1+D(r)).ln())
close("9.14 monthly crossing",s.periodic_periods(100,110,.01),D("1.1").ln()/D("1.01").ln())
close("9.14 continuous",s.continuous_years(100,200,.05),D(2).ln()/D(".05"))
close("9.14 nominal monthly",s.nominal_years(100,200,.06,12),D(2).ln()/(12*(1+D(".06")/12).ln()))
reject("9.14 zero growth equal",lambda:s.effective_years(100,100,0))
reject("9.14 both zero ambiguous",lambda:s.effective_years(0,0,.05))
reject("9.14 opposing signed magnitude",lambda:s.effective_years(-100,-90,.05))
printed("9.14 first crossing fractional display",9.579,D("1.1").ln()/D("1.01").ln(),3)

s=modules[15]
for p,r,t,m in [(1000,".06","2",12),(-800,"-.1","1.5",4),(2345,".08",".25",12)]:
    close(f"9.15 FV {p}",s.future_value(p,float(r),float(t),m),D(p)*power(r,t,m))
    close(f"9.15 PV {p}",s.present_value(p,float(r),float(t),m),D(p)/power(r,t,m))
    close(f"9.15 EAR {p}",s.effective_annual(float(r),m),power(r,1,m)-1)
    close(f"9.15 conversion {p}",s.nominal_from_effective(float(r),m),m*((1+D(r))**(D(1)/m)-1))
close("9.15 inverse nominal",s.solve_nominal_rate(100,120,2,4),4*(D("1.2")**(D(1)/8)-1))
close("9.15 inverse years",s.solve_years(100,120,.06,4),D("1.2").ln()/(4*(1+D(".06")/4).ln()))
close("9.15 continuous FV",s.continuous_future_value(500,.04,3),500*D(".12").exp())
close("9.15 continuous PV",s.continuous_present_value(-500,.04,3),-500*(-D(".12")).exp())
close("9.15 fractional dated NPV",s.net_present_value([(0,-200),(.5,100),(1.25,140)],.06,4),value([(0,-200),(.5,100),(1.25,140)],".06",m=4))

s=modules[16]
events=[(0,-1000),(.5,400),(1.25,500),(2,300)]
parsed=s.parse_cashflow_csv("year,amount\n0,-1000\n0.5,400\n1.25,500\n2,300\n")
equal("9.16 parsed complete events",parsed,events)
convention=s.Convention(.08,12)
report=json.loads(json.dumps(s.report(parsed,convention),allow_nan=False))
equal("9.16 report convention",(report["rate_convention"],report["compounds_per_year"],report["event_count"]),("nominal_annual",12,4))
close("9.16 report NPV",report["npv"],value(events,".08",m=12))
close("9.16 report EAR",report["effective_annual_rate"],power(".08",1,12)-1)
for row,(t,a) in zip(report["cash_flows"],events):
    equal(f"9.16 event {t} identity",(row["year"],row["amount"]),(t,a))
    close(f"9.16 event {t} discount",row["discount_factor"],1/power(".08",t,12))
    close(f"9.16 event {t} PV",row["present_value"],D(a)/power(".08",t,12))
reject("9.16 malformed CSV",lambda:s.parse_cashflow_csv("year,amount\n1,100,extra\n"))

s=modules[17]
for a,r,t,m in [(2500,".06",3,1),(3000,".04",5,1),(1000,"-.05",2,1),(1000,".06",1,12)]:
    close(f"9.17 FV {a}/{r}",s.fv(a,float(r),t,m),D(a)*power(r,t,m))
for a,r,t in [(5500,".08",1),(8000,".05",4),(1,".07",3)]:
    close(f"9.17 PV {a}/{r}",s.pv(a,float(r),t),D(a)/power(r,t))
events=[(0,-1000),(1,400),(2,500),(3,300)]
close("9.17 integrated NPV",s.npv(events,.08,12),value(events,".08",m=12))
printed("9.17 integrated display",31.8192,value(events,".08",m=12),4)

print("TOTAL",dict(result))
print("FAILURES",failures)
sys.exit(bool(failures))
