"""Compile the published numbered Book 1 listings and Book 2 Python sources without running demos."""

import csv, re, sys, warnings, json, textwrap
from pathlib import Path
from collections import Counter

a, b = map(Path, sys.argv[1:])
data = list(csv.DictReader((a / "qa/book1-audit/sections.csv").open()))
contexts = json.loads((a / "qa/book1-audit/foundation_context.json").read_text())
counts = Counter()
with warnings.catch_warnings(record=True) as notices:
    warnings.simplefilter("always")
    for row in data:
        p = a / row["path"]
        pieces = re.findall(
            r"(?ms)^(`{3,}|~{3,})(?:python|py)[ \t]*\n(.*?)^\1[ \t]*$", p.read_text()
        )
        if len(pieces) != int(row["python_fences"]):
            raise ValueError(row["section"], len(pieces), row["python_fences"])
        counts["book1_documents"] += 1
        for i, (_, body) in enumerate(pieces, 1):
            if row["section"] == "2.10" and i in (1, 5):
                body = contexts[f"s2_10_{i}"] + textwrap.indent(body, "    ")
                counts["loop_contexts"] += 1
            try:
                compile(body, str(p) + ":" + str(i), "exec")
            except SyntaxError as exc:
                print("syntax", p, i, exc)
                counts["failures"] += 1
            counts["book1_listings"] += 1
    for p in sorted(b.rglob("*.py")):
        compile(p.read_bytes(), str(p), "exec")
        counts["book2_files"] += 1
    for warning in notices:
        print(warning.filename, warning.lineno, warning.message)
print(sys.version.split()[0], dict(counts), len(notices), "warnings")
if counts["failures"]:
    sys.exit(1)
