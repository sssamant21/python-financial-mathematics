"""Invoke each numbered Book 2 checker. Supply the trusted book root as the argument."""

import re, sys, subprocess, concurrent.futures
from pathlib import Path

root = Path(sys.argv[1]).resolve()
files = sorted(
    f
    for f in root.glob("chapter-*/code/check_section*.py")
    if re.fullmatch(r"check_section_\d+_\d+\.py", f.name)
)
if len(files) != 215:
    raise ValueError(len(files))


def run(f):
    r = subprocess.run(
        [sys.executable, "-B", f.name], cwd=f.parent, capture_output=True, timeout=450
    )
    if r.returncode:
        print(f.name, r.stderr[-400:], file=sys.stderr)
    return f.relative_to(root), r.returncode


with concurrent.futures.ThreadPoolExecutor(4) as pool:
    print("script,exit")
    errors = 0
    for path, rc in pool.map(run, files):
        print(f"{path},{rc}", flush=True)
        errors += int(rc != 0)
if errors:
    sys.exit(1)
