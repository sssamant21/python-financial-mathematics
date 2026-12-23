"""Run in the Book 1 root on Python 3.12 with mypy installed."""

import audit as a
import tempfile, re, sys, csv
from pathlib import Path

print(sys.version.split()[0], a.importlib.metadata.version("mypy"))
with tempfile.TemporaryDirectory() as td:
    for r in csv.DictReader((a.q / "sections.csv").open()):
        if not r["section"].startswith("4."):
            continue
        s = Path(r["path"]).read_text()
        blocks = a.blocks(s)
        for src in blocks:
            compile(src, r["path"], "exec")
        files = a.files_for(
            4,
            int(r["section"].split("-")[0].split(".")[1]),
            "solutions" in r["section"],
            s,
            blocks,
        )
        if not files:
            assert r["section"] == "4.14"
            print("4.14 two exercise listings compiled, no standalone suite")
            continue
        with tempfile.TemporaryDirectory() as wd:
            path = Path(wd)
            for name, src in files.items():
                (path / name).write_text(src)
            for args in [
                ["-m", "unittest", "test_section"],
                ["-m", "mypy", "--strict", "--cache-dir", td, "."],
            ]:
                rc, out = a.run(args, path)
                print(r["section"], args[1], re.sub(" in [0-9.]+s", "", out).strip())
                if rc:
                    raise ValueError(out)
                if args[1] == "unittest":
                    assert "Ran " + r["tests_run"] + " tests" in out
            if "solutions" in r["section"]:
                p = path / "portfolio_holdings_manager.py"
                p.write_text(
                    p.read_text().replace(
                        "sorted(selected, key=holding_key)", "selected"
                    )
                )
                rc, out = a.run(["-m", "unittest", "test_section"], path)
                assert (
                    rc == 1 and "FAIL: test_18_scenario" in out and "failures=1" in out
                ), out
                print("Unsorted report detected by exercise 18")
