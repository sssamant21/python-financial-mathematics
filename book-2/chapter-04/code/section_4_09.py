"""Section 4.9 — Growth and Rate Conversion Explorer (standard library)."""
import argparse
import json
import math

from typing import TypedDict

from section_4_02 import finite as finite
import section_4_04 as rates


class PeriodicReport(TypedDict):
    convention: str
    principal: float
    nominal_annual_rate: float
    periods_per_year: int
    completed_periods: int
    years: float
    future_value: float
    recovered_present_value: float
    effective_annual_rate: float
    equivalent_continuous_annual_rate: float


class ContinuousReport(TypedDict):
    convention: str
    principal: float
    continuous_annual_rate: float
    years: float
    future_value: float
    recovered_present_value: float
    effective_annual_rate: float
    relative_fv_sensitivity_to_10bp: float | None
    exact_relative_fv_change_for_10bp: float | None


class ConversionReport(TypedDict):
    effective_annual_rate: float
    periods_per_year: int
    nominal_annual_rate: float
    continuous_annual_rate: float


def nonnegative(value: object, name: str) -> float:
    result = finite(value, name)
    if result < 0:
        raise ValueError(f"{name} must be nonnegative")
    return result


def frequency_value(value: object) -> int:
    return rates.positive_frequency(value)


def periods_value(value: object) -> int:
    return rates.periods_count(value)


def periodic_log_factor(nominal_rate: object, frequency: object, periods: object) -> float:
    return periods_value(periods) * rates._log_period(nominal_rate, frequency)


def _balances(p: float, log_factor: float) -> tuple[float, float]:
    factor = math.exp(log_factor)
    if factor == 0:
        raise OverflowError("growth factor underflow prevents present-value recovery")
    if not math.isfinite(factor):
        raise OverflowError("growth factor overflow")
    future = p * factor
    recovered = future / factor
    if not math.isfinite(future) or not math.isclose(recovered, p, rel_tol=1e-12, abs_tol=0):
        raise OverflowError("future value outside reliable present-value recovery range")
    return future, recovered


def periodic_result(principal: object, nominal_rate: object, frequency: object,
                    periods: object) -> PeriodicReport:
    p = nonnegative(principal, "principal")
    j = finite(nominal_rate, "nominal_rate")
    m, n = frequency_value(frequency), periods_value(periods)
    future, recovered = _balances(p, periodic_log_factor(j, m, n))
    return {
        "convention": "periodic",
        "principal": p,
        "nominal_annual_rate": j,
        "periods_per_year": m,
        "completed_periods": n,
        "years": n / m,
        "future_value": future,
        "recovered_present_value": recovered,
        "effective_annual_rate": rates.effective_annual_rate(j, m),
        "equivalent_continuous_annual_rate": rates.continuous_from_nominal(j, m),
    }


def continuous_result(principal: object, continuous_rate: object, years: object) -> ContinuousReport:
    p = nonnegative(principal, "principal")
    r = finite(continuous_rate, "continuous_rate")
    t = nonnegative(years, "years")
    future, recovered = _balances(p, r*t)
    shock = t * .001
    if p and t and not shock:
        raise OverflowError("relative sensitivity underflow")
    return {
        "convention": "continuous",
        "principal": p,
        "continuous_annual_rate": r,
        "years": t,
        "future_value": future,
        "recovered_present_value": recovered,
        "effective_annual_rate": rates.effective_from_continuous(r),
        "relative_fv_sensitivity_to_10bp": shock if p else None,
        "exact_relative_fv_change_for_10bp": math.expm1(shock) if p else None,
    }


def convert_result(effective_annual_rate: object, frequency: object) -> ConversionReport:
    ear = finite(effective_annual_rate, "effective_annual_rate")
    m = frequency_value(frequency)
    return {
        "effective_annual_rate": ear,
        "periods_per_year": m,
        "nominal_annual_rate": rates.nominal_from_effective(ear, m),
        "continuous_annual_rate": rates.continuous_from_effective(ear),
    }


def report_number(text: str) -> float:
    """Reject a nonzero decimal input that float conversion would erase."""
    value = float(text)
    if not math.isfinite(value):
        raise argparse.ArgumentTypeError("enter a finite number")
    if value == 0:
        # Only the digits before the exponent distinguish zero from underflow.
        coefficient = text.lower().partition("e")[0]
        if any(ch.isdecimal() and int(ch) != 0 for ch in coefficient):
            raise argparse.ArgumentTypeError("nonzero input rounds to zero as a float")
    return value


def parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="Growth and Rate Conversion Explorer. Rates are annual decimal fractions, time in years, amounts in currency units.")
    sub = p.add_subparsers(dest="mode", required=True)
    periodic = sub.add_parser("periodic")
    periodic.add_argument("--principal", type=report_number, required=True)
    periodic.add_argument("--nominal-rate", type=report_number, required=True)
    periodic.add_argument("--frequency", type=int, required=True)
    periodic.add_argument("--periods", type=int, required=True)
    continuous = sub.add_parser("continuous")
    continuous.add_argument("--principal", type=report_number, required=True)
    continuous.add_argument("--continuous-rate", type=report_number, required=True)
    continuous.add_argument("--years", type=report_number, required=True)
    convert = sub.add_parser("convert")
    convert.add_argument("--ear", type=report_number, required=True)
    convert.add_argument("--frequency", type=int, required=True)
    return p


def main(argv: list[str] | None = None) -> int:
    p = parser()
    args = p.parse_args(argv)
    result: PeriodicReport | ContinuousReport | ConversionReport
    try:
        if args.mode == "periodic":
            result = periodic_result(args.principal, args.nominal_rate,
                                     args.frequency, args.periods)
        elif args.mode == "continuous":
            result = continuous_result(args.principal, args.continuous_rate,
                                       args.years)
        else:
            result = convert_result(args.ear, args.frequency)
        print(json.dumps(result, indent=2, allow_nan=False))
        return 0
    except (ValueError, OverflowError, TypeError, ZeroDivisionError) as exc:
        p.error(str(exc))

if __name__ == "__main__":
    raise SystemExit(main())
