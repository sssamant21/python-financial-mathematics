"""From Book 1 with Python 3.12 and mpmath. Run only on reviewed manuscript code."""
import contextlib, csv, io, math, runpy, shutil, subprocess, sys, tempfile
from decimal import localcontext, Inexact, Rounded, ROUND_UP
from fractions import Fraction as F
from pathlib import Path
import audit
from input_boundary import read_schedule, read_scenarios, MAX_BYTES

if not __debug__:
    raise RuntimeError("Assertions required")
q = audit.q
rows = {r["section"]: r for r in csv.DictReader((q/"sections.csv").open())}
for key in ("2.12","17.8","18.11","18.12","20.8","21.6"):
    row = rows[key]
    assert audit.blob(Path(row["path"])) == row["blob"]
    print(key,row["blob"],flush=True)

# input_checks writes a phase-specific partial tracker. Keep it off the live ledger.
with tempfile.TemporaryDirectory() as tmp:
    try:
        audit.q = Path(tmp)
        for name in ("sections.csv","foundation_checks.csv","testing_checks.csv"):
            shutil.copy(q/name,tmp)
        with contextlib.redirect_stdout(io.StringIO()):
            ctx = runpy.run_path(str(q/"input_checks.py"))
        assert ctx["counts"] == {"2.12":46,"20.8":26}
    finally:
        audit.q = q
print("F32/F209 adapter cases",dict(ctx["counts"]),flush=True)
for folder, script in [
    ("f165-f185-model-boundaries-2026-12-21","check_source"),
    ("f165-f185-model-boundaries-2026-12-21","check_handoff"),
    ("f209-ordered-handoff-2026-12-21","check_handoff"),
]:
    subprocess.run([sys.executable,str(q.parent/folder/(script+".py"))],check=True)

cap = {"__name__":"capstone"}
exec(next(b for b in audit.code(21,6) if "def net_present_value(" in b),cap)
def both(raw, expected):
    flows, rate = read_schedule(io.BytesIO(raw))
    values = ctx["npv"](iter(flows),rate), cap["net_present_value"](tuple(flows),rate)
    assert all(math.isclose(x,float(expected),abs_tol=1e-10,rel_tol=1e-13) for x in values),values
    return values

# Liquidate after the last deposit. The same growth and discount rate imply zero NPV.
for rate in ("-0.25","0","0.05","0.25"):
    for years in (1,2,5,10):
        header = f"USD 100 USD 7 USD 1000000 {years}\nannual-fraction {rate}"
        with localcontext() as c:
            c.prec=3
            c.rounding=ROUND_UP
            c.traps[Inexact]=c.traps[Rounded]=True
            c.clear_flags()
            data=read_scenarios(io.BytesIO(header.encode()))
            run=ctx["project"](data._asdict())
            assert not any(c.flags.values())
        final=run["results"][0]
        g=1+F(rate)
        oracle=100*g**years+7*sum(g**i for i in range(years))
        assert final["target_year"] is None and F(final["ending_balance"])==oracle
        schedule=f"annual-fraction {rate}\n0 USD -100\n"
        schedule+=''.join(f"{t} USD -7\n" for t in range(1,years))
        schedule+=f"{years} USD {final['ending_balance']-7:f}"
        print("PASS liquidation",rate,years,both(schedule.encode(),0))

maximum=b"USD 1 USD 1 USD 101 100\n"+b"annual-fraction 0\n"*1000
run=ctx["project"](read_scenarios(io.BytesIO(maximum))._asdict())
assert len(run["results"])==1000 and all(x["target_year"]==100 for x in run["results"])
schedule=b"annual-fraction 0\n"+b"".join(f"{t} USD 1\n".encode() for t in range(1000))
assert both(schedule,1000)==(1000,1000)
for reader,raw in [(read_scenarios,maximum+b"annual-fraction 0"),
                   (read_schedule,schedule+b"1000 USD 1"),
                   (read_schedule,schedule.replace(b"99 USD 1\n100 USD",b"100 USD 1\n99 USD",1)),
                   (read_scenarios,b"x"*(MAX_BYTES+1))]:
    try:
        reader(io.BytesIO(raw))
    except ValueError:
        continue
    raise AssertionError("invalid handoff accepted")
print("PASS two maxima and four rejection checks")
