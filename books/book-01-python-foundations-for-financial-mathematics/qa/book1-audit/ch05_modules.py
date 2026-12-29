"""Run from Book 1 on Python 3.12 with mypy installed."""

from pathlib import Path
import tempfile, sys, csv, re
import audit as a

if not __debug__:
    raise RuntimeError("Do not disable assertions")
rows = {
    r["section"]: r
    for r in csv.DictReader((a.q / "sections.csv").open())
    if r["section"].startswith("5.")
}
for r in rows.values():
    blocks = a.blocks(Path(r["path"]).read_text())
    assert len(blocks) == int(r["python_fences"])
    for b in blocks:
        compile(b, r["path"], "exec")
print(sys.version.split()[0], "mypy", a.importlib.metadata.version("mypy"))
with tempfile.TemporaryDirectory() as cache:
    for n in [1, 2, 3, 4, 5, 9]:
        row = rows[f"5.{n}"]
        s = Path(row["path"]).read_text()
        files = a.files_for(5, n, False, s, a.blocks(s))
        with tempfile.TemporaryDirectory() as wd:
            root = Path(wd)
            for name, src in files.items():
                p = root / name
                p.parent.mkdir(exist_ok=True, parents=True)
                p.write_text(src)
            target = (
                "tests.test_section"
                if "tests/test_section.py" in files
                else "test_section"
            )
            for args in [
                ["-m", "unittest", "-v", target],
                ["-m", "mypy", "--strict", "--cache-dir", cache, "."],
            ]:
                rc, out = a.run(args, root)
                print(row["section"], args[1], rc, out.strip(), sep="\n")
                assert rc == 0
                if args[1] == "unittest":
                    assert "Ran " + row[
                        "tests_run"
                    ] + " tests" in out and out.strip().endswith("OK")
