"""Reconcile saved evidence offline, without executing book code."""

import csv
import json
from pathlib import Path

d = Path(__file__).resolve().parent


def rows(name):
    with (d / name).open(newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def require(test, label):
    if not test:
        raise ValueError(label)


a = rows("jobs.csv")
require(
    len(a) == len({(r["group"], r["job"]) for r in a}) == 73
    and all(r["final_exit"] == "0" for r in a),
    "Book 1",
)
c = rows("regression_by_chapter.csv")
for key, n in dict(
    entries=330, python_blocks=1192, suite_executions=3049, benchmarks=7038
).items():
    require(sum(int(x[key]) for x in c) == n, key)
b = rows("replay.csv")
require(
    len(b) == len({r["path"] for r in b}) == 658
    and all(r["passed"] == "True" and r["exit"] == r["expected"] for r in b),
    "Book 2",
)
require(
    [r["path"] for r in b if r["exit"] != "0"] == ["chapter-01/code/section_1_14.py"],
    "deliberate error demo",
)
types = json.loads((d / "types.json").read_text())["types"]
require(
    len(types) == 21
    and sum(t["files"] for t in types) == 411
    and all(t["exit"] == 0 for t in types),
    "strict checks",
)
s = rows("sections.csv")
require(
    len(s) == len({r["script"] for r in s}) == 215 and all(r["exit"] == "0" for r in s),
    "numbered scripts",
)
require({r["script"] for r in s} <= {r["path"] for r in b}, "script coverage")
sample = rows("sample.csv")
require(
    len(sample) == 23
    and all(r["exit"] == "0" for r in sample)
    and sum(int(r["tests"]) for r in sample) == 271,
    "sample",
)
e = rows("editorial.csv")
require(
    len({r["page"] for r in e}) == 602 and sum(int(r["tables"]) for r in e) == 922,
    "HTML",
)


def records(name):
    return {x["page"]: x for x in map(json.loads, (d / name).read_text().splitlines())}


axe, colors = records("access.jsonl"), records("colors.jsonl")
require(
    axe.keys() == colors.keys()
    and len(axe) == 44
    and not any(x["violations"] for x in axe.values()),
    "access sample",
)
print(
    "Contrast review flags", sum("color-contrast" in x["review"] for x in axe.values())
)
print(
    "Text elements",
    sum(x["checked"] for x in colors.values()),
    "minimum ratio",
    min(v for x in colors.values() for v in x["pairs"].values()),
)
print("Regression counts reconciled")
