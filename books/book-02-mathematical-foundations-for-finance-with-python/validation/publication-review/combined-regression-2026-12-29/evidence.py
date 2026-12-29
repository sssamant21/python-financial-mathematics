"""Recheck saved evidence tables, using only Python's standard library."""

from collections import Counter
from pathlib import Path
import csv, json

root = Path(__file__).resolve().parent


def rows(n):
    return list(csv.DictReader((root / n).open()))


def require(test, msg):
    if not test:
        raise ValueError(msg)


a = rows("book1.csv")
require(len(a) == 21, "Book 1 chapter count")
print("Book 1", {k: sum(int(row[k]) for row in a) for k in a[0] if k != "chapter"})
b = rows("book2.csv")
require(len(b) == len(set(x["path"] for x in b)) == 658, "Book 2 inventory")
require(
    all(x["passed"] == "True" and x["exit"] == x["expected"] for x in b), "Book 2 exits"
)
require(
    [x["path"] for x in b if int(x["exit"])] == ["chapter-01/code/section_1_14.py"],
    "Expected exception fixture",
)
types = json.loads((root / "book2_types.json").read_text())
require(
    len(types) == 21
    and sum(x["files"] for x in types) == 411
    and not any(x["exit"] for x in types),
    "Book 2 types",
)
live = rows("live.csv")
require(len(live) == len(set(x["url"] for x in live)) == 608, "Live inventory")
require(
    all(
        x["http"] == "200" and x["expected_sha256"] == x["received_sha256"]
        for x in live
    ),
    "Live hash mismatch",
)
seen = [json.loads(line) for line in (root / "browser.jsonl").read_text().splitlines()]
require(
    len(seen) == 604 and seen[-2:] == [["roundtrip", 320], ["roundtrip", 1280]],
    "Navigation checks",
)
require(
    all(status == 200 and width == 0 for path, status, width in seen[:-2]),
    "Page overflow or failed response",
)
require(
    {v[0] for v in seen[:-2]}
    == {
        x["url"].split("python-financial-mathematics/")[1]
        for x in live
        if x["url"].endswith(".html")
    },
    "Browser inventory",
)
print("Book 2, deployment and browser results reconciled")
checks = rows("check313.csv")
require(
    len(checks) == len(set(v["script"] for v in checks)) == 215
    and all(v["exit"] == "0" for v in checks),
    "Book 2 Python 3.13 checks",
)
sample = rows("book1_313.csv")
require(
    len(sample) == 23
    and sum(int(v["tests"]) for v in sample) == 271
    and all(v["exit"] == "0" for v in sample),
    "Book 1 sample",
)
refs = rows("publishers.csv")
require(len(refs) == len(set(v["url"] for v in refs)) == 571, "Publisher count")
require(
    Counter(v["status"] for v in refs) == {"200": 568, "403": 3},
    "Publisher status counts",
)
require(
    all(v["curl_exit"] == "0" and int(v["bytes"]) > 0 for v in refs), "Download errors"
)
for ver in ("3.12.16", "3.13.5"):
    group = [v for v in rows("supplement.csv") if v["python"] == ver]
    require(
        len(group) == 9
        and sum(int(v["checks"]) for v in group) == 936
        and all(v["exit"] == "0" for v in group),
        "Supplementary checks",
    )
print(
    "Compatibility sample, supplementary checks and publisher response counts reconciled"
)
