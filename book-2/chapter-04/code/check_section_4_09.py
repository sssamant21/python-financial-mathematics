"""Reference checks for Section 4.9."""
from decimal import Decimal, localcontext
from pathlib import Path
import subprocess
import sys
from typing import Callable, ParamSpec
import json
import math
from section_4_09 import (
    finite, periodic_log_factor, periodic_result, continuous_result,
    convert_result)

P = ParamSpec("P")


def close(a: float | None, b: float, rel: float = 1e-11, absolute: float = 0) -> None:
    assert a is not None
    assert math.isclose(a, b, rel_tol=rel, abs_tol=absolute), (a, b)

def rejects(error: type[Exception], fn: Callable[P, object],
            *args: P.args, **kwargs: P.kwargs) -> None:
    try:
        fn(*args, **kwargs)
    except error:
        return
    raise AssertionError("expected " + error.__name__)

def launch(argv: list[str]) -> subprocess.CompletedProcess[str]:
    script = Path(__file__).with_name("section_4_09.py")
    return subprocess.run([sys.executable, "-B", str(script), *argv],
                          capture_output=True, text=True, timeout=10)


def run_cli(argv: list[str]) -> dict[str, object]:
    job = launch(argv)
    assert job.returncode == 0 and not job.stderr, job.stderr
    data = json.loads(job.stdout)
    assert isinstance(data, dict)
    return data


def check_schema(actual: dict[str, object], expected: object) -> None:
    assert isinstance(expected, dict) and actual == expected
    for key, value in actual.items():
        assert type(value) is type(expected[key])
        if isinstance(value, float):
            assert math.isfinite(value)


def run() -> None:
    if not __debug__:
        raise RuntimeError("Assertions required. Run without -O or -OO.")
    with localcontext() as ctx:
        ctx.prec = 100
        for m in (1, 2, 4, 12, 365):
            for text in ("-0.2", "-1e-16", "0", "1e-16", "0.05", "0.5"):
                factor = 1 + Decimal(text)
                report = convert_result(float(text), m)
                close(report["nominal_annual_rate"], float(m * (factor**(Decimal(1)/m) - 1)))
                close(report["continuous_annual_rate"], float(factor.ln()))
        monthly = Decimal("1.005")
        example = periodic_result(10000, .06, 12, 36)
        close(example["future_value"], float(10000 * monthly**36))
        close(example["effective_annual_rate"], float(monthly**12 - 1))
        close(example["equivalent_continuous_annual_rate"], float(12 * monthly.ln()))
        scenario = continuous_result(10000, .06, 3)
        close(scenario["effective_annual_rate"], float(Decimal(".06").exp()-1))
        close(scenario["future_value"], float(10000 * Decimal(".18").exp()))
        for sign in (-1, 1):
            shifted = continuous_result(10000, .06 + sign*.001, 3)
            change = shifted["future_value"] / scenario["future_value"] - 1
            close(change, float(Decimal(sign*3).scaleb(-3).exp() - 1))
            assert 0 < change - sign*.003 < .00000451
    for bad in (True, 1.5):
        rejects(TypeError, periodic_result, 100, .05, bad, 1)
        rejects(TypeError, periodic_result, 100, .05, 1, bad)
    for bad_float in (math.nan, math.inf, -math.inf):
        rejects(ValueError, periodic_result, bad_float, .05, 1, 1)
        rejects(ValueError, periodic_result, 100, bad_float, 1, 1)
        rejects(ValueError, continuous_result, bad_float, .05, 1)
        rejects(ValueError, continuous_result, 100, bad_float, 1)
        rejects(ValueError, continuous_result, 100, .05, bad_float)
        rejects(ValueError, convert_result, bad_float, 12)
    rejects(OverflowError, continuous_result, 1e-300, -1, 100)
    rejects(OverflowError, periodic_result, 1e-300, -.5, 1, 100)
    rejects(OverflowError, continuous_result, 1, -40, 1)
    rejects(OverflowError, periodic_result, 1, -50, 100, 1)
    for args in ("", "convert --ear .05", "convert --ear nan --frequency 12",
                 "convert --ear -1 --frequency 12",
                 "periodic --principal 1 --nominal-rate .1 --frequency 12 --periods 1.5",
                 "continuous --principal 100 --continuous-rate .1 --years -1",
                 "continuous --principal 1e-300 --continuous-rate -1 --years 100"):
        job = launch(args.split())
        assert job.returncode == 2 and not job.stdout
        assert "error:" in job.stderr and "Traceback" not in job.stderr
    for command in (
        "convert --ear=1e-999 --frequency 12",
        "continuous --principal=-1e-999 --continuous-rate .06 --years 3",
        "continuous --principal 1 --continuous-rate .06 --years=-1e-999",
        "continuous --principal 1 --continuous-rate=1e-999 --years 3",
        "periodic --principal 1 --nominal-rate=-1e-999 --frequency 12 --periods 1",
        "periodic --principal=1e-999 --nominal-rate .06 --frequency 12 --periods 1",
    ):
        job = launch(command.split())
        assert job.returncode == 2 and not job.stdout
        assert "nonzero input rounds to zero" in job.stderr
    exact_zero = run_cli("convert --ear=-0.000e-999 --frequency 12".split())
    assert exact_zero["effective_annual_rate"] == 0.0
    small = run_cli("convert --ear=-1e-16 --frequency 12".split())
    assert small["effective_annual_rate"] == -1e-16
    zero = run_cli("continuous --principal 0 --continuous-rate .06 --years 3".split())
    assert zero["relative_fv_sensitivity_to_10bp"] is None
    assert zero["exact_relative_fv_change_for_10bp"] is None
    close(continuous_result(100, -.02, 1.5)["future_value"], 100*math.exp(-.03))
    p = periodic_result(10000, 0.06, 12, 36)
    close(p["future_value"], 10000 * 1.005**36)
    close(p["recovered_present_value"], 10000)
    close(p["effective_annual_rate"], 1.005**12 - 1)
    c = continuous_result(10000, p["equivalent_continuous_annual_rate"], 3)
    close(c["future_value"], p["future_value"])
    close(c["recovered_present_value"], 10000)
    close(c["relative_fv_sensitivity_to_10bp"], 0.003)
    close(c["exact_relative_fv_change_for_10bp"], math.expm1(0.003))
    for m in (1, 2, 4, 12, 365):
        for ear in (-0.2, 0, 1e-12, 0.05, 0.5):
            rates = convert_result(ear, m)
            again = periodic_result(100, rates["nominal_annual_rate"], m, m)
            close(again["effective_annual_rate"], ear)
            close(again["equivalent_continuous_annual_rate"],
                  rates["continuous_annual_rate"])
    close(periodic_log_factor(0, 12, 0), 0)
    close(periodic_result(1000, 0, 12, 12)["future_value"], 1000)
    close(continuous_result(1000, -0.05, 2)["future_value"],
          1000 * math.exp(-0.1))
    cli = run_cli(["periodic", "--principal", "10000", "--nominal-rate",
                   "0.06", "--frequency", "12", "--periods", "36"])
    check_schema(cli, p)
    cli = run_cli(["continuous", "--principal", "1000",
                   "--continuous-rate", "0.05", "--years", "2"])
    check_schema(cli, continuous_result(1000, .05, 2))
    cli = run_cli(["convert", "--ear", "0.05", "--frequency", "12"])
    check_schema(cli, convert_result(.05, 12))
    rejects(ValueError, periodic_result, -100, 0.05, 12, 12)
    rejects(ValueError, periodic_result, 100, -1, 1, 1)
    rejects(ValueError, periodic_result, 100, 0.05, 0, 1)
    rejects(ValueError, periodic_result, 100, 0.05, 12, -1)
    rejects(ValueError, continuous_result, 100, 0.05, -1)
    rejects(ValueError, convert_result, -1, 12)
    rejects(TypeError, finite, True, "x")
    rejects(ValueError, finite, float("nan"), "x")
    print("PASS: Section 4.9 reference checks")

if __name__ == "__main__":
    run()
