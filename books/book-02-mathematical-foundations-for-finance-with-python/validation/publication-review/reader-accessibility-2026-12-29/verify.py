"""Verify complete stored results and report measured checks."""

import collections
import csv
import json
from pathlib import Path

base = Path(__file__).resolve().parent


def load(name):
    return list(map(json.loads, (base / (name + ".jsonl")).read_text().splitlines()))


def rows(name):
    return list(csv.DictReader((base / (name + ".csv")).open(encoding="utf-8")))


def require(ok, label):
    if not ok:
        raise ValueError(label)


pages = rows("editorial")
require(len({p["page"] for p in pages}) == len(pages) == 602, "page coverage")
for r in pages:
    require(
        all(
            r[k] == "0"
            for k in [
                "missing_link_text",
                "skipped_heading_levels",
                "empty_headings",
                "no_th",
                "no_caption",
                "no_direct_name",
                "editorial_markers",
                "replacement_characters",
            ]
        ),
        r,
    )
    require(r["tables"] == r["explicit_scope"], r)
tables = rows("tables")
require(
    len(tables) == len(set(x["caption"] for x in tables)) == 922, "caption inventory"
)
counts = collections.Counter(r["page"] for r in tables)
print(
    len(counts),
    "table pages",
    sum(int(t["columns"]) for t in tables),
    "column headers",
    sum(int(t["body_rows"]) for t in tables),
    "body rows",
)
for w in [320, 1280]:
    group = [x for x in load("layout") if x["width"] == w]
    require(
        len(group) == 602 and {r["file"] for r in group} == {r["page"] for r in pages},
        w,
    )
    for r in group:
        require(not r["errors"] and not r["issues"], r)
    c = sum((collections.Counter(r["counts"]) for r in group), collections.Counter())
    require(c["table"] == 922 and c["math"] == 18516 and c["code"] == 2222, c)
    print(w, dict(c))
    nav = [n for n in load("navigation") if n["width"] == w]
    require(
        len(nav) == len({n["page"] for n in nav}) == 43
        and all(n["passed"] for n in nav),
        w,
    )
    print(
        w,
        len(nav),
        "navigation round trips",
        sum(n["disclosure"] for n in nav),
        "disclosure toggles",
    )
k = load("keyboard")
require(
    len(k) == len(counts) and {x["file"]: x["tables"] for x in k} == dict(counts),
    "accessible names",
)
for x in k:
    require(not x["errors"], x)
print("Arrow-key samples", dict(collections.Counter(v for x in k for v in x["tested"])))
