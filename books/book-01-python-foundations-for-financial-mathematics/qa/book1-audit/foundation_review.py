"""Run trusted Book 1 excerpts from the book root in disposable directories."""

import csv, json, re, sys, subprocess, tempfile, textwrap, os, platform
from pathlib import Path
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import audit as a

# These examples teach errors or deliberately examine None at runtime.
negative = {
    "s1_6_8": ["operator"],
    "s3_2_13": ["used-before-def"],
    "s3_3_15": ["misc"],
    "s3_4_3": ["func-returns-value"],
    "s3_4_5": ["func-returns-value"] * 3,
    "s3_4_6": ["return"],
    "s3_5_5": ["misc", "call-arg", "call-arg"],
    "s3_6_4": ["name-defined"],
    "s3_7_2": ["arg-type"],
    "s3_7_11": ["arg-type"] * 3,
}
exceptions = {
    "s1_6_8": "TypeError: unsupported operand type(s) for ^",
    "s1_8_7": "ZeroDivisionError: division by zero",
    "s3_2_13": "NameError: name 'show_balance'",
    "s3_3_15": "TypeError: future_value() got multiple values for argument 'present_value'",
    "s3_7_11": "TypeError: principal must be Decimal",
}


def selected(k):
    c, n = k.split(".")
    return (
        c in ("1", "2")
        or (c == "3" and (n == "15" or int(n.split("-")[0]) <= 12))
        or k == "4.14"
    )


def run():
    tracker = a.q / "sections.csv"
    rows = list(csv.DictReader(tracker.open()))
    context = json.loads((a.q / "foundation_context.json").read_text())
    owners = {}
    data = []
    with tempfile.TemporaryDirectory() as tmp, (a.q / "foundation.log").open(
        "w"
    ) as log:
        wd = Path(tmp)
        print(platform.platform(), sys.version, file=log)
        for r in rows:
            if not selected(r["section"]):
                continue
            p = Path(r["path"])
            s = p.read_text()
            blocks = a.blocks(s)
            if len(blocks) != int(r["python_fences"]):
                raise ValueError(p)
            html = subprocess.run(
                [
                    "pandoc",
                    "-f",
                    "gfm+tex_math_dollars",
                    "--mathjax",
                    "-t",
                    "html5",
                    str(p),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            if "<h1" not in html.stdout or html.stderr:
                raise ValueError((p, html.stderr))
            r.update(
                blob=a.blob(p),
                strict="pass" if blocks else "no code",
                diagnostics=(
                    "see foundation_blocks.csv"
                    if blocks
                    else "exercise sheet, zero Python fences"
                ),
            )
            for i, body in enumerate(blocks, 1):
                key = (
                    "s"
                    + r["section"].replace(".", "_").replace("-solutions", "s")
                    + "_"
                    + str(i)
                )
                owners[key] = r
                if key in ("s2_10_1", "s2_10_5"):
                    body = textwrap.indent(body, "    ")
                (wd / (key + ".py")).write_text(context.get(key, "") + body)
                if key in negative:
                    r["strict"] = "expected diagnostics"
        if len(owners) != 641 or set(context) - owners.keys():
            raise RuntimeError("inventory changed")
        for name, target in [
            ("s3_7_10", "type_hints_lab"),
            ("s3_10_1", "rate_discounting_lab"),
        ]:
            (wd / (target + ".py")).write_bytes((wd / (name + ".py")).read_bytes())
        print(a.run(["-m", "mypy", "--version"], wd), file=log)
        for cases in [sorted(owners.keys() - negative.keys()), sorted(negative)]:
            rc, out = a.run(
                [
                    "-m",
                    "mypy",
                    "--strict",
                    "--cache-dir",
                    "cache",
                    *[x + ".py" for x in cases],
                ],
                wd,
                timeout=160,
            )
            print(out, file=log, flush=True)
            if cases[0] in negative:
                actual = re.findall(
                    r"^(\w+)\.py:\d+: error: .*?  \[([\w-]+)\]$", out, re.M
                )
                expected = [(k, v) for k, vs in negative.items() for v in vs]
                if (
                    rc != 1
                    or Counter(actual) != Counter(expected)
                    or out.count(": error:") != len(expected)
                ):
                    raise RuntimeError(out)
            elif rc or "Success:" not in out:
                raise RuntimeError(out)

        def execute(k):
            proc = subprocess.run(
                [sys.executable, k + ".py"],
                cwd=wd,
                text=True,
                input="1\n" * 12,
                capture_output=True,
                timeout=30,
                env={
                    **os.environ,
                    "MPLBACKEND": "Agg",
                    "MPLCONFIGDIR": str(wd / "mpl"),
                    "PYTHONDONTWRITEBYTECODE": "1",
                    "OPENBLAS_NUM_THREADS": "1",
                    "PYTHONOPTIMIZE": "0",
                },
            )
            err = proc.stderr.strip().splitlines()
            if k in exceptions:
                if (
                    proc.returncode != 1
                    or not err
                    or not err[-1].startswith(exceptions[k])
                ):
                    raise RuntimeError(k, err)
            elif proc.returncode:
                raise RuntimeError(k, err)
            return k, proc.stdout.replace(tmp, "<work>"), proc.returncode

        with ThreadPoolExecutor(4) as pool:
            for k, out, rc in pool.map(execute, owners):
                print(k, "exit", rc, exceptions.get(k, ""), out.strip(), file=log)
                data.append(
                    [
                        owners[k]["section"],
                        k,
                        (
                            "fixture"
                            if k in context
                            else (
                                "lab import"
                                if k in ("s3_7_11", "s3_10_2")
                                else "as printed"
                            )
                        ),
                        ",".join(negative.get(k, [])) or "pass",
                        exceptions.get(k, "exit 0"),
                    ]
                )
    with (a.q / "foundation_blocks.csv").open("w") as h:
        w = csv.writer(h, lineterminator="\n")
        w.writerow(["section", "listing", "setup", "strict", "runtime"])
        w.writerows(data)
    with tracker.open("w") as h:
        w = csv.DictWriter(h, fieldnames=rows[0], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(Counter(r["strict"] for r in rows), Counter(x[2] for x in data))


if __name__ == "__main__":
    run()
