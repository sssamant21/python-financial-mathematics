"""Reconcile the recorded live responses against the published GitHub Pages checkout."""
import collections
import csv
import hashlib
from pathlib import Path
import sys
from urllib.parse import quote

root = Path(sys.argv[1]).resolve()
base = "https://sssamant21.github.io/python-financial-mathematics/"
files = sorted(p.relative_to(root).as_posix() for p in root.rglob("*.html"))
counts = collections.Counter(
    "Book 2" if path.startswith("book-2/") else "Book 1" for path in files
)
if counts != {"Book 1": 360, "Book 2": 242}:
    raise ValueError(counts)

targets = {base + quote(p): root / p for p in files + [
    "book.css", "scroll.js", "book-2/reader.css", "book-2/reader.js",
    "book-2/chapter-03/graph-3-02.svg"
]}
for folder in ("", "book-2/"):
    targets[base + folder] = root / folder / "index.html"

with Path(__file__).with_name("live.csv").open(encoding="utf-8", newline="") as stream:
    rows = list(csv.DictReader(stream))
if len(rows) != len(targets) or {r["url"] for r in rows} != targets.keys():
    raise ValueError("Missing, duplicate or unexpected URL")
for row in rows:
    data = targets[row["url"]].read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    if not (
        row["http"] == "200" and row["matched"] == "True"
        and int(row["bytes"]) == len(data)
        and digest == row["received_sha256"] == row["expected_sha256"]
    ):
        raise ValueError(row["url"])
print(dict(counts), len(rows), "verified responses")
print("Attempt counts", dict(collections.Counter(row["attempts"] for row in rows)))
