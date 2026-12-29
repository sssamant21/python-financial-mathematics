"""Run in the Book 2 root. Use an empty output directory outside the book."""

import concurrent.futures as cf
import hashlib
import json
import os
import platform
import re
import subprocess as sp
import sys
import tempfile
from pathlib import Path

root = Path.cwd()
if not __debug__:
    raise RuntimeError("Assertions required")
output = Path(sys.argv[1]).resolve()
if output == root or root in output.parents:
    raise ValueError("Use an output directory outside the book")
target = os.environ.get("BOOK2_MYPY_TARGET", "3.12")
output.mkdir(parents=True, exist_ok=False)
pin = sp.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
prefix = sp.check_output(["git", "rev-parse", "--show-prefix"], text=True).strip()


def run(p):
    args = [sys.executable, "-B", p.name]
    if p.name == "section_4_09.py":
        args += "periodic --principal 10000 --nominal-rate 0.06 --frequency 12 --periods 36".split()
    expected = int(p.name == "section_1_14.py")
    cwd = p.parent
    if p.name == "check_dependency.py":
        cwd = root / p.parent.relative_to(stage)  # This probe reads the Git revision.
    if p.name == "benchmarks.py":
        cwd = stage
        args[2] = str(p.relative_to(stage))
    r = sp.run(args, cwd=cwd, capture_output=True, timeout=1200)
    ok = r.returncode == expected
    if expected:
        ok = ok and b"PASS=4 FAIL=2 INVALID=2" in r.stdout
    if p.name == "section_4_09.py":
        ok = ok and json.loads(r.stdout)["recovered_present_value"] == 10000
    (output / (p.relative_to(stage).as_posix().replace("/", "_") + ".log")).write_bytes(
        r.stdout + r.stderr
    )
    return dict(
        path=p.relative_to(stage).as_posix(),
        command=args[1:],
        exit=r.returncode,
        expected=expected,
        passed=ok,
        stdout_sha256=hashlib.sha256(r.stdout).hexdigest(),
        stderr_sha256=hashlib.sha256(r.stderr).hexdigest(),
    )


def types(ch):
    paths = sorted(
        str(p.relative_to(stage))
        for p in ch.glob("code/*.py")
        if re.fullmatch(r"(?:check_)?section_[0-9]+_[0-9]+.py", p.name)
        and not (ch.name == "chapter-01" and p.name.startswith("check_"))
    )
    args = ["mypy", "--strict", "--no-incremental", "--python-version", target, *paths]
    r = sp.run(args, cwd=stage, text=True, capture_output=True)
    return dict(
        chapter=ch.name, files=len(paths), exit=r.returncode, output=r.stdout + r.stderr
    )


with tempfile.TemporaryDirectory() as tmp:
    stage = Path(tmp)
    sources = {}
    for line in sp.check_output(
        ["git", "ls-tree", "-r", pin, "--", "."], text=True
    ).splitlines():
        meta, name = line.split("\t", 1)
        if not (
            name.endswith(".py")
            or name.startswith("chapter-")
            or name in ("README.md", "MASTER-TOC.md")
        ):
            continue
        p = stage / name
        p.parent.mkdir(exist_ok=True, parents=True)
        data = Path(name).read_bytes()
        if (
            hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
            != meta.split()[2]
        ):
            raise ValueError(name)
        p.write_bytes(data)
        sources[name] = hashlib.sha256(data).hexdigest()
        if name.endswith(".py"):
            compile(data, name, "exec")
    helpers = {
        "validation/publication-review/combined-regression-2026-12-29/check_samples.py",
        "validation/publication-review/combined-regression-2026-12-29/check_sections.py",
    }
    scripts = sorted(
        p
        for p in stage.rglob("*.py")
        # Combined review helpers take explicit source roots and run separately.
        if p.relative_to(stage).as_posix() not in helpers
        and (
            p.name.startswith(("section_", "check_", "test_"))
            or p.name == "benchmarks.py"
        )
    )
    print(len(sources), len(scripts), flush=True)
    with cf.ThreadPoolExecutor(8) as pool, open(output / "results.jsonl", "w") as f:
        for job in cf.as_completed(pool.submit(run, p) for p in scripts):
            row = job.result()
            print(json.dumps(row), file=f, flush=True)
            if not row["passed"]:
                print(row, flush=True)
    with cf.ThreadPoolExecutor(3) as pool:
        checks = list(pool.map(types, sorted(stage.glob("chapter-*"))))
    for name, digest in sources.items():
        if hashlib.sha256((stage / name).read_bytes()).hexdigest() != digest:
            raise ValueError(name)
    info = dict(
        pin=pin,
        mypy_target=target,
        python=platform.python_version(),
        platform=platform.platform(),
        mypy=sp.check_output(["mypy", "--version"], text=True).strip(),
        compiled=sum(k.endswith(".py") for k in sources),
        types=checks,
        sources=sources,
    )
    (output / "info.json").write_text(json.dumps(info, indent=2))
    assert all(
        json.loads(row)["passed"]
        for row in (output / "results.jsonl").read_text().splitlines()
    ) and all(t["exit"] == 0 for t in checks)
