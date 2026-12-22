"""Exact selected listings/transcripts; independent Fraction oracles; scoped checks.
Usage: python check_claims.py chapter-01
"""
import contextlib
from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
import io
import math
from pathlib import Path
import platform
import re
import subprocess
import sys

root = Path(sys.argv[1])
docs = {n: next(root.glob(f"1.{n:02}-*.md")).read_text() for n in range(6,14)}
sections = {}
for n, doc in docs.items():
    for m in re.finditer(r"^## (1\.\d+\.\d+) .*?\n(.*?)(?=^## |\Z)", doc, re.M|re.S):
        sections[m[1]] = m[2]
rows = []
runs = []

def check(label, actual, expected, approx=False):
    ok = math.isclose(float(actual), float(expected), rel_tol=1e-13, abs_tol=1e-13) if approx else actual == expected
    rows.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label}: actual={actual!r} expected={expected!r}")

def fences(section):
    return re.findall(r"^```(\w+)\n(.*?)^```", sections[section], re.M|re.S)

def execute(section, i, ns=None):
    ns = {} if ns is None else ns
    lang, code = fences(section)[i-1]
    assert lang == "python"
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), localcontext():
        exec(compile(code, f"{section}/{i}", "exec"), ns)
    runs.append((section,i))
    print(f"SOURCE {section}/{i} sha256={hashlib.sha256(code.encode()).hexdigest()} stdout={buf.getvalue()!r}")
    return ns, buf.getvalue().strip()

def transcript(section, i, j, ns=None):
    ns, out = execute(section, i, ns)
    lang, expected = fences(section)[j-1]
    assert lang == "text"
    check(f"{section}/{j} printed transcript", out, expected.strip())
    return ns

def growth(p, r, n):
    for _ in range(n):
        p += p*r
    return p

def cents(v):
    v = F(v)
    whole, rem = divmod(abs(v.numerator)*100,v.denominator)
    whole += 2*rem >= v.denominator
    return ("-" if v<0 else "")+f"{whole//100:,}.{whole%100:02}"

print("ENV", platform.python_version(), platform.platform())
ns = transcript("1.6.2", 1, 3)
exact = growth(F(1000), F("0.05"), 3)
check("1.6.2 independent compound", ns["future_value"], exact, approx=True)
transcript("1.6.6",1,2)
transcript("1.6.14",2,3,ns)
transcript("1.6.16",1,2)
transcript("1.6.17",1,2)
for sec, i, name, expected in [
    ("1.8.3",1,"total_cash_flow",F(1250)),
    ("1.8.4",1,"net_amount",F(35000)),
    ("1.8.4",2,"price_change",F(8)),
    ("1.8.5",1,"interest",F(500)),
    ("1.8.6",1,"weight",F(1,4)),
    ("1.8.9",2,"remaining_months",F(5)),
    ("1.8.11",1,"future_value",growth(F(10000),F(".05"),3)),
    ("1.8.12",1,"present_value",F(10000)/growth(F(1),F(".05"),3)),
    ("1.8.13",1,"relative_change",F(8,100)),
    ("1.8.17",1,"balance",F(10500)),
    ("1.8.18",1,"result",F(160)),
    ("1.8.23",1,"future_value",growth(F(10000),F(".05"),3)),
    ("1.8.25",1,"total_rate",F(525,10000)),
    ("1.8.26",1,"increase_rate",F(15,100)),
    ("1.8.27",1,"new_value",F(115)),
    ("1.8.28",1,"value",F(99)),
    ("1.8.30",1,"portfolio_return",F(6000*108+4000*103,100*10000)-1),
]:
    ns1,_ = execute(sec,i)
    check(f"{sec} independent {name}",ns1[name],expected,approx=True)
    if sec=="1.8.28":
        check("1.8.28 raw-result prose",f"`{ns1[name]}`" in sections[sec] or "mathematically" in sections[sec].lower(),True)
try:
    execute("1.8.7",1)
except ZeroDivisionError:
    check("1.8.7 zero divisor",True,True)
else:
    check("1.8.7 zero divisor",False,True)
ns1,_=execute("1.8.29",1)
for name,num in [("stock",60000),("bond",30000),("cash",10000)]:
    check(f"1.8.29 {name} weight",ns1[name+"_weight"],F(num,100000),approx=True)
check("1.8.29 exact-sum qualification","mathematically" in sections["1.8.29"].lower(),True)
for sec,i,j in [
    ("1.11.1",2,3),("1.11.2",1,2),("1.11.3",1,2),("1.11.3",3,4),
    ("1.11.6",1,2),("1.11.7",1,2),("1.11.7",3,4),("1.11.7",5,6),
    ("1.11.9",1,2),("1.11.11",1,2),("1.11.11",3,4),("1.11.12",1,2),
    ("1.11.13",1,2),("1.11.13",3,4),("1.11.14",1,2),("1.11.15",1,2),
    ("1.11.16",1,2),("1.11.16",3,4),("1.11.18",2,3),("1.11.24",1,2),
]:
    ns2=transcript(sec,i,j,ns2 if (sec,i)==("1.11.16",3) else None)
check("1.11.3 numeric equality scope","exact numerical equality" in sections["1.11.3"],True)
check("1.11.4 finite tolerance formula","finite" in sections["1.11.4"],True)
check("1.11.22 context precision","active decimal context" in sections["1.11.22"],True)
# Other section examples: explicit prerequisite fixtures, no replacement of source.
from datetime import date
from unittest.mock import patch
for section,i,name,expected in [
    ("1.7.9",1,"tax",F("19.99")*F(".07")),
    ("1.7.11",1,"result",F("0.3333333333")),
    ("1.7.23",1,"spread_decimal",F(125,10000)),
    ("1.9.21",1,"total_rate",F(525,10000)),
    ("1.9.28",1,"future_value",growth(F(20000),F(".04"),5)),
    ("1.9.28",1,"future_value_compact",growth(F(20000),F(".04"),5)),
]:
    context,_=execute(section,i)
    check(section+" "+name,context[name],expected,approx=True)
context,_=execute("1.7.26",1)
check("1.7.26 exact representation and maturity",(context["investment"]["face_value"],context["investment"]["maturity_date"],context["investment"]["is_callable"]),(Decimal("1000"),date(2035,6,30),False))
for i in (3,4):
    context,_=execute("1.9.29",1)
    context,_=execute("1.9.29",i,context)
    check(f"1.9.29 translation {i}",context["return_rate"], F(15,100) if i==3 else F(574),approx=True)
for i in (2,3):
    context,_=execute("1.9.15",i,{"principal":700,"rate":.07,"periods":3})
    check(f"1.9.15 translation {i}",context["future_value"],growth(F(700),F(".07"),3),approx=True)
for i in (2,3):
    context,_=execute("1.9.16",i,{"future_value":875,"rate":.07,"periods":3})
    check(f"1.9.16 translation {i}",context["present_value"],F(875)/growth(F(1),F(".07"),3),approx=True)
for v in ("NaN","Infinity","-Infinity","12.5"):
    with patch("builtins.input",return_value=v):
        _,out=execute("1.10.14",1)
    check("1.10.14 "+v,out,"Value must be finite." if v!="12.5" else "")
for section,expected in [("1.10.19","Principal: 10000\nPrincipal: $10,000.00"),("1.10.20","Future value: $11,576.25"),("1.10.21","Rate: 5.25%")]:
    _,out=execute(section,1)
    check(section+" display",out,expected)
# No execution of the explicitly unsafe eval anti-example.

# Capstone exact source, input cases and rational-derived expected outputs.
path=root/"solutions/1.13-solutions-and-reference-implementations.md"
code=[m[1] for m in re.finditer(r"^```python\n(.*?)^```",path.read_text(),re.M|re.S)][22]
assert "input(" in code and "RECONCILED" in code
print("SOURCE capstone fence index 22",hashlib.sha256(code.encode()).hexdigest())
for label, inputs, expected in [
    ("success",["1","125","4","3"],["Interest: $"+cents(F(125)*F(".04")*3),"Ending balance: $"+cents(F(125)+F(125)*F(".04")*3)]),
    ("growth",["2","750","4","4"],["Future value: $"+cents(growth(F(750),F(".04"),4))]),
    ("zero denominator",["3","0","3"],["Invalid financial input."]),
    ("invalid",["1","xyz"],["Invalid financial input."]),
    ("zero rate",["1","125","0","3"],["Interest: $0.00","Ending balance: $125.00"]),
    ("nonfinite",["1","NaN"],["Invalid financial input."]),
    ("fee tie",["5","100.04","12.5"],["Fee: $"+cents(F("100.04")*F(".125")), "Total paid: $"+cents(F("100.04")+F(cents(F("100.04")*F(".125")).replace(",","")))]),
    *[(f"reconcile {delta}",["6","100",str(Decimal("100")+Decimal(delta)),"0.01"],["Status: "+("RECONCILED" if F(delta)<=F(".01") else "RECONCILIATION EXCEPTION")]) for delta in ("0.006","0.010","0.011")],
]:
    p=subprocess.run([sys.executable,"-c",code],input="\n".join(inputs)+"\n",capture_output=True,text=True,timeout=10)
    print(f"RUN capstone {label} stdin={inputs!r} rc={p.returncode} stdout={p.stdout!r} stderr={p.stderr!r}")
    check("capstone "+label,(p.returncode,p.stderr,all(" ".join(s.split()) in " ".join(p.stdout.split()) for s in expected)),(0,"",True))
project=fences("1.12.21")[0][1]
print("SOURCE 1.12.21 full project",hashlib.sha256(project.encode()).hexdigest())
for label,inputs,expected in [
    ("simple",["1","125","4","3"],["Interest: $15.00","Ending Balance: $140.00"]),
    ("monthly",["2","750","12","1","12"],["Future Value: $"+cents(growth(F(750),F(".01"),12))]),
    ("fee tie",["5","100.04","12.5"],["Fee: $12.51","Total Paid: $112.55"]),
    ("reconciliation boundary",["6","100","100.010","0.01"],["Status: WITHIN TOLERANCE"]),
    ("reconciliation just above",["6","100","100.011","0.01"],["Status: RECONCILIATION EXCEPTION"]),
]:
    p=subprocess.run([sys.executable,"-c",project],input="\n".join(inputs)+"\n",capture_output=True,text=True,timeout=10)
    print(f"RUN project {label} stdin={inputs!r} rc={p.returncode} stdout={p.stdout!r} stderr={p.stderr!r}")
    check("project "+label,(p.returncode,p.stderr,all(" ".join(s.split()) in " ".join(p.stdout.split()) for s in expected)),(0,"",True))
print(f"{sum(rows)}/{len(rows)} predicates passed, {len(rows)-sum(rows)} failed; {len(runs)} selected listing executions + 10 capstone and 5 project subprocess cases")
sys.exit(not all(rows))
