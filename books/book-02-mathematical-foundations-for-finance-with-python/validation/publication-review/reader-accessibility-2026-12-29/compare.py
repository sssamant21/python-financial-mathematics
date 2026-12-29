"""Compare candidate and source content, allowing only the specified editorial updates."""

import collections
import csv
import re
import sys
from pathlib import Path

from lxml import html

a, b = map(Path, sys.argv[1:])
names = set()
stats = collections.Counter()
writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(["page", "ordinal", "caption", "columns", "body_rows"])
for f in sorted(a.rglob("*.html")):
    rel = f.relative_to(a)
    orig = f.read_text()
    now = (b / rel).read_text()
    for tag in ["math", "code", "a"]:
        pat = rf"<{tag}\b[^>]*>.*?</{tag}>"
        old = re.findall(pat, orig, re.S)
        new = re.findall(pat, now, re.S)
        if tag == "a" and "book-2" not in rel.parts:
            if not new[0].startswith('<a class="skip"'):
                raise ValueError(rel)
            new = new[1:]
        if old != new:
            raise ValueError((rel, tag))
        stats[tag] += len(old)
    d = html.fromstring(now)
    if len(d.xpath("//main")) != 1 or len(d.xpath("//h1")) != 1:
        raise ValueError(rel)
    for pre in d.xpath("//pre"):
        if not pre.text_content().strip():
            raise ValueError((rel, "empty listing"))
    for i, t in enumerate(d.xpath("//table"), 1):
        cap = t.findtext("caption")
        headers = t.xpath('./thead/tr/th[@scope="col"]')
        rows = t.xpath("./tbody/tr")
        if not cap or cap in names or not headers or not rows:
            raise ValueError((rel, cap))
        if any(not h.text_content().strip() for h in headers):
            raise ValueError((rel, "blank column"))
        if any(len(r.xpath("./td|./th")) != len(headers) for r in rows):
            raise ValueError((rel, "row length"))
        stats["headers"] += len(headers)
        stats["rows"] += len(rows)
        names.add(cap)
        writer.writerow([rel.as_posix(), i, cap, len(headers), len(rows)])
if len(names) != 922 or stats["math"] != 18516:
    raise ValueError(stats)
print(dict(stats), file=sys.stderr)
