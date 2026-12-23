"""Check the offline build from the Book 1 root. Pass the proof output directory."""

import csv, hashlib, json, re, sys
from collections import Counter
from pathlib import Path
from lxml import html
import audit as a

root = Path(sys.argv[1])
report = json.loads((root / "report.json").read_text())
if report["artifact_errors"] or report["findings"]:
    raise ValueError("builder diagnostics")
rows = list(csv.DictReader((a.q / "sections.csv").open()))
sources = {r["source"].split("/", 2)[-1]: r["blob"] for r in report["rows"]}
if len(sources) != 358 or len(rows) != 330:
    raise ValueError("source inventory")
for r in rows:
    if r["blob"] != sources[r["path"]] or r["blob"] != a.blob(Path(r["path"])):
        raise ValueError(r["path"])
counts = Counter()
for page in (root / "html").rglob("*.html"):
    doc = html.parse(str(page))
    for rule in [
        '//html[@lang="en"]',
        "//title[normalize-space(.)]",
        '//meta[@name="viewport"]',
        "//nav",
        "//main",
        "//h1",
    ]:
        if not doc.xpath(rule):
            raise ValueError(page, rule)
    for rule in [
        "//a[not(normalize-space(.))]",
        '//a[@tabindex="-1"]',
        "//table[not(.//th)]",
        "//script",
    ]:
        if doc.xpath(rule):
            raise ValueError(page, rule)
    if page.name.startswith("5.07-"):
        if r".\.venv\Scripts\Activate.ps1" not in doc.xpath("//code/text()"):
            raise ValueError("activation path")
        counts["activation_path"] += 1
    if page.name.startswith("15.05-"):
        matrices = doc.xpath("//math//mtable")
        if len(matrices) != 2 or any(
            len(m.xpath("./mtr")) != 2 or len(m.xpath("./mtr/mtd")) != 4
            for m in matrices
        ):
            raise ValueError("matrix shape")
        counts["covariance_matrices"] += len(matrices)
    for element in doc.xpath("//pre|//code|//math"):
        element.drop_tree()
    if re.search(r"\\[a-zA-Z]{2,}", doc.getroot().text_content()):
        raise ValueError("possible raw command", page)
    counts["pages"] += 1
if counts != Counter(pages=359, covariance_matrices=2, activation_path=1):
    raise ValueError(counts)
archive = root / "book1-html-review-proof.zip"
if hashlib.sha256(archive.read_bytes()).hexdigest() != report["archive"]["sha256"]:
    raise ValueError("archive hash")
print(
    json.dumps(
        {
            **{k: v for k, v in report.items() if k not in ("rows", "artifacts")},
            "static_screen": dict(counts),
            "tracker_matches": len(rows),
            "interactive_browser": "separate evidence required, see browser_review.log",
        },
        indent=2,
    )
)
