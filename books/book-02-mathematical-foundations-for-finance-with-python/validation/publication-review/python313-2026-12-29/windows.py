"""Run with 64-bit CPython 3.13 on Windows 11 from a clone containing both pins."""

import json
import os
import platform
import subprocess
import sys
from pathlib import Path

ONE = "d323df2e54abc6c93ac9c27b8f136c226df9be8b"
TWO = "f86597175f2d29dfab9ca53bfe38cf08b5095f01"
HERE = Path(__file__).resolve().parent
if __name__ == "__main__":
    if not __debug__ or sys.version_info[:2] != (3, 13) or sys.maxsize <= 2**32:
        raise SystemExit("Use 64-bit Python 3.13 without -O")
    if (
        sys.platform != "win32"
        or sys.getwindowsversion().build < 22000
        or sys.getwindowsversion().product_type != 1
    ):
        raise SystemExit("Requires Windows client build 22000 or newer")
    if not sys.flags.utf8_mode:
        raise SystemExit("Enable PYTHONUTF8=1 before invoking Python")
    root = Path(sys.argv[1]).resolve()
    root.mkdir(exist_ok=False)
    env = dict(
        os.environ,
        PYTHONUTF8="1",
        PYTHONDONTWRITEBYTECODE="1",
        MPLBACKEND="Agg",
        OPENBLAS_NUM_THREADS="1",
        BOOK2_MYPY_TARGET="3.13",
        PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"],
    )
    report = dict(
        platform=platform.platform(),
        build=sys.getwindowsversion().build,
        python=sys.version,
        one=ONE,
        two=TWO,
        steps={},
        passed=False,
    )

    def save():
        (root / "status.json").write_text(json.dumps(report, indent=2))

    def run(label, cwd, *args):
        with (root / (label + ".log")).open("wb") as out:
            rc = subprocess.run(
                args, cwd=cwd, env=env, stdout=out, stderr=subprocess.STDOUT
            ).returncode
        report["steps"][label] = rc
        save()
        print(label, rc, flush=True)
        return rc

    save()
    for key, pin in (("one", ONE), ("two", TWO)):
        if run(
            key,
            HERE,
            "git",
            "-c",
            "core.autocrlf=false",
            "-c",
            "core.longpaths=true",
            "worktree",
            "add",
            "--detach",
            root / key,
            pin,
        ):
            raise SystemExit("Check Git history and worktree log")
    a = root / "one/books/book-01-python-foundations-for-financial-mathematics"
    b = root / "two/books/book-02-mathematical-foundations-for-finance-with-python"
    py = sys.executable
    run("packages", a, py, "-m", "pip", "freeze")
    if not run("book1", a, py, "qa/book1-audit/regress_book1.py", root / "jobs"):
        run("verify", a, py, "qa/book1-audit/verify_regression.py", root / "jobs")
    if not run("book2", b, py, HERE.parent / "final/replay.py", root / "replay"):
        rows = [
            json.loads(line)
            for line in (root / "replay/results.jsonl").read_text().splitlines()
        ]
        if len(rows) != 658 or not all(r["passed"] for r in rows):
            raise RuntimeError("Unexpected Book 2 inventory or failed exit")
    run("bonds", b, py, HERE / "bonds.py", a, b)
    run(
        "crossbook",
        b,
        py,
        HERE.parent / "combined-regression-2026-12-29/crossbook.py",
        a,
        b,
    )
    report["passed"] = not any(report["steps"].values()) and "verify" in report["steps"]
    save()
    sys.exit(int(not report["passed"]))
