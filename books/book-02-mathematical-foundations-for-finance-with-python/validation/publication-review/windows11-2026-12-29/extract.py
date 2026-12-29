"""From this folder run python extract.py EXTRACTED_ARTIFACT NEW_RESULT_FOLDER."""

import csv
import json
import sys
from pathlib import Path

src, out = map(Path, sys.argv[1:])
out.mkdir(exist_ok=False)


def read(p):
    return json.loads((src / p).read_text(encoding="utf-8"))


def save(p, data):
    (out / p).write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


status = read("status.json")
if (
    status["build"] < 22000
    or "Windows-11" not in status["platform"]
    or not status["python"].startswith("3.13.")
):
    raise ValueError("Windows environment")
save("status.json", status)
jobs = read("jobs/results.json")
save("book1.json", jobs)
failures = []
for group, g in jobs.items():
    for job, exit_code in g.items():
        if exit_code:
            failures.append(job)
print("Book 1 jobs", sum(map(len, jobs.values())), "Failures", failures)
for f in ["bonds.log", "crossbook.log", "packages.log"]:
    (out / f.replace(".log", ".txt")).write_text(
        (src / f).read_text(encoding="utf-8"), encoding="utf-8"
    )
if status["steps"].get("verify") == 0:
    q = (
        src
        / "one/books/book-01-python-foundations-for-financial-mathematics/qa/book1-audit"
    )
    summary = read(q.relative_to(src) / "regression_results.json")
    if summary["script_exits"] != jobs or summary["suite_executions"] != 3049:
        raise ValueError("Book 1 verification")
    save("book1-reconciled.json", summary)
    (out / "chapters.csv").write_text((q / "regression_by_chapter.csv").read_text())
info = read("replay/info.json")
if info["pin"] != status["two"]:
    raise ValueError("Source mismatch")
info["sources"] = len(info["sources"])
save("types.json", info)
rows = sorted(
    map(json.loads, (src / "replay/results.jsonl").read_text().splitlines()),
    key=lambda x: x["path"],
)
with open(out / "book2.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(
        f,
        fieldnames=[
            "path",
            "exit",
            "expected",
            "passed",
            "stdout_sha256",
            "stderr_sha256",
        ],
        extrasaction="ignore",
        lineterminator="\n",
    )
    w.writeheader()
    w.writerows(rows)
print(
    "Book 2 jobs", len(rows), "Failures", [r["path"] for r in rows if not r["passed"]]
)
if status["steps"]["book2"] == 0:
    if (
        len(rows) != 658
        or len({r["path"] for r in rows}) != 658
        or any(r["exit"] != r["expected"] or not r["passed"] for r in rows)
    ):
        raise ValueError("Book 2 job inventory")
    if len(info["types"]) != 21 or any(ch["exit"] for ch in info["types"]):
        raise ValueError("Book 2 strict checks")
print("Overall", status["passed"])
