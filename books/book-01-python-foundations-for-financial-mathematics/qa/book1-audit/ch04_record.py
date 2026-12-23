"""Reapply the scoped Chapter 4 record to matching manuscript blobs only."""

from pathlib import Path
import audit as a
import csv

rows = list(csv.DictReader((a.q / "sections.csv").open()))
selected = [r for r in rows if r["section"].startswith("4.")]
manifest = dict(
    line.strip().split()
    for line in (a.q / "ch04_manifest.txt").read_text().splitlines()
)
if len(selected) != 15 or any(
    manifest[r["section"]] != a.blob(Path(r["path"])) for r in selected
):
    raise ValueError("Revalidate changed Chapter 4 files first")
for r in selected:
    r.update(
        blob=manifest[r["section"]],
        math_finance="scoped Ch4 contracts and examples",
        explanation="scoped Ch4 review",
        sources="pages retrieved and selected claims checked",
        release="hold",
    )
with (a.q / "sections.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
