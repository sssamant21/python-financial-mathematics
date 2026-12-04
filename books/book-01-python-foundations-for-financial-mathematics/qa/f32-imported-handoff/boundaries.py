"""Exercise the two stopping-time branches, including an absent consumer horizon."""
import json, runpy
from pathlib import Path
h = runpy.run_path(str(Path(__file__).with_name("review.py")))
ctx, fv = h["ctx"], h["env"]["fv"]
prior = ctx["prior"]
record = dict(ctx["inputs"][0], target_balance="100.00", return_scenarios=["-0.1"])
[(identity, [row])] = prior["run_identified_batch"](
    [json.dumps(record).encode()], ctx["day"], prior["source_rows"])
year, balance = json.loads(json.dumps([row["target_year"],str(row["ending_balance"])]))
assert (year, float(balance)) == (0,100)
stop = h["stop_period"](year,record)
assert stop == 0 and fv([(stop,float(balance)),(stop+1,25)],-.1,stop+1) == 115
for key in ({}, {"maximum_years":False}, {"maximum_years":0}):
    try: h["stop_period"](None,key)
    except ValueError: continue
    raise AssertionError("invalid exhausted horizon accepted")
print("Immediate target: no original deposit, next balance 115; three invalid horizons rejected")
