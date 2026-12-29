"""Synthetic evidence template and a bounded local execution example."""

from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from time import perf_counter_ns
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path


def input_digest(data: object) -> str:
    """Hash exact bytes, not a mutable or implicitly serialized object."""
    if not isinstance(data, bytes):
        raise TypeError("data must be bytes")
    return hashlib.sha256(data).hexdigest()


def make_manifest(data: bytes) -> dict[str, object]:
    return {
        "schema_version": 2,
        "scenario": "synthetic zero-rate present value",
        "formula": "PV = amount * exp(-rate * years)",
        "units": {"amount": "currency units", "rate": "per year", "years": "years"},
        "input_sha256": input_digest(data),
        "python_version_at_manifest_creation": platform.python_version(),
        "source_commit": None,
        "working_tree_dirty": None,
        "command": None,
        "execution_status": "not run",
        "exit_code": None,
        "actual_result": None,
        "started_utc": None,
        "duration_ns": None,
        "expected_result": 100.0 if data == _SYNTHETIC else None,
        "comparison_status": "not evaluated",
        "tolerance": 0.0 if data == _SYNTHETIC else None,
        "review_status": "pending",
        "approval_status": "pending",
    }


def _write_payload(path: str | Path, manifest: dict[str, object]) -> None:
    payload = json.dumps(manifest, indent=2, sort_keys=True, allow_nan=False) + "\n"
    destination = Path(path)
    staged = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=destination.parent,
            prefix=".evidence-",
            suffix=".tmp",
            delete=False,
        ) as handle:
            staged = Path(handle.name)
            handle.write(payload)
        # Publish only a closed file. Linking fails if the name already exists,
        # including when another writer wins between staging and publication.
        os.link(staged, destination)
    finally:
        if staged is not None:
            staged.unlink(missing_ok=True)


def write_manifest(path: str | Path, data: bytes) -> None:
    _write_payload(path, make_manifest(data))


_MAX_INPUT = 4096
_TIMEOUT = 5
_SYNTHETIC = b'{"amount":100,"rate":0,"years":2}'


def _git(cwd: Path, *args: str) -> bytes:
    return subprocess.run(
        ["git", *args], cwd=cwd, capture_output=True, check=True, timeout=_TIMEOUT
    ).stdout


def _observe(root: Path, source: Path) -> dict[str, object]:
    return {
        "commit": _git(root, "rev-parse", "--verify", "HEAD").decode("ascii").strip(),
        "dirty": bool(
            _git(root, "status", "--porcelain=v1", "-z", "--untracked-files=all")
        ),
        "script_sha256": input_digest(source.read_bytes()),
    }


def record_execution(path: str | Path, data: bytes) -> dict[str, object]:
    """Execute the fixed zero-rate worker and write its observed provenance."""
    manifest = make_manifest(data)
    if len(data) > _MAX_INPUT:
        raise ValueError("scenario input exceeds 4096 bytes")
    source = Path(__file__).resolve()
    try:
        raw_root = _git(source.parent, "rev-parse", "--show-toplevel")
        root = Path(raw_root.decode(sys.getfilesystemencoding()).rstrip("\n")).resolve()
        relative = source.relative_to(root).as_posix()
        _git(root, "ls-files", "--error-unmatch", "--", relative)
        before = _observe(root, source)
    except subprocess.CalledProcessError as exc:
        raise ValueError(
            "runner must be tracked in a Git checkout with a commit"
        ) from exc

    argv = [sys.executable, "-I", "-B", relative, "--worker"]
    started_utc = datetime.now(timezone.utc).isoformat()
    start = perf_counter_ns()
    child = subprocess.run(
        argv, cwd=root, input=data, capture_output=True, timeout=_TIMEOUT
    )
    duration = perf_counter_ns() - start
    after = _observe(root, source)
    stdout, stderr = child.stdout.decode("utf-8"), child.stderr.decode("utf-8")
    actual = json.loads(stdout) if child.returncode == 0 else None
    comparison = "not evaluated"
    if data == _SYNTHETIC and child.returncode == 0:
        comparison = "passed" if actual == {"present_value": 100.0} else "failed"
    manifest.update(
        started_utc=started_utc,
        duration_ns=duration,
        comparison_status=comparison,
        source_commit=before["commit"],
        working_tree_dirty=before["dirty"],
        source_before=before,
        source_after=after,
        source_observation_changed=before != after,
        source_path=relative,
        command=argv,
        command_cwd="repository root",
        python_implementation=platform.python_implementation(),
        platform=platform.platform(),
        execution_status="succeeded" if child.returncode == 0 else "failed",
        exit_code=child.returncode,
        stdout=stdout,
        stderr=stderr,
        actual_result=actual,
    )
    _write_payload(path, manifest)
    return manifest


def _unique(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate scenario key")
    return result


def _number(token: str) -> float:
    exact = Decimal(token)
    value = float(exact)
    if not math.isfinite(value) or (value == 0 and exact != 0):
        raise ValueError("number outside float range")
    return value


def _worker() -> int:
    try:
        data = sys.stdin.buffer.read(_MAX_INPUT + 1)
        if len(data) > _MAX_INPUT:
            raise ValueError("oversized scenario")
        scenario = json.loads(
            data.decode("utf-8"), object_pairs_hook=_unique, parse_float=_number
        )
        if type(scenario) is not dict or set(scenario) != {"amount", "rate", "years"}:
            raise ValueError("invalid keys")
        if any(
            type(v) not in (int, float) or not math.isfinite(v)
            for v in scenario.values()
        ):
            raise ValueError("nonfinite or nonnumeric input")
        if scenario["rate"] != 0 or scenario["years"] < 0:
            raise ValueError("not a zero-rate scenario")
    except (ValueError, OverflowError, RecursionError, InvalidOperation):
        sys.stderr.buffer.write(b"invalid zero-rate scenario\n")
        return 2
    payload = (
        json.dumps(
            {"present_value": float(scenario["amount"])},
            separators=(",", ":"),
            allow_nan=False,
        )
        + "\n"
    )
    sys.stdout.buffer.write(payload.encode("utf-8"))
    return 0


def main() -> int:
    if sys.argv[1:] == ["--worker"]:
        return _worker()
    if len(sys.argv) == 3 and sys.argv[1] == "--run":
        try:
            record = record_execution(
                sys.argv[2], sys.stdin.buffer.read(_MAX_INPUT + 1)
            )
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            print(str(exc), file=sys.stderr)
            return 1
        code = record["exit_code"]
        if not isinstance(code, int):
            raise RuntimeError("missing worker exit code")
        return code
    if len(sys.argv) != 1:
        print("usage: section_20_07.py [--run OUTPUT]", file=sys.stderr)
        return 1
    write_manifest("section_20_07_manifest.json", _SYNTHETIC)
    print("Synthetic manifest created; execution and review remain pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
