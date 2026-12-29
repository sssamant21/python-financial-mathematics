"""Execute all reviewed Chapter 21 blocks in isolated temporary directories."""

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
    with (a.q / "capstone.log").open(
        "w"
    ) as log, tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row["section"].startswith("21."):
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
                n = int(key.split(".")[1])
                files = a.files_for(21, n, False, s, blocks)
                if n == 3 or 5 <= n <= 14:
                    files["demo.py"] = blocks[2]
                if n == 9:
                    producer = next(r for r in rows if r["section"] == "19.14")
                    if a.blob(Path(producer["path"])) != producer["blob"]:
                        raise ValueError("producer changed")
                    files.update(
                        {
                            "pipeline.py": max(a.code(19, 14), key=len),
                            "returns.py": blocks[0],
                            "exercise.py": blocks[4],
                        }
                    )
                if not all(x in files.values() for x in blocks):
                    raise ValueError(key)
                for k, v in files.items():
                    path = wd / k
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(v)
                stages = [
                    (name, [name])
                    for name in files
                    if name
                    in (
                        "demo.py",
                        "exercise.py",
                        "capstone_architecture.py",
                        "run_metadata.py",
                    )
                ]
                if n == 17:
                    stages.append(("example", ["-m", "examples.integrated_case"]))
                stages.append(("tests", ["-m", "unittest", "discover", "-v"]))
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
            if count != {"21.10": 17, "21.17": 13}.get(key, int(row["tests_run"])):
                failures.append((key, "count"))
            row.update(blob=a.blob(p), strict="pass", diagnostics="see capstone.log")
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
