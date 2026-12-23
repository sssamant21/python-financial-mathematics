"""Execute all reviewed Chapter 20 blocks in isolated temporary directories."""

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
    with (a.q / "testing.log").open("w") as log, tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row["section"].startswith("20."):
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
                or html.stdout.count('class="math inline"') != s.count("$`")
            ):
                raise ValueError(key)
            print(key, "HTML passed, inline math count", s.count("$`"), file=log)
            count = 0
            with tempfile.TemporaryDirectory() as tmp:
                wd = Path(tmp)
                files = []
                for j, src in enumerate(blocks):
                    name = f"listing{j}.py"
                    if key == "20.15":
                        name = [
                            "finlib/__init__.py",
                            "finlib/valuation.py",
                            "demo.py",
                            "tests/test_valuation.py",
                        ][j]
                        (wd / name).parent.mkdir(exist_ok=True)
                    (wd / name).write_text(src)
                    files.append(name)
                stages = [(name, [name]) for name in files]
                if key == "20.15":
                    stages = [
                        ("compile", ["-m", "compileall", "-q", "finlib", "tests"]),
                        ("demo", ["demo.py"]),
                        ("tests", ["-m", "unittest", "discover", "-s", "tests", "-v"]),
                    ]
                for stage, args in [
                    ("strict", ["-m", "mypy", "--strict", "--cache-dir", cache, "."])
                ] + stages:
                    rc, out = a.run(args, wd, timeout=150)
                    print(key, stage, "exit", rc, file=log)
                    print(out, file=log, flush=True)
                    if rc:
                        failures.append((key, stage))
                    if "Ran " in out:
                        count += int(re.search(r"Ran (\d+) tests", out)[1])
                        if not out.strip().endswith("OK"):
                            failures.append((key, stage))
            if count != (16 if key == "20.13" else int(row["tests_run"])):
                failures.append((key, "count"))
            row.update(blob=a.blob(p), strict="pass", diagnostics="see testing.log")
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
