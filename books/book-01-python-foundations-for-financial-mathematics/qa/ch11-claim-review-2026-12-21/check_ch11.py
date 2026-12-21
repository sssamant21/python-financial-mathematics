"""Chapter 11 exact listing runs and separately derived finite-cash-flow oracles.
Usage: python check_ch11.py BOOK_DIRECTORY
No external files beyond the chapter, no network; Python 3 standard library.
"""
from decimal import Decimal as D, ROUND_HALF_UP, getcontext
from pathlib import Path
import math, re, subprocess, sys, tempfile

getcontext().prec = 90
root = Path(sys.argv[1])
files = sorted((root / "chapter-11").glob("11.*.md"))
assert len(files) == 14
ns = {}
native = methods = snippets = 0
with tempfile.TemporaryDirectory() as td:
    for p in files:
        idx = int(p.name[3:5])
        blocks = re.findall(r"(?m)^\x60{3}python[^\n]*\n(.*?)^\x60{3}\s*$", p.read_text(), re.S | re.M)
        suites = [b for b in blocks if "unittest.main" in b]
        assert len(suites) == 1, p
        for i, b in enumerate(blocks):
            target = Path(td) / f"s{idx}_{i}.py"
            target.write_text(b)
            compile(b, str(target), "exec")
            out = subprocess.run([sys.executable, str(target)], capture_output=True, text=True, timeout=90)
            print(p.name, "block", i, "exit", out.returncode, flush=True)
            print(out.stdout + out.stderr, end="", flush=True)
            assert out.returncode == 0
            if b in suites:
                n = int(re.search(r"Ran (\d+) tests?", out.stderr).group(1))
                assert n == 12 and re.search(r"(?m)^OK$", out.stderr)
                native += 1
                methods += n
                scope = {"__name__": "qa_source"}
                exec(compile(b, str(target), "exec"), scope)
                ns[idx] = scope
            else:
                snippets += 1

def dec(x):
    return D(str(x))

def pv_unit(rate, n):
    # Sum the individual payment discount factors; no annuity closed form.
    factor = D(1)
    total = D(0)
    for _ in range(n):
        factor /= 1 + rate
        total += factor
    return total

def pmt(l, r, n):
    return dec(l) / pv_unit(dec(r), n)

def ledger(l, r, n, extra=0, start=1, once=False):
    b, r, extra = map(dec, (l, r, extra))
    a = pmt(l, r, n)
    rows = []
    for k in range(1, n + 1):
        interest = b * r
        due = b + interest
        scheduled = min(a, due)
        additional = min(extra, due - scheduled) if k >= start and (not once or k == start) else D(0)
        paid = scheduled + additional
        closing = due - paid
        # The 90-digit oracle's residual is numerical dust, not a cent policy.
        if abs(closing) < D("1e-70"):
            closing = D(0)
        rows.append(dict(period=k, opening=b, interest=interest, scheduled=scheduled,
                         extra=additional, payment=paid, principal=paid-interest, closing=closing))
        b = closing
        if not b:
            break
    return rows

def cents(x):
    return x.quantize(D(".01"), rounding=ROUND_HALF_UP)

def cent_ledger(l, r, n):
    b, r = cents(dec(l)), dec(r)
    a = cents(pmt(b, r, n))
    rows = []
    for k in range(1, n+1):
        interest = cents(b*r)
        due = b + interest
        paid = due if k == n else min(a, due)
        principal = paid-interest
        assert principal >= 0
        rows.append(dict(opening=b, interest=interest, payment=paid, principal=principal, closing=b-principal))
        b -= principal
    return rows

checks = 0
def test(label, actual, expected, exact=False):
    global checks
    checks += 1
    ok = actual == expected if exact else math.isclose(float(actual), float(expected), rel_tol=2e-12, abs_tol=2e-10)
    assert ok, (label, actual, expected)
    print("PASS", label, actual, "expected", expected, flush=True)

def rows_test(label, actual, expected, keys, exact=False):
    global checks
    assert len(actual) == len(expected), (label,len(actual),len(expected))
    for i, (a, e) in enumerate(zip(actual, expected), 1):
        for ak, ek in keys:
            ok = a[ak] == e[ek] if exact else math.isclose(float(a[ak]),float(e[ek]),rel_tol=2e-12,abs_tol=2e-10)
            assert ok, (label, i, ak, a[ak], e[ek])
    checks += 1
    print("PASS", label, len(actual), "rows x", len(keys), "fields", flush=True)

base = ledger(10000,.005,24)
a = pmt(10000,.005,24)
mort = ledger(240000,.005,360)
acc = ledger(240000,.005,360,200)
interest = lambda rs: sum(x["interest"] for x in rs)
test("11.1 payment",ns[1]["payment"](10000,.005,24),a)
test("11.1 balance after 12",ns[1]["balance"](10000,.005,24,12),base[11]["closing"])
f = ns[1]["first_period"](10000,.005,24)
rows_test("11.1 first-period components",[f],base[:1],[("interest","interest"),("principal","principal"),("balance","closing")])
test("11.2 mortgage",ns[2]["payment"](250000,.005,360),pmt(250000,.005,360))
test("11.2 inverse principal",ns[2]["principal_from_payment"](float(a),.005,24),10000)
test("11.2 total interest",ns[2]["interest_total"](10000,.005,24),interest(base))
test("11.2 effective monthly",ns[2]["monthly_rate_from_annual_effective"](.12),D("1.12")**(D(1)/12)-1)
test("11.2 nominal monthly",ns[2]["monthly_rate_from_nominal_apr"](.12),D(".01"))
rows_test("11.3 schedule",ns[3]["schedule"](10000,.005,24),base,list(enumerate(("period","payment","interest","principal","closing"))))
test("11.3 lifetime interest",ns[3]["total_interest"](10000,.005,24),interest(base))
test("11.4 PV of payments",ns[4]["present_value_of_payments"](float(a),.005,24),10000)
test("11.4 balloon regular installment",ns[4]["payment_with_balloon"](10000,.005,24,2000),(D(10000)-D(2000)/D("1.005")**24)/pv_unit(D(".005"),24))
rows_test("11.5 component schedule",ns[5]["amortization"](10000,.005,24),base,[(k,k) for k in ("period","payment","interest","principal")]+[("balance","closing")])
test("11.5 total principal",ns[5]["summary"](10000,.005,24)["principal"],10000)
for k in (1,12,23):
    for fn in ("prospective_balance","retrospective_balance"):
        test(f"11.6 {fn} {k}",ns[6][fn](10000,.005,24,k),base[k-1]["closing"])
test("11.6 extra adjustment",ns[6]["balance_after_extra"](10000,.005,24,12,400),base[11]["closing"]-400)
keys=[(k,k) for k in ("opening","payment","interest","principal","closing")]
rows_test("11.7 exact model",ns[7]["exact_schedule"](10000,.005,24),base,keys)
for l,r,n in ((10000,.005,24),(1.005,0,3),(0.02,0,4)):
    exp=cent_ledger(l,r,n)
    rows_test(f"11.7 cent model {l,r,n}",ns[7]["rounded_schedule"](l,r,n),exp,keys,True)
    rows_test(f"11.12 cent model {l,r,n}",ns[12]["cents_schedule"](l,r,n),exp,keys,True)
test("11.8 principal with fees",ns[8]["loan_from_purchase"](300000,60000,2000),242000)
test("11.8 LTV",ns[8]["loan_to_value"](240000,300000),D(".8"))
test("11.8 payment",ns[8]["mortgage_payment"](240000,.06,30),mort[0]["payment"])
test("11.8 housing cost",ns[8]["monthly_housing_cost"](float(mort[0]["payment"]),3600,1200),mort[0]["payment"]+400)
for start in (1,7):
    e=ledger(10000,.005,24,100,start)
    rows_test(f"11.9 prepayment from {start}",ns[9]["simulate"](10000,.005,24,100,start),e,[(k,k) for k in ("period","opening","interest","scheduled","extra","payment","closing")])
    test(f"11.9 interest from {start}",ns[9]["metrics"](10000,.005,24,100,start)["interest"],interest(e))
old,new=pmt(200000,.005,240),pmt(200000,.00375,240)
for finance in (False,True):
    new_principal=203000 if finance else 200000
    np=pmt(new_principal,.00375,240)
    result=ns[10]["refinancing"](200000,.005,240,.00375,240,3000,finance)
    test(f"11.10 new payment financed={finance}",result["new_payment"],np)
    test(f"11.10 savings financed={finance}",result["monthly_savings"],old-np)
    test(f"11.10 break-even financed={finance}",result["break_even_periods"],0 if finance else math.ceil(D(3000)/(old-np)),True)
    r=.00375
    for h in (0,60,240):
        led=ledger(new_principal,r,240)
        d=D(".0025")
        remaining=dec(new_principal) if h==0 else led[h-1]["closing"]
        pv= D(0 if finance else 3000)+sum(row["payment"]/(1+d)**k for k,row in enumerate(led[:h],1))+remaining/(1+d)**h
        test(f"11.10 PV financed={finance}, H={h}",ns[10]["discounted_cost"](new_principal,r,240,h,.0025,0 if finance else 3000),pv)
# Independent IRR via monotone PV residual bisection on explicit cash flows.
lo,hi=D(0),D(1)
for _ in range(180):
    mid=(lo+hi)/2
    if a*pv_unit(mid,24)>9800:
        lo=mid
    else:
        hi=mid
q=(lo+hi)/2
for i in (11,14):
    test(f"11.{i} fee IRR",ns[i]["periodic_irr"](10000,.005,24,200),q)
    nominal, effective=ns[i]["annual_rates"](float(q))
    test(f"11.{i} nominal rate",nominal,q*12)
    test(f"11.{i} effective annual",effective,(1+q)**12-1)
test("11.12 tiny-rate payment",ns[12]["stable_payment"](10000,1e-12,360),pmt(10000,1e-12,360))
for extra, exp in ((0,mort),(200,acc)):
    ran=ns[13]["schedule"](240000,.005,360,extra)
    rows_test(f"11.13 capstone extra={extra}",ran,exp,[(k,k) for k in ("period","opening","payment","interest","principal","closing","extra","scheduled")])
    test(f"11.13 interest extra={extra}",ns[13]["summary"](ran)["total_interest"],interest(exp))
    test(f"11.13 audit extra={extra}",ns[13]["audit"](ran,240000),True,True)
    rs=ns[14]["schedule"](240000,.005,360,extra)
    rows_test(f"11.14 case extra={extra}",rs,exp,list(enumerate(("period","opening","interest","payment","principal","closing"))))
    test(f"11.14 reconciles extra={extra}",ns[14]["reconciles"](rs,240000),True,True)
test("11.13 intermediate balance",ns[13]["remaining_balance"](240000,.005,360,60),mort[59]["closing"])
ref=ns[13]["refinance"](200000,.005,240,.00375,240,3000)
test("11.13 break-even",ref["simple_break_even"],math.ceil(D(3000)/(old-new)),True)
test("11.13 monthly savings",ref["monthly_saving"],old-new)
# Printed selected results enable comparison against prose tables, independently of source.
print("ORACLE 10000 loan",cents(a),[(cents(r["interest"]),cents(r["principal"]),cents(r["closing"])) for r in base[:3]],"balance after 12",cents(base[11]["closing"]))
print("ORACLE mortgage",cents(mort[0]["payment"]),cents(interest(mort)),len(mort),"accelerated",cents(interest(acc)),len(acc),"savings",cents(interest(mort)-interest(acc)))
print("ORACLE refinance",cents(old),cents(new),cents(old-new),math.ceil(D(3000)/(old-new)))
print("ORACLE single prepayment savings early/late",cents(interest(base)-interest(ledger(10000,.005,24,500,2,True))),cents(interest(base)-interest(ledger(10000,.005,24,500,20,True))))
print("NATIVE",native,"suites",methods,"methods",snippets,"standalone snippets; SOURCE-ORACLE",checks,"grouped comparisons")
