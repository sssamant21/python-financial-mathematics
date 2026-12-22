"""Extract exact final modules and run strict mypy if available."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(sys.argv[1])
def listings(n, solution=False):
    p = next((root / "solutions" if solution else root).glob(f"3.{n:02}-*.md"))
    return re.findall(r"(?ms)^```python[^\n]*\n(.*?)^```[ \t]*$",p.read_text())
files = {
    "reproducibility_lab.py": listings(12)[1],
    "test_financial_functions.py": listings(13)[0],
    **dict(zip(("financial_functions.py","test_function_library.py","demo_function_library.py"),listings(14))),
    "chapter03_solutions.py": listings(15,True)[0],
}
with tempfile.TemporaryDirectory() as tmp:
    for name, source in files.items():
        (Path(tmp)/name).write_text(source)
    for args in (["--version"],["--strict",*files]):
        p = subprocess.run([sys.executable,"-m","mypy",*args],cwd=tmp,text=True,capture_output=True,timeout=90)
        print("COMMAND",args,"RETURN",p.returncode,p.stdout,p.stderr)
        if p.returncode:
            if args == ["--version"]: print("BLOCKED: checker unavailable; no strict diagnostics executed")
            sys.exit(2 if args == ["--version"] else 1)
