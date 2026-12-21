"""Run against a checkout: python check_ch13.py PATH_TO_BOOK_1.
Extract the longest complete unittest listing from each numbered section.
Independent rational / Decimal and closed-form oracles; no network access.
"""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from datetime import date
import hashlib, math, re, subprocess, sys, tempfile, types
from collections import Counter

chapter = Path(sys.argv[1]) / "chapter-13"
files = sorted(chapter.glob("13.*.md"))
assert len(files) == 15
modules, docs, methods = {}, {}, Counter()
failures = []
for idx, path in enumerate(files, 1):
    doc = docs[idx] = path.read_text()
    blocks = re.findall(r"(?m)^\x60{3}python\s*\n(.*?)^\x60{3}\s*$", doc, re.S|re.M)
    listing, = [b for b in blocks if "unittest.TestCase" in b and "unittest.main(" in b]
    mod = types.ModuleType(f"chapter13_{idx}")
    sys.modules[mod.__name__] = mod
    exec(compile(listing, str(path), "exec"), mod.__dict__)
    modules[idx] = mod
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
        methods[idx] = int(match[1])
    print(f"13.{idx:02}: listing SHA256={hashlib.sha256(listing.encode()).hexdigest()} native={methods[idx]}")
def close(name, actual, expected, tol=1e-12):
    good = math.isclose(actual, float(expected), rel_tol=tol, abs_tol=tol)
    print(f"{'PASS' if good else 'FAIL'} {name} actual={actual!r} expected={float(expected)!r}")
    if not good:
        failures.append(name)
def check(name, condition):
    print(f"{'PASS' if condition else 'FAIL'} {name}")
    if not condition: failures.append(name)
def m(n): return modules[n]

with localcontext() as ctx:
    ctx.prec = 65
    close("13.01 real return purchasing-power ratio", m(1).real_return(.12,.04), F(112,104)-1)
    close("13.02 FX wealth ratio", m(2).fx_converted_return(.25,-.20), F(125,100)*F(80,100)-1)
    close("13.03 factor chain", m(3).linked_factor([.25,-.20,.10]), F(110,100))
    close("13.04 telescoped log returns", m(4).sum_log_returns([.25,-.20,.10]), D("1.1").ln())
    close("13.05 compounded endpoint", m(5).cumulative_return([.25,-.20,.10]), F(1,10))
    close("13.06 90-day equivalent", m(6).annualize_dates(.02,date(2025,1,1),date(2025,4,1)), D("1.02")**(D(365)/90)-1)
    close("13.06 six-month teaching example", m(6).annualize_cumulative(.05,.5), F(41,400))
    close("13.06 inverse annualization", m(6).deannualize(.1025,.5), F(1,20))
    close("13.07 cash distribution and costs", m(7).holding_period_total_return(100,95,8,1), F(2,100))
    close("13.08 geometric mean", m(8).geometric_mean([.25,-.20,.10]), D("1.1")**(D(1)/3)-1)
    events=[(120,30),(135,-15),(144,0)]
    twr=F(120,100)*F(135,150)*F(144,120)-1
    close("13.09 exact TWR withdrawal and contribution", m(9).exact_twr(100,events), twr)
    close("13.09 Modified Dietz weighted denominator", m(9).modified_dietz(100,144,[(30,.75),(-15,.25)]), F(29,1)/F(475,4))
    dates=[(date(2025,1,1),-100),(date(2025,7,2),110)]
    # 182 elapsed days; closed-form annual-effective root and holding-period rate.
    xirr = m(10).xirr_bisection(dates)
    close("13.10 short-horizon XIRR",xirr,D("1.1")**(D(365)/182)-1,1e-10)
    close("13.10 holding-period rate conversion",(1+xirr)**(182/365)-1,F(1,10),1e-10)
    close("13.11 sample dispersion",m(11).sample_volatility([.03,-.01,.02]),(D(13)/D(30000)).sqrt())
    close("13.12 worst peak-to-trough",m(12).max_drawdown([100,120,108,90,125]),F(-1,4))
    close("13.13 constant-rate Sharpe",m(13).sharpe_ratio([.03,-.01,.02],.01), (D(1)/300)/(D(13)/30000).sqrt())
    close("13.13 Sortino all observations",m(13).downside_deviation([.03,-.01,.02]),D(1).sqrt()/D(30000).sqrt())
    # Independent additive three-period example: covariance terms vanish under
    # an equally weighted Cartesian product of a skewed two-point distribution.
    increments = [F(-1,100)]*2+[F(2,100)]
    outcomes = [a+b for a in increments for b in increments]
    check("13.13 nonnormal additive variance scaling", sum(x*x for x in outcomes)/len(outcomes)==2*sum(x*x for x in increments)/len(increments))
    close("13.14 project TWR shared convention",m(14).twr(100,events),twr)
    close("13.15 answer TWR shared convention",m(15).twr(100,events),twr)
    close("13.15 periodic IRR closed-form root",m(15).irr([-100,-50,144]),(D(60100).sqrt()-50)/200-1,1e-10)

# Distinct editorial acceptance predicates; verify specific scope wording,
# not automated fact-checking. Source passages were reviewed separately.
check("13.01 annualization reporting boundary", "Provision 2.A.12" in docs[1] and "shorter than one year" in docs[1])
check("13.03 fee basis boundary", "transaction costs" in docs[3].split("## 2.")[0] and "management fees" in docs[3].split("## 2.")[0])
check("13.06 short-period GIPS distinction", "Provision 2.A.12" in docs[6] and "hypothetical" in docs[6])
check("13.10 short-period XIRR distinction", "Provision 2.A.12" in docs[10] and "(1+r)^T−1" in docs[10])
check("13.13 scaling distinction", "Nonnormality alone" in docs[13])
check("13.15 formula sheet reporting caution", "Provision 2.A.12" in docs[15])
print(f"Native suites={len(methods)} methods={sum(methods.values())}; failures={failures}")
sys.exit(bool(failures))
