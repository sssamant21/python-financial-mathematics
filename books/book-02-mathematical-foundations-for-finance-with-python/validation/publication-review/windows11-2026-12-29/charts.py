"""Run the two Book 1 chart suites, including both CSV line endings, on a trusted tree."""

from pathlib import Path
import sys, os, tempfile, subprocess

sys.path.insert(0, str(Path("qa/book1-audit").resolve()))
import audit

for i, sep in [(1, "LF"), (13, "LF"), (13, "CRLF")]:
    source = next(Path("chapter-08").glob(f"8.{i:02}-*.md")).read_text(encoding="utf-8")
    files = audit.files_for(8, i, False, source, audit.blocks(source))
    with tempfile.TemporaryDirectory() as td:
        for name, body in files.items():
            if name.endswith(".csv") and sep == "CRLF":
                body = body.replace("\n", "\r\n")
            (Path(td) / name).write_bytes(body.encode())
        r = subprocess.run(
            [sys.executable, "-m", "unittest", "discover"],
            cwd=td,
            env={**os.environ, "MPLBACKEND": "Agg", "OPENBLAS_NUM_THREADS": "1"},
            capture_output=True,
            text=True,
        )
        print(i, sep, r.stderr, flush=True)
        r.check_returncode()
        if i == 1:
            subprocess.run(
                [
                    sys.executable,
                    "-c",
                    """import numpy as np
from contextlib import nullcontext
from test_section import build_figure
with np.errstate(all='ignore'):
    np.errstate=lambda **kw:nullcontext()
    try:
        build_figure(np.array([0,1,2]),np.array([[1.],[1e-15],[1e292]]),('A',))
    except ValueError as exc:
        if 'percentage' not in str(exc):raise
    else:raise RuntimeError('overflow went undetected')
print('Chart overflow rejected without a signal')""",
                ],
                cwd=td,
                check=True,
            )
