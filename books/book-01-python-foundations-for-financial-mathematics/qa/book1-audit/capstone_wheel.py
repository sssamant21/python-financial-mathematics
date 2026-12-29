"""Build and exercise the cumulative teaching package offline from the Book 1 root."""

import csv, sys, tempfile, platform, importlib.metadata
from pathlib import Path
import audit as a

rows = {r["section"]: r for r in csv.DictReader((a.q / "sections.csv").open())}
with tempfile.TemporaryDirectory() as tmp, (a.q / "capstone_wheel.log").open(
    "w"
) as log:
    root = Path(tmp)
    project = root / "build"
    run = root / "consumer"
    for d in [project, run / "tests", run / "examples"]:
        d.mkdir(parents=True)
    print(platform.platform(), sys.version, file=log)
    for k in ["setuptools", "wheel", "pip", "numpy", "matplotlib", "mypy"]:
        print(k, importlib.metadata.version(k), file=log)

    def stage(label, args, cwd):
        rc, out = a.run(args, cwd, 180)
        print(label, args, rc, out.replace(tmp, "<tmp>"), file=log, flush=True)
        if rc:
            raise RuntimeError(f"{label}: {out[-1500:]}")
        return out

    total = 0
    for n in [3, *range(5, 16), 17]:
        r = rows[f"21.{n}"]
        p = Path(r["path"])
        if a.blob(p) != r["blob"]:
            raise ValueError(p)
        b = a.blocks(p.read_text())
        if n == 3:
            (project / "pyproject.toml").write_text(a.blocks(p.read_text(), "toml")[0])
            (project / "README.md").write_text(
                next(
                    x
                    for x in a.blocks(p.read_text(), "(?:markdown|md|text)")
                    if "Public entry point" in x
                )
            )
        if n == 17:
            for name, body in a.files_for(21, n, False, "", b).items():
                if name.startswith("financial_toolkit/"):
                    path = project / "src" / name
                    path.parent.mkdir(parents=True, exist_ok=True)
                    path.write_text(body)
            (run / "examples/integrated_case.py").write_text(b[0])
        (run / f"tests/test_s{n:02}.py").write_text(
            next(x for x in b if "def test_" in x)
        )
        total += int(r["tests_run"])
    stage(
        "wheel",
        [
            "-m",
            "pip",
            "wheel",
            "--no-cache-dir",
            "--no-build-isolation",
            "--no-deps",
            "--no-index",
            ".",
        ],
        project,
    )
    (artifact,) = project.glob("*.whl")
    stage(
        "install",
        [
            "-m",
            "pip",
            "install",
            "--no-index",
            "--no-deps",
            "--target",
            ".",
            str(artifact),
        ],
        run,
    )
    stage(
        "stdlib only",
        [
            "-S",
            "-c",
            'import financial_toolkit as f,sys;from pathlib import Path;assert Path(f.__file__).resolve().is_relative_to(Path.cwd().resolve());assert "matplotlib" not in sys.modules and "numpy" not in sys.modules;assert f.present_value(125.,.25,1)==100.',
        ],
        run,
    )
    stage("case", ["-m", "examples.integrated_case"], run)
    for flags in [[], ["-O"]]:
        out = stage(
            "tests", flags + ["-m", "unittest", "discover", "-s", "tests", "-v"], run
        )
        if f"Ran {total} tests" not in out or not out.strip().endswith("OK"):
            raise RuntimeError("suite incomplete")
    print(total)
