"""Re-run the Pass 10 Book 1 sample with a chosen Python. Supply Book 1 and pass10_sections.csv."""

import csv, sys, tempfile, subprocess, re
from pathlib import Path

print("section,exit,tests")
total = 0
for row in csv.DictReader(open(sys.argv[2])):
    if row["book"] != "Book 1":
        continue
    f = Path(sys.argv[1], row["section_or_script"]).with_suffix(".md")
    blocks = re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)", f.read_text(), re.S)
    (code,) = [b for b in blocks if "def test_" in b]
    with tempfile.TemporaryDirectory() as dr:
        if f.name.startswith("3.14-"):
            Path(dr, "financial_functions.py").write_text(blocks[0])
        Path(dr, "lab.py").write_text(code)
        result = subprocess.run(
            [sys.executable, "-B", "-m", "unittest", "lab"],
            cwd=dr,
            capture_output=True,
            text=True,
            timeout=180,
        )
        match = re.search(r"Ran (\d+) test", result.stderr)
        if (
            result.returncode
            or not match
            or match[1] != row["unittest_count"]
            or not result.stderr.strip().endswith("OK")
        ):
            raise ValueError(f, result.stderr[-500:])
        total += int(match[1])
        print(f"{f.stem},{result.returncode},{match[1]}", flush=True)
if total != 271:
    raise ValueError(total)
