"""Run from any directory. Optionally supply the Pass 10 gh-pages checkout."""

import csv
from hashlib import sha256
from pathlib import Path
import sys
from urllib.parse import unquote, urlsplit

root = Path(__file__).resolve().parent


def rows(name):
    with (root / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def require(condition, message):
    if not condition:
        raise ValueError(message)


pending = rows("open9.csv")
review = rows("pass10.csv")
sources = rows("pass10_sources.csv")
links = rows("register.csv")
runs = rows("pass10_sections.csv")
deployment = rows("deployment10.csv")
before = {x["register_row"]: x for x in pending}
require(len(before) == len(review) == 63, "Queue length mismatch")
require(set(before) == {x["register_row"] for x in review}, "Skipped citation")
require(len(links) == 2219, "Register length mismatch")
require(len({x["page"] for x in review}) == 45, "Page count mismatch")
for record in review:
    n = record["register_row"]
    previous = before[n]
    current = links[int(n) - 2]
    require(previous["page"] == current["page"] == record["page"], n)
    require(previous["source"] == record["original_url"], n)
    require(current["source"] == record["source"], n)
    require(current["scope"] == "Pass 10 comparison", n)
    require(current["specific_point"] == record["scope_and_limit"], n)
    require(record["published_example"] and record["locator"], n)
require(
    len(sources) == 45 and all(x["status"] == "200" for x in sources),
    "Publisher responses",
)
require(
    {x["citation"] for x in sources} == {x["source"] for x in review}, "Source mismatch"
)
require(
    len(runs) == len({x["section_or_script"] for x in runs}) == 238, "Section counts"
)
require(all(x["exit_code"] == "0" for x in runs), "Section exit status")
require(sum(int(x["unittest_count"] or 0) for x in runs) == 271, "Test counts")
require(
    len(deployment) == len({x["url"] for x in deployment}) == 608, "Deployment counts"
)
for item in deployment:
    url = item["url"]
    require(
        item["http"] == "200" and item["expected_sha256"] == item["received_sha256"],
        url,
    )
    if len(sys.argv) > 1:
        site = Path(sys.argv[1]).resolve()
        path = unquote(urlsplit(url).path).removeprefix(
            "/python-financial-mathematics/"
        )
        target = (site / path).resolve()
        if target.is_dir():
            target = (target / "index.html").resolve()
        require(target.is_relative_to(site), url)
        require(sha256(target.read_bytes()).hexdigest() == item["expected_sha256"], url)
print("Pass 10 records reconciled")
