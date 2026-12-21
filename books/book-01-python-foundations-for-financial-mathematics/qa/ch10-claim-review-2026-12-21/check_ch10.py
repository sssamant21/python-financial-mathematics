"""Run Chapter 10 native source, then compare functions to direct Decimal timelines.
Usage: python check_ch10.py BOOK_DIRECTORY
"""
from decimal import Decimal as D, getcontext, ROUND_HALF_UP
from datetime import date
from pathlib import Path
import math, re, subprocess, sys, tempfile, importlib.util
getcontext().prec=80
root=Path(sys.argv[1])
files=sorted((root/"chapter-10").glob("10.*.md"))
assert len(files)==15
modules={}
native=methods=snippets=0
with tempfile.TemporaryDirectory() as td:
    for p in files:
        idx=int(p.name[3:5])
        blocks=re.findall(r"(?m)^\x60{3}python[^\n]*\n(.*?)^\x60{3}\s*$",p.read_text(),re.S|re.M)
        suites=[b for b in blocks if "unittest.main" in b]
        assert len(suites)==1,p
        for i,b in enumerate(blocks):
            target=Path(td)/f"chapter10_{idx}_{i}.py"
            target.write_text(b)
            compile(b,str(target),"exec")
            out=subprocess.run([sys.executable,str(target)],capture_output=True,text=True,timeout=90)
            print(p.name,"block",i,"exit",out.returncode,flush=True)
            print(out.stdout+out.stderr,end="",flush=True)
            assert out.returncode==0
            if b in suites:
                n=int(re.search(r"Ran (\d+) tests?",out.stderr).group(1))
                assert n=={1:8,2:10,3:10,7:14}.get(idx,12) and re.search(r"(?m)^OK$",out.stderr)
                native+=1
                methods+=n
                spec=importlib.util.spec_from_file_location(target.stem,target)
                mod=importlib.util.module_from_spec(spec)
                sys.modules[spec.name]=mod
                spec.loader.exec_module(mod)
                modules[idx]=mod
            else:
                snippets+=1

def dec(x):
    return D(str(x))

def value(flows,rate,at=0):
    base=1+dec(rate)
    return sum((dec(c)*base**(dec(at)-dec(t)) for t,c in flows),D(0))

def level(c,n,first=1):
    return [(k,dec(c)) for k in range(first,first+n)]

def growth(c,g,n,first=1):
    amount=dec(c)
    result=[]
    for k in range(first,first+n):
        result.append((k,amount))
        amount*=1+dec(g)
    return result

def dated(flows,r,anchor,basis):
    return value([(D((day-anchor).days)/basis,amount) for day,amount in flows],r)

def cents(x):
    return x.quantize(D(".01"),rounding=ROUND_HALF_UP)

checks=0
def test(label,actual,expected,rel=2e-12,absolute=2e-10):
    global checks
    assert math.isclose(float(actual),float(expected),rel_tol=rel,abs_tol=absolute),(label,actual,expected)
    checks+=1
    print("PASS",label,actual,"expected",expected,flush=True)
def exact(label,actual,expected):
    global checks
    assert actual==expected,(label,actual,expected)
    checks+=1
    print("PASS",label,actual,flush=True)
def rejects(label,fn):
    global checks
    try:
        fn()
    except (ValueError,TypeError):
        checks+=1
        print("PASS",label,"explicit rejection",flush=True)
    else:
        raise AssertionError(label)
# Fractional-year timing, signed rates and nonzero valuation dates.
m=modules[1]
flows=[(0,-1000),(1,600),(2,600),(2.5,-50)]
events=[m.CashFlow(t,c) for t,c in flows]
for r,at in ((.1,0),(.1,3.2),(-.1,0),(0,2)):
    test(f"10.1 whole stream {r,at}",m.value_at(events,r,at),value(flows,r,at))
test("10.1 single receipt",m.present_value(m.CashFlow(2,121),.1),D(100))
m=modules[2]
anchor=date(2024,1,1)
fl=[(date(2025,1,1),110),(date(2024,1,1),-100),(date(2024,6,30),25),(date(2024,6,30),-5)]
for basis,den in (("ACT/365F",365),("ACT/360",360)):
    test("10.2 leap-year "+basis,m.year_fraction(anchor,date(2025,1,1),basis),D(366)/den)
    ee=[m.CashFlow(d,c,str(i)) for i,(d,c) in enumerate(fl)]
    test("10.2 dated NPV "+basis,m.npv(ee,anchor,.1,basis),dated(fl,.1,anchor,den))
    exact("10.2 stable ordering "+basis,[x[2] for x in m.schedule(ee,anchor,basis)],["1","2","3","0"])
rejects("10.2 pre-origin event",lambda:m.year_fraction(anchor,date(2023,12,31)))
# Independent direct sums (including negative rates, zero rate, tiny rates and signed amounts).
for c,r,n in ((100,.1,3),(-700,-.03,5),(250,0,4),(1000,1e-12,20)):
    ordinary=level(c,n)
    due=level(c,n,0)
    expected_pv,expected_fv=value(ordinary,r),value(ordinary,r,n)
    for i,pvf,fvf in ((3,"pv_level_ordinary","fv_level_ordinary"),(4,"pv","fv")):
        test(f"10.{i} ordinary PV {c,r,n}",getattr(modules[i],pvf)(c,r,n),expected_pv)
        test(f"10.{i} ordinary FV {c,r,n}",getattr(modules[i],fvf)(c,r,n),expected_fv)
    test(f"10.4 inverse {c,r,n}",modules[4].payment_from_pv(float(expected_pv),r,n),c)
    test(f"10.5 due PV {c,r,n}",modules[5].due_pv(c,r,n),value(due,r))
    test(f"10.5 due FV {c,r,n}",modules[5].due_fv(c,r,n),value(due,r,n))
    test(f"10.5 inverse {c,r,n}",modules[5].due_payment_from_pv(float(value(due,r)),r,n),c)
    deferred=level(c,n,4)
    test(f"10.6 deferred PV {c,r,n}",modules[6].deferred_pv(c,r,n,3),value(deferred,r))
    test(f"10.6 inverse {c,r,n}",modules[6].deferred_payment(float(value(deferred,r)),r,n,3),c)
exact("10.3 deferred schedule",modules[3].level_cash_flows(100,3,4),[(4,100),(5,100),(6,100)])
test("10.3 shifted timeline",modules[3].pv_from_timeline(100,.1,3,2),value(level(100,3,2),.1))
for c,r,g,n in ((100,.1,.05,3),(100,.05,.05,4),(100,.050000000001,.05,40),(-50,-.04,-.08,5),(100,.02,.09,8)):
    stream=growth(c,g,n)
    test(f"10.7 growing PV {c,r,g,n}",modules[7].pv(c,r,g,n),value(stream,r))
    test(f"10.7 growing FV {c,r,g,n}",modules[7].fv(c,r,g,n),value(stream,r,n))
    test(f"10.7 timeline {c,r,g,n}",modules[7].pv_timeline(c,r,g,n),value(stream,r))
# Limit oracle: explicit 2000 payment truncation, residual bound < 1e-40.
for c,r,g in ((100,.08,0),(100,.08,.03),(-50,.1,-.02)):
    long=growth(c,g,2000)
    expected=value(long,r)
    tail=abs(dec(c))*(1+dec(g))**2000/(1+dec(r))**2000/(dec(r)-dec(g))
    assert tail < D("1e-35"),tail
    if g==0:
        mm=modules[8]
        test("10.8 level perpetuity",mm.perpetuity_pv(c,r),expected)
        test("10.8 finite truncation",mm.finite_annuity_pv(c,r,40),value(long[:40],r))
        test("10.8 due",mm.perpetuity_due_pv(c,r),value(growth(c,g,2000,0),r))
        test("10.8 deferral",mm.deferred_perpetuity_pv(c,r,2),value(growth(c,g,2000,3),r))
    mm=modules[9]
    test(f"10.9 ordinary {c,r,g}",mm.pv(c,r,g),expected)
    test(f"10.9 finite {c,r,g}",mm.finite_pv(c,r,g,40),value(long[:40],r))
    test(f"10.9 due {c,r,g}",mm.due_pv(c,r,g),value(growth(c,g,2000,0),r))
    test(f"10.9 deferral {c,r,g}",mm.deferred_pv(c,r,g,2),value(growth(c,g,2000,3),r))
rejects("10.8 zero discount",lambda:modules[8].perpetuity_pv(100,0))
rejects("10.9 equal rate",lambda:modules[9].pv(100,.05,.05))
rejects("10.9 growth above discount",lambda:modules[9].pv(100,.04,.05))
mixed=[(0,-500),(1,200),(3,400),(3,-10)]
for at in (0,2,3,5):
    test(f"10.10 repeated/mixed horizon {at}",modules[10].value_at(mixed,.1,at),value(mixed,.1,at))
fl=[(date(2026,1,1),-1000),(date(2026,4,15),250),(date(2026,11,30),500),(date(2027,3,1),400)]
exact("10.11 example day counts",[(d-fl[0][0]).days for d,c in fl],[0,104,333,424])
for anchor in (date(2026,1,1),date(2026,6,1)):
    test(f"10.11 anchor {anchor}",modules[11].xnpv(.1,list(reversed(fl)),anchor),dated(fl,.1,anchor,365))
test("10.11 default earliest anchor",modules[11].xnpv(.1,list(reversed(fl))),dated(fl,.1,fl[0][0],365))
project=[-100,60,60]
for r in (.05,.1,.15):
    test(f"10.12 NPV {r}",modules[12].npv(r,project),value(list(enumerate(project)),r))
    test(f"10.12 PI {r}",modules[12].profitability_index(r,project),value([(1,60),(2,60)],r)/100)
rejects("10.12 PI later outflow",lambda:modules[12].profitability_index(.1,[-100,200,-40]))
# Algebraic root benchmark for quadratic in x=1+r: -100*x*x+60*x+60=0.
root=(D(60)+D(27600).sqrt())/200-1
m=modules[13]
test("10.13 algebraic quadratic IRR",m.irr_bisect(project),root,absolute=2e-10)
for lo,hi,expected in ((.05,.15,.1),(.15,.25,.2)):
    rr=m.irr_bisect([-100,230,-132],lo,hi)
    test("10.13 multi-root "+str(expected),rr,expected,absolute=2e-10)
    test("10.13 multi-root residual "+str(expected),value([(0,-100),(1,230),(2,-132)],rr),0,absolute=2e-9)
rejects("10.13 same-sign bracket with roots elsewhere",lambda:m.irr_bisect([-100,230,-132],0,.3))
# Capstone schedule validation (generated records compared to explicit times and amounts).
m=modules[14]
for name,rs,expected in (("due",m.ordinary(100,3,start=0),level(100,3,0)),("deferred",m.ordinary(300,3,start=4),level(300,3,4)),("growing",m.growing(100,.05,3),growth(100,.05,3))):
    exact("10.14 schedule timestamps "+name,[x.period for x in rs],[t for t,c in expected])
    for x,(t,c) in zip(rs,expected):
        test(f"10.14 schedule {name} {t}",x.amount,c)
    test("10.14 valuation "+name,m.value_at(rs,.1,5),value(expected,.1,5))
test("10.14 IRR",m.irr([m.CashFlow(t,c) for t,c in enumerate(project)]),root,absolute=2e-10)
m=modules[15]
test("10.15 ordinary",m.annuity(1000,5,.07),value(level(1000,5),.07))
test("10.15 due",m.annuity(500,4,.08,0),value(level(500,4,0),.08))
test("10.15 deferred",m.annuity(300,3,.06,4),value(level(300,3,4),.06))
test("10.15 growing",m.growing(100,.05,3,.1),value(growth(100,.05,3),.1))
test("10.15 IRR",m.bisect_irr(list(enumerate(project)),0,1),root,absolute=2e-10)
# Confirm selected printed amounts via direct timeline, separately from source API calls.
answers={
 "10.1 NPV":value([(0,-1000),(1,600),(2,600)],.1),
 "10.3 ordinary PV":value(level(100,3),.1),
 "10.5 due PV":value(level(100,3,0),.1),
 "10.6 deferred":value(level(100,3,3),.1),
 "10.7 growing":value(growth(100,.05,3),.1),
 "10.10 mixed PV":value([(0,-500),(1,200),(3,400)],.1),
 "10.11 dated NPV":dated(fl,.1,fl[0][0],365),
 "10.12 negative NPV":value([(0,-100),(1,40),(2,40)],.1),
 "10.15 ex2 PV":value([(2,500)],.06),
 "10.15 ex2 FV":value([(2,500)],.06,5),
 "10.15 ex4":value(level(1000,5),.07),
 "10.15 ex5":value(level(250,4),.05,4),
 "10.15 ex6":value(level(500,4,0),.08),
 "10.15 ex7":value(level(300,3,4),.06),
 "10.15 ex8":value(growth(100,.05,3),.1),
 "10.15 ex14":value([(0,-500),(1,300),(2,300)],.1),
 "10.15 ex17 A":value([(0,-4000)]+level(1200,4),.08),
 "10.15 ex17 B":value([(0,-5000)]+level(1550,4),.08),
 "10.15 ex18":value([(0,-2000),(.25,1300),(.75,900)],.08),
 **{f"10.15 ex19 {r}":value([(0,-1000),(1,400),(2,450),(3,500)],r) for r in (.05,.1,.15)}
}
for label,result in answers.items():
    print("ORACLE",label,cents(result))
print("ORACLE quadratic IRR",root)
print("NATIVE",native,"suites",methods,"methods",snippets,"standalone snippets; SOURCE-ORACLE",checks,"comparisons;",len(answers),"supplemental displayed-amount calculations")
