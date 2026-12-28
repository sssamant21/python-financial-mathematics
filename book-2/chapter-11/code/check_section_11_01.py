"""Independent reference checks for Book 02 Section 11.1."""
import math
from collections.abc import Callable
from dataclasses import FrozenInstanceError
from itertools import permutations, product
from section_11_01 import LabeledVector,finite,market_values,assessment

if not __debug__:
    raise RuntimeError("Run checks without -O or -OO")


def rejects(exc: type[Exception], fn: Callable[..., object], *args: object) -> None:
    try:
        fn(*args)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def check_orders() -> None:
    prices = {"ALPHA": 100, "BETA": 50, "GAMMA": 25}
    for quantities in ((2, 4, 10), (-2, 0, 10), (0, 0, 0)):
        holdings = dict(zip(prices, quantities, strict=True))
        expected = {key: prices[key] * holdings[key] for key in prices}
        for left, right in product(permutations(prices), repeat=2):
            p = LabeledVector(left, [prices[k] for k in left], "USD/share")
            q = LabeledVector(right, [holdings[k] for k in right], "shares")
            result = market_values(p, q)
            assert result.labels == left and result.unit == "USD" and result.axis == "asset"
            assert dict(zip(result.labels, result.values, strict=True)) == expected
            assert q.align(left).align(right) == q
            assert p.labels == left and q.labels == right


def check_inputs() -> None:
    keys, amounts = ["A", "B"], [1, 2]
    q = LabeledVector(keys, amounts, "shares")
    keys.reverse()
    amounts.clear()
    assert q.labels == ("A", "B") and q.values == (1, 2)
    rejects(FrozenInstanceError, setattr, q, "unit", "USD")
    for raw in ("AB", {"A", "B"}, {"A": 1, "B": 2}, b"AB"):
        rejects(TypeError, LabeledVector, raw, (1, 2), "shares")
        rejects(TypeError, q.align, raw)
    for raw_values in (b"12", bytearray(b"12"), memoryview(b"12"), {1, 2}, "12"):
        rejects(TypeError, LabeledVector, q.labels, raw_values, "shares")
    for target in (("A", "A"), ("A",), ("A", "B", "C"), ("A", "b"), ("A", " ")):
        rejects(ValueError, q.align, target)
    rejects(ValueError, market_values, LabeledVector(q.labels, (2, 3), "USD/share", "time"), q)
    rejects(ValueError, market_values, LabeledVector(q.labels, (2, 3), "EUR/share"), q)
    rejects(ValueError, market_values, LabeledVector(q.labels, (2, 1e308), "USD/share"), q)
    price = LabeledVector(("A",), (math.ulp(0.0),), "USD/share")
    rejects(ValueError, market_values, price, LabeledVector(("A",), (0.5,), "shares"))
    assert market_values(price, LabeledVector(("A",), (1,), "shares")).values == price.values


def run() -> None:
    check_orders()
    check_inputs()
    p=LabeledVector(("ALPHA","BETA","GAMMA"),(100,50,25),"USD/share")
    q=LabeledVector(("GAMMA","ALPHA","BETA"),(10,2,4),"shares")
    assert q.align(p.labels).values==(2,4,10)
    assert q.labels==("GAMMA","ALPHA","BETA")
    values=market_values(p,q)
    assert values.values==(200,200,250)
    assert math.fsum(values.values)==650
    assert sum(a*b for a,b in zip(p.values,q.values))==1200
    assert q.align(("BETA","GAMMA","ALPHA")).values==(4,10,2)
    rejects(ValueError,LabeledVector,("A","A"),(1,2),"USD")
    rejects(ValueError,LabeledVector,("A","B"),(1,),"USD")
    rejects(ValueError,LabeledVector,("A",),(float("nan"),),"USD")
    rejects(TypeError,finite,True,"value")
    rejects(ValueError,q.align,("GAMMA","ALPHA","DELTA"))
    rejects(ValueError,market_values,p,LabeledVector(("ALPHA","BETA","GAMMA"),(2,4,10),"USD"))
    report=assessment()
    assert report["quantity_metadata"] == {"axis":"asset","prices":"USD/share",
        "holdings":"shares","positions":"USD","portfolio_total":"USD"}
    assert report["price_labels"] == p.labels and report["holdings_source_labels"] == q.labels
    assert report["aligned_holdings"] == (2, 4, 10)
    assert report["position_values"] == {"ALPHA": 200, "BETA": 200, "GAMMA": 250}
    assert report["independent_review_completed"] is False
    assert report["portfolio_total_USD"]==650
    assert report["invalid_positional_total_USD"]==1200
    assert report["runtime_certified"] is False
    print("PASS: Section 11.1 independent reference checks")

if __name__=="__main__":
    run()
