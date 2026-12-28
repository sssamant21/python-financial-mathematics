"""Package an already validated directory. Arguments: site path and new ZIP path."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo
from hashlib import sha256
import sys

root = Path(sys.argv[1])
out = Path(sys.argv[2])
if out.resolve().is_relative_to(root.resolve()):
    raise ValueError("Choose an output outside the site")
files = {
    p.relative_to(root).as_posix(): p.read_bytes()
    for p in sorted(root.rglob("*"))
    if p.is_file()
}
files[
    "START-HERE.txt"
] = b"""BOOK 2   /   MATHEMATICAL FOUNDATIONS FOR FINANCE WITH PYTHON
Private review candidate 01   /   28 December 2026

Extract this entire folder. Open index.html in a current browser with MathML
support. MASTER-TOC.html lists all 215 lessons. Keep the subfolders together.
The book, code and sample data work offline. Bibliography and additional
review records linked to the repository require network access.

Use Tab to find Skip to content. Press Enter to activate links or expand
On this page. Swipe or use the left and right arrow keys in focused wide
formulas, code and tables. Open the Chapter 3 graph separately for zoom.

Examples use Python 3.12 and some require NumPy. The original commands
describe the repository layout. For a chapter script, open its code folder
and run python followed by the script name. Commands that use the full
repository, source manuscripts or Git history require a checkout instead.

This educational draft has no publication approval. See the book index
for attribution, review scope and corrections.
"""
files["SHA256SUMS.txt"] = "".join(
    f"{sha256(data).hexdigest()}  {name}\n" for name, data in files.items()
).encode()
with ZipFile(out, "x", compression=ZIP_DEFLATED) as z:
    for path, data in files.items():
        z.writestr(
            ZipInfo(path, (2026, 12, 28, 0, 0, 0)),
            data,
            compress_type=ZIP_DEFLATED,
            compresslevel=9,
        )
with ZipFile(out) as z:
    if z.testzip() or any(z.read(name) != data for name, data in files.items()):
        raise ValueError("Failed verification")
print(len(files), out.stat().st_size, sha256(out.read_bytes()).hexdigest())
