"""Run strict mypy on exact lab source if checker is present."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

s=Path(sys.argv[1]).read_text()
code=re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$",s)[-1]
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/"structured_information_lab.py"
    p.write_text(code)
    for args in (["--version"],["--strict",p.name]):
        r=subprocess.run([sys.executable,"-m","mypy",*args],cwd=d,text=True,capture_output=True,timeout=90)
        print(args,r.returncode,r.stdout,r.stderr)
        if r.returncode:
            if args==["--version"]: print("BLOCKED: checker unavailable; strict diagnostics not executed")
            sys.exit(2 if args==["--version"] else 1)
