"""Extract exact static-check fixtures and run mypy if installed.
Usage: python check_static.py CHAPTER_DIR
No package installation or execution of the invalid-call file.
"""
from pathlib import Path
import hashlib
import re
import subprocess
import sys
import tempfile

root=Path(sys.argv[1])
def blocks(n):
    f=next(root.glob(f"3.{n:02}-*.md"))
    return re.findall(r"(?ms)^```python[^\n]*\n(.*?)^```[ \t]*$",f.read_text())
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    b7,b8=blocks(7),blocks(8)
    for name,code in (("type_hints_lab.py",b7[9]),("type_hints_bad_calls.py",b7[10]),("docstrings_lab.py",b8[3])):
        (p/name).write_text(code)
        print(name,hashlib.sha256(code.encode()).hexdigest())
    def run(*args):
        proc=subprocess.run([sys.executable,"-m","mypy",*args],cwd=p,text=True,capture_output=True,timeout=90)
        print("COMMAND",args,"rc",proc.returncode,proc.stdout,proc.stderr)
        return proc
    version=run("--version")
    if version.returncode:
        print("BLOCKED: mypy unavailable; strict-check diagnostics not executed")
        sys.exit(2)
    clean=run("--strict","type_hints_lab.py","docstrings_lab.py")
    bad=run("--strict","--show-error-codes","type_hints_bad_calls.py")
    errors=[int(n) for n in re.findall(r"type_hints_bad_calls\.py:(\d+): error: .*?\[arg-type\]",bad.stdout)]
    other=[s for s in bad.stdout.splitlines() if ": error:" in s and not s.endswith("[arg-type]")]
    ok=clean.returncode==0 and bad.returncode==1 and sorted(errors)==[5,6,7] and not other and bad.stdout.count(": error:")==3
    print("PASS" if ok else "FAIL", "strict labs and three intentional static diagnostics")
    sys.exit(not ok)
