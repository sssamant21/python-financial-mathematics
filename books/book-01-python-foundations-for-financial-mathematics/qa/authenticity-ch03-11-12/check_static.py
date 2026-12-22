"""Extract exact 3.11/3.12 labs and rerun strict mypy when installed."""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import tempfile

root = Path(sys.argv[1])
with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp)
    names = []
    for n, name in ((11, "composition_lab.py"), (12, "reproducibility_lab.py")):
        code = re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$", next(root.glob(f"3.{n:02}-*.md")).read_text())[-1]
        (p/name).write_text(code)
        names.append(name)
        print(name, hashlib.sha256(code.encode()).hexdigest())
    for args in (["--version"], ["--strict", *names]):
        proc = subprocess.run([sys.executable, "-m", "mypy", *args], cwd=p, text=True, capture_output=True, timeout=90)
        print("COMMAND", args, "rc", proc.returncode, proc.stdout, proc.stderr)
        if proc.returncode:
            if args == ["--version"]:
                print("BLOCKED: static checker unavailable; strict diagnostics not executed")
                sys.exit(2)
            sys.exit(1)
