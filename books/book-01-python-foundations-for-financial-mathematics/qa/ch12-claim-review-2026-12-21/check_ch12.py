"""Run: python check_ch12.py PATH_TO_BOOK_1
Execute exact complete native listings and selected independent numerical oracles.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from datetime import date
import hashlib, math, re, subprocess, sys, tempfile, types
from collections import Counter

chapter = Path(sys.argv[1]) / "chapter-12"
files = sorted(chapter.glob("12.*.md"))
assert len(files) == 17
mods, docs, native = {}, {}, Counter()
failures = []
for idx, path in enumerate(files, 1):
    doc = docs[idx] = path.read_text()
    blocks = re.findall(r"(?m)^\x60{3}python\s*\n(.*?)^\x60{3}\s*$", doc, re.S|re.M)
    listing, = [b for b in blocks if "unittest.TestCase" in b and "unittest.main(" in b]
    mod = types.ModuleType(f"chapter12_{idx}")
    sys.modules[mod.__name__] = mod
    exec(compile(listing, str(path), "exec"), mod.__dict__)
    mods[idx] = mod
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "listing.py"
        script.write_text(listing)
        result = subprocess.run([sys.executable, str(script)], cwd=tmp, text=True, capture_output=True, timeout=60)
    output = result.stdout + result.stderr
    match = re.search(r"Ran (\d+) tests?", output)
    if result.returncode or not match or not re.search(r"(?m)^OK$", output):
        failures.append(f"native {idx:02}")
        print(output)
    else:
        native[idx] = int(match[1])
    print(f"12.{idx:02}: listing SHA256={hashlib.sha256(listing.encode()).hexdigest()} native={native[idx]}")

def m(n): return mods[n]
def close(name, actual, expected, tol=1e-10):
    good = math.isclose(actual, float(expected), rel_tol=tol, abs_tol=tol)
    print(f"{'PASS' if good else 'FAIL'} {name} actual={actual!r} expected={float(expected)!r}")
    if not good: failures.append(name)
def check(name, condition):
    print(f"{'PASS' if condition else 'FAIL'} {name}")
    if not condition: failures.append(name)
def p(face, coupon, n, freq, y):
    # Independent cash-flow ledger accumulated backward one payment at a time.
    v=F(face)
    c=F(face)*F(coupon)/freq
    for _ in range(n):
        v=(v+c)/(1+F(y)/freq)
    return v

base=p(1200,F(7,100),4,2,F(5,100))
bump=p(1200,F(7,100),4,2,F(53,1000))
close("12.01 off-par price",m(1).price(1200,.07,2,.05,2),base)
rows=m(2).schedule(1200,.07,2,2)
check("12.02 schedule ledger",len(rows)==4 and [row["cash_flow"] for row in rows]==[42,42,42,1242])
close("12.02 cash-flow price",m(2).price(rows,.05,2),base)
close("12.03 annuity price",m(3).annuity_price(1200,.07,2,.05,2),base)
close("12.04 negative nominal zero yield",m(4).price(1200,-.02,2,2),F(1200)/F(99,100)**4)
close("12.05 negative-yield coupon PV",m(5).annuity_price(1200,.07,4,-.02,2),p(1200,F(7,100),4,2,F(-2,100)))
close("12.06 known-price YTM inversion",m(6).ytm(1200,.07,4,float(base),2),F(5,100))
close("12.06 negative zero-coupon YTM",m(6).ytm(1200,0,4,float(F(1200)/F(99,100)**4),2),F(-2,100))
# Numerical first/second derivatives of independently accumulated exact prices.
h=F(1,10**6); y=F(5,100)
up=p(1200,F(7,100),4,2,y+h); down=p(1200,F(7,100),4,2,y-h)
slope=(up-down)/(2*h); curve=(up+down-2*base)/h**2
metrics=m(7).metrics(1200,.07,4,.05,2)
close("12.07 derivative versus exact-price central difference",metrics["first_derivative"],slope,1e-8)
close("12.07 curvature versus exact-price central difference",metrics["second_derivative"],curve,1e-8)
ai=m(8).accrued(1000,.06,2,date(2026,1,1),date(2026,7,1),date(2026,4,1))
close("12.08 actual-days classroom accrual",ai,F(2700,181))
close("12.08 full settlement price",m(8).dirty(1020,ai),F(1020)+F(2700,181))
zero=m(9).analytics(1200,0,4,.05,2)
close("12.09 single-payment Macaulay time",zero["macaulay_duration"],2)
check("12.09 zero intermediate PV weights",zero["weights"]==[0,0,0,1])
close("12.09 general Macaulay via slope",m(9).analytics(1200,.07,4,.05,2)["macaulay_duration"],-slope/base*F(41,40),1e-8)
close("12.10 DV01 via numerical slope",m(10).bond(1200,.07,4,.05,2)["dv01"],-slope/10000,1e-8)
close("12.10 exact yield shock",m(10).shock(1200,.07,4,.05,.003,2)[0],bump-base)
close("12.11 curvature ratio",m(11).analytics(1200,.07,4,.05,2)["convexity"],curve/base,1e-8)
s=m(11).scenario(1200,.07,4,.05,.003,2)
close("12.11 exact percentage shock",s["exact_pct"],(bump-base)/base)
check("12.11 convexity improves local estimate",abs(s["exact_pct"]-s["duration_convexity_pct"]) < abs(s["exact_pct"]-s["duration_pct"]))
pos=[(1200,.07,4,.05,2),(800,0,3,.04,1)]
portfolio_delta=bump-base+p(800,0,3,1,F(43,1000))-p(800,0,3,1,F(4,100))
close("12.12 portfolio exact common YTM shock",m(12).portfolio(pos,30)["exact"],portfolio_delta)
nodes=[(1,.03),(2,.035),(3,.04)]
close("12.13 forward via growth ratios",m(13).forward(nodes,1,2),F(1035,1000)**2/F(103,100)-1)
close("12.13 two-year discount",m(13).discount_factor(nodes,2),F(1000,1035)**2)
close("12.14 negative-rate discount",m(14).df_from_spot(-.01,2),F(100,99)**2)
close("12.14 spot PV dissimilar nodes",m(14).pv([(1,30),(2,1030)],{1:.04,2:.05}),F(30)/F(104,100)+F(1030)/F(105,100)**2)
with localcontext() as ctx:
    ctx.prec=65
    close("12.15 continuous forward",m(15).forward_from_spots(.03,.04,1,3,"continuous"),F(9,200))
    expected=((D("1.04")**3/D("1.03"))**(D(1)/2))-1
    close("12.15 multi-year effective forward",m(15).forward_from_spots(.03,.04,1,3),expected)
    close("12.15 reconstruct end discount",m(15).forward_df(1/1.03,float(expected),1,3),F(100,104)**3)
    # Distinguish nominal annual and annual-effective conventions.
    b=m(16).Bond(1200,.07,4,2)
    r=F(41,40)**2-1
    close("12.16 flat/spot convention equivalence",m(16).spot_price(b,{.5:float(r),1:float(r),1.5:float(r),2:float(r)}),base)
    close("12.16 YTM inversion",m(16).solve_ytm(b,float(base)),y)
    close("12.16 scenario",m(16).scenario(b,.05,30)["exact"],bump-base)
    close("12.17 aggregate exact P&L",m(17).portfolio_shock(pos,30)[0],portfolio_delta)
    close("12.17 spot valuation worked answer",m(17).spot_pv([(1,30),(2,1030)],{1:.04,2:.05}),F(30)/F(104,100)+F(1030)/F(105,100)**2)
# Supplemental examples: mathematical teaching contrasts, not native methods.
check("supplemental par vs spot discount factor", (100-F(4)/F(103,100))/104 != 1/F(104,100)**2)
check("supplemental day-count contrast",F(2700,181)!=F(30)*F(90,180))
check("supplemental YTM reinvestment contrast",F(1100+100,1000)!=F(11,10)**2)
# Wording predicates only; external passages are checked separately in evidence.
check("12.06 realized terminal wealth explanation","$1,210" in docs[6] and "$1,200" in docs[6])
check("12.08 alternative market day-count example","Rule 11620" in docs[8] and "$15.00" in docs[8])
check("12.09 zero-valued interim weights","zero cash flows have zero weight" in docs[9])
check("12.13 CMT input basis","constant maturity Treasury (CMT)" in docs[13] and "do not insert CMT" in docs[13])
check("12.14 quote conversion limitation","does not turn a par yield into a spot rate" in docs[14])
check("12.15 term-premium source","Federal Reserve’s three-factor" in docs[15])
check("12.17 signed DV01 convention","negative of the first-order P&L" in docs[17])
print(f"Native suites={len(native)} methods={sum(native.values())}; failures={failures}")
sys.exit(bool(failures))
