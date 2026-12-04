"""Emit a prospective run record to stdout. Fixed stdlib-only assessment replay."""
from datetime import datetime, timezone
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sys

root = Path(subprocess.check_output(["git", "rev-parse", "--show-toplevel"], text=True).strip())
script = (Path(__file__).resolve().parents[1] / "assessment-random-cash-flow/review.py").relative_to(root)
def git(*args):
    return subprocess.check_output(["git", *args], cwd=root, text=True).rstrip()
cmd = [sys.executable, "-I", "-S", "-B", str(script)]
record = dict(revision=git("rev-parse", "HEAD"), cwd="repository root",
              dirty_status=git("status","--porcelain=v1","--untracked-files=all").splitlines(),
              command=["python", *cmd[1:]], python=sys.version, platform=platform.platform(),
              dependencies="Python standard library only; isolated mode, site disabled",
              input_sha256=hashlib.sha256((root/script).read_bytes()).hexdigest(),
              capture_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              start_utc=datetime.now(timezone.utc).isoformat())
result = subprocess.run(cmd, cwd=root, text=True, capture_output=True)
record.update(end_utc=datetime.now(timezone.utc).isoformat(), exit_code=result.returncode,
              stdout=result.stdout, stderr=result.stderr, independent_review="pending", approval="pending")
print(json.dumps(record, indent=2))
sys.exit(result.returncode)
