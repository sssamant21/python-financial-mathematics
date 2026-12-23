"""Restore Chapter 5 evidence only for the reviewed manuscript versions."""

import audit as a
import csv
from pathlib import Path

rows = list(csv.DictReader((a.q / "sections.csv").open()))
reviewed = [r for r in rows if r["section"].startswith("5.")]
manifest = dict(
    line.split() for line in (a.q / "ch05_manifest.txt").read_text().splitlines()
)
if len(reviewed) != 14 or any(
    a.blob(Path(r["path"])) != manifest[r["section"]] for r in reviewed
):
    raise ValueError("Revalidate changed chapter files")
for r in reviewed:
    s = r["section"]
    n = int(s.split(".")[1].split("-")[0])
    r.update(
        blob=manifest[s],
        explanation="scoped Ch5 review",
        sources="pages retrieved and selected claims checked",
        release="hold",
    )
    if n <= 10:
        r["math_finance"] = (
            "representation and units reviewed"
            if n not in (6, 7, 8, 10)
            else "workflow only, no valuation"
        )
    if n in (11, 12):
        r["math_finance"] = "integer totals and half-even ties checked"
    if n == 13:
        r["math_finance"] = "rounding stage and precision reviewed"
    if s != "5.13":
        log = "labs" if n in (6, 7, 8) else "modules" if n < 10 else "package"
        r["diagnostics"] = "see ch05_" + log + ".log"
with (a.q / "sections.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
