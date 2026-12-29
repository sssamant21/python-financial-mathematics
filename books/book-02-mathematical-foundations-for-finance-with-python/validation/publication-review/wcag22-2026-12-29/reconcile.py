"""Check recorded coverage independently of the scan execution."""

import collections
import csv
import json
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
site = Path(sys.argv[1])
expected = {p.relative_to(site).as_posix() for p in site.rglob("*.html")}


def check(value, label):
    if not value:
        raise ValueError(label)


def results(name, n):
    rows = list(map(json.loads, (here / (name + ".jsonl")).read_text().splitlines()))
    check(
        len(rows) == len({r["page"] for r in rows}) == n
        and all(r["page"] in expected for r in rows),
        name,
    )
    return rows


check(len(expected) == 602, "site inventory")
axe = results("axe", 602)
incomplete = {r["page"] for r in axe if r["incomplete"]}
print(
    "Axe violations",
    sum(len(r["violations"]) for r in axe),
    "pages requiring judgment",
    len(incomplete),
)
check(not any(r["violations"] for r in axe), "review axe results")
check(
    all(x[0] == "color-contrast" for r in axe for x in r["incomplete"]),
    "review incomplete rules",
)
contrast = results("contrast", 602)
print(
    "Colored text elements",
    sum(r["checked"] for r in contrast),
    "skipped",
    sum(r["skip"] for r in contrast),
    "minimum",
    min(r["minimum"] for r in contrast),
)
check(all(r["minimum"] >= 4.5 for r in contrast), "review computed colors")
controls = results("controls", 50)
check(sum(r["boxes"] for r in controls) == 73, "checkbox inventory")
check(
    all(not (r["issues"] or r["overflow"] or r["clipped"]) for r in controls),
    "review control results",
)
check(
    not any(r["pageOverflow"] or r["clip"] for r in results("resize", 44)),
    "review resize results",
)
titles = list(map(json.loads, (here / "title-checks.jsonl").read_text().splitlines()))
check(
    {(x["file"], x["width"]) for x in titles}
    == {(f, w) for f in ("README.html", "MASTER-TOC.html") for w in (320, 1280)}
    and all(not (x["errors"] or x["issues"]) for x in titles),
    "title correction",
)
matrix = list(csv.DictReader((here / "wcag22.csv").open()))
check(len(matrix) == len({r["criterion"] for r in matrix}) == 55, "matrix")
print(
    "Criterion dispositions",
    dict(collections.Counter(x["disposition"] for x in matrix)),
)
