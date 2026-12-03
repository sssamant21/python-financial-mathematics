from pathlib import Path
import gzip
import hashlib
import json
import os
import platform
import subprocess
import sys
import tempfile
import time

PIN = "eac1df1246299fee2900069016d52d440c0e3cd9"
TIMEOUT = 60
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PREFIX = "books/book-02-mathematical-foundations-for-finance-with-python/"
FIXTURE = PREFIX + "chapter-01/data/section-1.14-cases.json"


def git(*args, binary=False):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=not binary)


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


rows = []
for line in git("ls-tree", "-r", PIN, "--", PREFIX).splitlines():
    meta, path = line.split("\t", 1)
    sha = meta.split()[2]
    if path.endswith(".py") or path == FIXTURE:
        rows.append({"path": path, "sha": sha})
assert len({row["path"] for row in rows}) == len(rows)
python_paths = [row["path"] for row in rows if row["path"].endswith(".py")]
scripts = [path for path in python_paths if Path(path).name.startswith(("check_", "test_"))]
log = (HERE / "run.log").open("w")
started = time.monotonic()


def note(value):
    print(value, file=log, flush=True)
    print(value, flush=True)


with tempfile.TemporaryDirectory() as temporary:
    stage = Path(temporary)
    for number, row in enumerate(rows, 1):
        data = git("cat-file", "blob", row["sha"], binary=True)
        assert blob_sha(data) == row["sha"]
        target = stage / row["path"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if number % 100 == 0:
            note(f"STAGED {number}/{len(rows)}")
    hashes_before = all(blob_sha((stage / row["path"]).read_bytes()) == row["sha"] for row in rows)
    compiled = []
    for number, path in enumerate(python_paths, 1):
        try:
            compile((stage / path).read_bytes(), path, "exec")
            error = None
        except BaseException as exc:
            error = f"{exc.__class__.__name__}: {exc}"
        compiled.append({"path": path, "passed": error is None, "error": error})
        if number % 100 == 0:
            note(f"COMPILED {number}/{len(python_paths)}")
    executed = []
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    for number, path in enumerate(scripts, 1):
        target = stage / path
        tick = time.monotonic()
        try:
            completed = subprocess.run([sys.executable, "-B", target.name], cwd=target.parent,
                                       stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                       timeout=TIMEOUT, env=env)
            timed_out = False
            code = completed.returncode
            stdout = completed.stdout
            stderr = completed.stderr
        except subprocess.TimeoutExpired as exc:
            timed_out = True
            code = None
            stdout = exc.stdout or b""
            stderr = exc.stderr or b""
        executed.append({"path": path, "passed": code == 0 and not timed_out,
                         "exit_code": code, "timed_out": timed_out,
                         "seconds": round(time.monotonic() - tick, 6),
                         "stdout_sha256": hashlib.sha256(stdout).hexdigest(),
                         "stderr_sha256": hashlib.sha256(stderr).hexdigest(),
                         "stdout": stdout.decode("utf-8", "replace"),
                         "stderr": stderr.decode("utf-8", "replace")})
        if number % 25 == 0:
            note(f"SCRIPTS {number}/{len(scripts)}")
    hashes_after = all(blob_sha((stage / row["path"]).read_bytes()) == row["sha"] for row in rows)

record = {"validation": "V-394 full pinned Book2 candidate Linux runtime",
          "executable_source_revision": PIN, "python": platform.python_version(),
          "platform": platform.platform(), "assertions_enabled": __debug__,
          "timeout_seconds": TIMEOUT, "manifest": rows, "compiled": compiled,
          "scripts": executed, "hashes_verified_before": hashes_before,
          "hashes_verified_after": hashes_after,
          "seconds": round(time.monotonic() - started, 2)}
payload = json.dumps(record, indent=2).encode() + b"\n"
(HERE / "runtime.json.gz").write_bytes(gzip.compress(payload, mtime=0))
compiled_passed = sum(row["passed"] for row in compiled)
scripts_passed = sum(row["passed"] for row in executed)
note(f"SUMMARY compiled={compiled_passed}/{len(compiled)} scripts={scripts_passed}/{len(executed)} blobs={len(rows)} before={hashes_before} after={hashes_after} seconds={record['seconds']}")
log.close()
raise SystemExit(not (compiled_passed == len(compiled) and scripts_passed == len(executed) and hashes_before and hashes_after))
