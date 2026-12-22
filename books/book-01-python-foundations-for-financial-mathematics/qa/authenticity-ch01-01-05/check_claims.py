"""Check exact Python listings and independent rational/wording oracles for 1.1–1.5."""
import contextlib
import hashlib
import io
import math
from fractions import Fraction as F
from pathlib import Path
import re
import sys

chapter = Path(sys.argv[1])
failed = 0
total = 0

def check(label, result, detail=""):
    global failed, total
    total += 1
    failed += not result
    print(f"{'PASS' if result else 'FAIL'} {label}: {detail}".rstrip())

def close(actual, expected):
    return math.isclose(actual, float(expected), rel_tol=1e-14, abs_tol=1e-14)

def growth(p, rate, n):
    # Independently accumulate each period using exact rational arithmetic.
    for _ in range(n):
        p += p * rate
    return p

files = [next(chapter.glob(f"1.0{i}-*.md")) for i in range(1, 6)]
docs = [f.read_text() for f in files]
runs = []
for i, (file, doc) in enumerate(zip(files, docs), 1):
    section_runs = []
    for j, match in enumerate(re.finditer(r"^\x60\x60\x60python\n(.*?)^\x60\x60\x60", doc, re.M | re.S), 1):
        source = match.group(1)
        ns = {}
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            exec(compile(source, str(file), "exec"), ns)
        result = buffer.getvalue().strip()
        check(f"1.{i} fence {j} executed",
              True, f"sha256={hashlib.sha256(source.encode()).hexdigest()} stdout={result!r}")
        section_runs.append((ns, result))
    runs.append(section_runs)

check("exact listing inventory", [len(x) for x in runs] == [1, 2, 2, 1, 5])
reference = growth(F(1000), F("0.05"), 3)
for i in (0, 1, 2, 4):
    j = 2 if i == 4 else 0
    value = runs[i][j][0]["future_value"]
    check(f"1.{i+1} exact scalar listing", close(value, reference), f"{value!r} versus {reference}")
for rate, observed in zip(("0.03", "0.05", "0.07"), runs[1][1][1].splitlines(), strict=True):
    check(f"1.2 scenario {rate}", close(float(observed), growth(F(1000), F(rate), 5)), observed)
for rate, n in ((F(0), 0), (F("-0.1"), 3), (F("0.05"), 5)):
    value = runs[2][1][0]["future_value"](1000, float(rate), n)
    check(f"1.3 reusable function rate={rate}, n={n}", close(value, growth(F(1000), rate, n)), repr(value))
# Independently compute end-value of a 10,000-unit portfolio, then divide by its initial value.
end_value = sum(growth(F(p), F(r), 1) for p, r in ((4000,"0.05"),(3500,"0.02"),(2500,"-0.01")))
portfolio = (end_value - 10000) / 10000
check("1.4 portfolio exact source", close(runs[3][0][0]["portfolio_return"], portfolio), str(portfolio))
check("1.5 NumPy sum exact source", runs[4][3][1].splitlines()[-1] == "370.0")
check("1.5 interpreter and imports", runs[4][0][1] == sys.executable == runs[4][4][1] and all(
    name in runs[4][1][1] for name in ("Python:", "NumPy:", "pandas:", "Matplotlib:")))
transcript = re.search(r"Expected output(?:[^\n]*)?:\s*\n\s*\x60\x60\x60text\n([^\n]+)", docs[4])
check("1.5 literal transcript", transcript is not None and transcript[1] == runs[4][2][1],
      f"manuscript={transcript[1] if transcript else None}, actual={runs[4][2][1]}")
# Independent prose example oracles. These are supplemental arithmetic, not source execution.
for label, value, expected in (
    ("single period", growth(F(1000), F(".05"), 1), F(1050)),
    ("3 periods", reference, F("1157.625")),
    ("discounted 10000", F(10000)/growth(F(1),F(".06"),5), F("7472.58")),
    ("simple 10 years", F(1000)+10*F(50), F(1500)),
    ("compound 10 years", growth(F(1000),F(".05"),10), F("1628.89")),
    ("five years 4%", growth(F(5000),F(".04"),5), F("6083.26")),
    ("holding return", (F(108)-100)/100, F(".08")),
):
    check(f"1.1 prose {label}", abs(value-expected) <= F("0.005"), f"exact={value}, stated={expected}")
# Geometric-series annuity and coupon sum, separately derived from time-dated cash flows.
r = F(1, 20)
payments = sum(F(100)/growth(F(1),r,t) for t in (1,2,3))
check("1.1 annuity geometric sum", payments == 100*(1-(1+r)**-3)/r, str(payments))
check("1.1 zero-rate annuity", sum(F(100) for _ in range(3)) == 300)
check("1.1 par bond", sum(F(50)/growth(F(1),r,t) for t in (1,2,3)) + F(1000)/growth(F(1),r,3) == 1000)
mean = F(1,4)*0 + F(3,4)*4
check("1.1 discrete mean/variance", mean == 3 and F(1,4)*(0-mean)**2+F(3,4)*(4-mean)**2 == 3)
check("1.1 call payoff cases", [max(s-100,0) for s in (90,100,114)] == [0,0,14])
print(f"{total-failed}/{total} predicates passed; {failed} failed")
sys.exit(bool(failed))
