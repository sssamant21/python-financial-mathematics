"""Execute unmodified native checker and a separate NumPy linear-system oracle."""
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
import hashlib
import json
import platform
import subprocess
import sys
import numpy as np

code = Path(__file__).resolve().parents[2] / "chapter-21/code"
native = code / "check_section_21_05.py"
module = code / "section_21_05.py"
def git(*args):
    return subprocess.check_output(["git", *args], cwd=code, text=True).strip()
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
record = dict(start_utc=datetime.now(timezone.utc).isoformat(), revision=git("rev-parse","HEAD"),
              status=git("status","--porcelain=v1","--untracked-files=all").splitlines(),
              python=sys.version,platform=platform.platform(), files={p.name:digest(p) for p in (native,module,Path(__file__))},
              cwd="chapter-21/code", native_command=["python","-B",native.name],
              supplemental_numpy=dict(installed=version("numpy"),loaded=np.__version__))
assert version("numpy") == np.__version__
r = subprocess.run([sys.executable,"-B",native.name],cwd=code,capture_output=True,text=True)
sys.path.insert(0,str(code))
from section_21_05 import solve_2x2
# Row subtraction gives x2=2; the first equation gives x1=1.
a,b=[[1,1],[1,2]],[3,5]
assert tuple(np.linalg.solve(a,b)) == solve_2x2(a,b)["solution"] == (1,2)
record.update(end_utc=datetime.now(timezone.utc).isoformat(),exit_code=r.returncode,
              stdout=r.stdout,stderr=r.stderr,supplemental_solution=[1,2],approval="pending")
print(json.dumps(record,indent=2))
sys.exit(r.returncode)
