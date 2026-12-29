"""Screen opening status lines and prioritize outstanding reviews from the tracker."""

import csv
import re
from collections import Counter
from pathlib import Path

import audit as a

rows = list(csv.DictReader((a.q / "sections.csv").open()))
if len(rows) != 330 or len({r["section"] for r in rows}) != 330:
    raise ValueError("Review the section inventory")
queue = []
counts = Counter()
for row in rows:
    path = Path(row["path"])
    if a.blob(path) != row["blob"]:
        raise ValueError(path)
    match = re.search(r"(?im)^\*\*status.*", path.read_text()[:1000])
    status = match[0].strip() if match else ""
    old = "CANONICAL — COMPLETE" in status
    pending = [
        field
        for field in ("math_finance", "sources", "explanation", "test_status")
        if row[field] == "pending"
    ]
    counts.update(pending)
    if old:
        counts["historical_label"] += 1
    queue.append(
        [
            row["section"],
            row["path"],
            row["release"],
            ", ".join(pending),
            "clarify historical manuscript label" if old else "",
            status,
        ]
    )
with (a.q / "editorial_queue.csv").open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(
        [
            "section",
            "path",
            "release",
            "pending fields",
            "label review",
            "opening status if matched",
        ]
    )
    writer.writerows(queue)
print(counts)
