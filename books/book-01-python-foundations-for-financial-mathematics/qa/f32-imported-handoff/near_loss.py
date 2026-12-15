"""Positive start/end imply a strictly positive remaining wealth factor."""
import json, runpy
from fractions import Fraction
from pathlib import Path

h = runpy.run_path(str(Path(__file__).with_name("interval_link.py")))
for n in (15, 17, 30):
    a, b = h["first"]
    rows = [dict(a, close="1"), dict(b, close="0." + "0"*(n-1) + "1")]
    expected = Fraction(1, 10**n) - 1
    data, _ = h["ctx"]["project"]["run_pipeline"](json.dumps(rows).encode(), "2026-01-10T22:00:00Z")
    reported = Fraction(json.loads(data)["simple_return"])
    print(n, "source exact:", reported == expected, "consumer rate:", float(reported))
    assert (reported == expected) == (n != 30)
    if n == 15:
        assert h["link"]([rows]) == float(expected)
    else:
        try:
            result = h["link"]([rows])
        except ValueError as exc:
            assert str(exc) == "positive ending wealth lost at handoff"
        else:
            raise AssertionError(f"positive ending wealth reported as return {result}")
