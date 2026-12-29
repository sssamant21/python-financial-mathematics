"""Execute all reviewed Chapter 17 blocks in isolated temporary directories."""

import csv
import re
import subprocess
import tempfile
from pathlib import Path
import audit as a


def run():
    tracker = a.q / "sections.csv"
    rows = list(csv.DictReader(tracker.open()))
    failures = []
    with (a.q / "numerics.log").open(
        "w"
    ) as log, tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row["section"].startswith("17."):
                continue
            p = Path(row["path"])
            s = p.read_text()
            key = row["section"]
            blocks = a.blocks(s)
            if len(blocks) != int(row["python_fences"]):
                raise ValueError(key)
            html = subprocess.run(
                [
                    "pandoc",
                    "-f",
                    "gfm+tex_math_dollars",
                    "-t",
                    "html5",
                    "--mathjax",
                    str(p),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            if (
                html.stderr
                or "<h1" not in html.stdout
                or html.stdout.count("$") != s.count("$")
            ):
                raise ValueError(key)
            print(key, "HTML passed, currency count", s.count("$"), file=log)
            count = 0
            with tempfile.TemporaryDirectory() as tmp:
                wd = Path(tmp)
                files = []
                for j, src in enumerate(blocks):
                    name = (
                        "financial_solver.py"
                        if key == "17.14" and j == 0
                        else f"listing{j}.py"
                    )
                    (wd / name).write_text(src)
                    files.append(name)
                for stage, args in [
                    ("strict", ["-m", "mypy", "--strict", "--cache-dir", cache, "."])
                ] + [(name, [name]) for name in files]:
                    rc, out = a.run(args, wd, timeout=150)
                    print(key, stage, "exit", rc, file=log)
                    print(out, file=log, flush=True)
                    if rc:
                        failures.append((key, stage))
                    if "Ran " in out:
                        count += int(re.search(r"Ran (\d+) tests", out)[1])
                        if not out.strip().endswith("OK"):
                            failures.append((key, stage))
            expected = 8 if key == "17.15" else int(row["tests_run"])
            if count != expected:
                failures.append((key, "count"))
            row.update(blob=a.blob(p), strict="pass", diagnostics="see numerics.log")
            if count:
                row.update(test_status="pass", tests_run=count)
    if failures:
        raise RuntimeError(failures)
    with tracker.open("w") as out:
        writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    run()
