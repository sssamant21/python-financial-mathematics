"""Replay the trusted chapter labs, strict checks, suites and mutations from Book 1."""

import ast, csv, sys, subprocess, tempfile, re
from pathlib import Path
import audit as a

q = a.q
tracker = q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
comp = "3.15-solutions"
doc = {r["section"]: Path(r["path"]) for r in rows if r["section"].startswith("3.")}
impl, tests, demo = a.code(3, 14)
files = {
    "reproducibility_lab": a.code(3, 12)[-1],
    "test_financial_functions": a.code(3, 13)[0],
    "financial_functions": impl,
    "test_function_library": tests,
    "demo_function_library": demo,
    "chapter03_solutions": a.blocks(doc[comp].read_text())[0],
}
suites = {
    "3.13": ("test_financial_functions", 12),
    "3.14": ("test_function_library", 12),
    comp: ("chapter03_solutions", 7),
}


def call(*args, fail=False):
    p = subprocess.run(
        [sys.executable, "-B", *args],
        cwd=root,
        text=True,
        capture_output=True,
        timeout=90,
    )
    output = (p.stdout + p.stderr).replace(str(root), "<lab>")
    print(*args, file=log)
    print(output, file=log)
    if p.returncode != int(fail):
        raise RuntimeError(output[:600])
    return output


with tempfile.TemporaryDirectory() as tmp, (q / "ch03_suites.log").open("w") as log:
    root = Path(tmp)
    print(sys.version, file=log)
    for name, body in files.items():
        (root / (name + ".py")).write_text(body)
    for ver in ["3.10", "3.12"]:
        call(
            "-m",
            "mypy",
            "--strict",
            "--python-version",
            ver,
            *[n + ".py" for n in files],
        )
    for key, (name, count) in suites.items():
        result = call("-m", "unittest", "-v", name)
        if f"Ran {count} tests" not in result or not result.strip().endswith("OK"):
            raise ValueError(key)
        names = [
            name + "." + c.name + "." + m.name
            for c in ast.parse(files[name]).body
            if isinstance(c, ast.ClassDef)
            for m in c.body
            if isinstance(m, ast.FunctionDef) and m.name.startswith("test_")
        ]
        if len(names) != count:
            raise ValueError(names)
        for case in names:
            if "Ran 1 test " not in call("-m", "unittest", case):
                raise ValueError(case)
    for module, test, wrong in [
        (
            "reproducibility_lab",
            "test_financial_functions.TestPresentValue.test_known_values",
            "156.25",
        ),
        (
            "financial_functions",
            "test_function_library.TestFunctionLibrary.test_known_valuations",
            "146.41",
        ),
    ]:
        p = root / (module + ".py")
        if files[module].count("result = future_amount / growth") != 1:
            raise ValueError(module)
        p.write_text(
            files[module].replace(
                "result = future_amount / growth", "result = future_amount * growth"
            )
        )
        msg = call("-m", "unittest", test, fail=True)
        if "AssertionError" not in msg or wrong not in msg:
            raise ValueError(msg)
        p.write_text(files[module])
        call("-m", "unittest", test)
    expected = (
        doc["3.14"]
        .read_text()
        .split("Expected demo output:")[1]
        .split("```text")[1]
        .split("```")[0]
        .strip()
    )
    if call("demo_function_library.py").strip() != expected:
        raise ValueError("demo")
    result = call("-m", "unittest", *(s[0] for s in suites.values()))
    if "Ran 31 tests" not in result:
        raise ValueError(result)
    for r in rows:
        k = r["section"]
        if k in suites:
            r.update(
                blob=a.blob(doc[k]),
                strict="pass",
                test_status="pass",
                tests_run=suites[k][1],
            )
with tracker.open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0])
    w.writeheader()
    w.writerows(rows)
print(
    "31 suite methods together and individually, both mutations detected, demo matched"
)
