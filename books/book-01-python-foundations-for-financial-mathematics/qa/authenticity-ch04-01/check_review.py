"""Run the exact Section 4.1 listings, native tests, and independent probes."""
from datetime import date, datetime
from decimal import Context, Decimal, ROUND_DOWN, getcontext, localcontext
import hashlib
import io
from contextlib import redirect_stdout
from pathlib import Path
import re
import sys
import types
import unittest

source = Path(sys.argv[1]).read_text()
listings = re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$", source)
passed = failed = 0

def check(label, ok):
    global passed, failed
    if ok:
        passed += 1
    else:
        failed += 1
    print("PASS" if ok else "FAIL", label)

def expect(label, exception, fn):
    try:
        fn()
    except exception:
        check(label, True)
    except Exception as err:
        print("  unexpected:", type(err).__name__)
        check(label, False)
    else:
        print("  unexpectedly accepted")
        check(label, False)

check("three Python listings", len(listings) == 3)
for i, code in enumerate(listings, 1):
    compile(code, f"4.1 listing {i}", "exec")
    print("FENCE", i, hashlib.sha256(code.encode()).hexdigest())
    check(f"listing {i} compiled", True)
# The second introductory example deliberately builds upon the first.
ns = {}
exec(listings[0], ns)
check("named-field example", ns["payment"]["currency"] == "USD" and
      ns["payment"]["amount"].as_tuple() == Decimal("1000.00").as_tuple())
exec(listings[1], ns)
check("collection has two distinct IDs", [r["payment_id"] for r in ns["payments"]] == ["P001", "P002"])
check("collection preserves order", [r["amount"] for r in ns["payments"]] == [Decimal("1000"), Decimal("-250")])
check("list uses existing payment object", ns["payments"][0] is ns["payment"])

lab = types.ModuleType("structured_information_lab")
out = io.StringIO()
with redirect_stdout(out):
    exec(compile(listings[2], "structured_information_lab.py", "exec"), lab.__dict__)
check("silent module import", not out.getvalue())
validate, sample = lab.validate_payment, lab.sample_payment
loader = unittest.TestLoader()
def native(suite, label):
    sink = io.StringIO()
    result = unittest.TextTestRunner(stream=sink, verbosity=2).run(suite)
    check(label, result.wasSuccessful() and not result.skipped)
    if not result.wasSuccessful():
        print(sink.getvalue())
native(loader.loadTestsFromTestCase(lab.TestPaymentSchema), "six native methods together")
for method in loader.getTestCaseNames(lab.TestPaymentSchema):
    native(lab.TestPaymentSchema(method), f"native alone: {method}")

# Independent expected representation, ownership, domain and boundary checks.
src = sample()
result = validate(src)
check("fresh exact dict", type(result) is dict and result is not src)
check("all exact immutable field identities preserved", all(result[k] is src[k] for k in src))
check("all fields preserved", result == src)
result["payment_id"] = "P999"
check("editing output doesn't mutate source", src["payment_id"] == "P001")
check("sample calls create separate dictionaries", sample() is not sample())

def with_value(key, value):
    d = sample()
    d[key] = value
    return d

class TextSubclass(str): pass
class DecSubclass(Decimal): pass
class DateSubclass(date): pass
class DictSubclass(dict): pass
for key, values in (
    ("payment_id", [None, 1, TextSubclass("P001")]),
    ("amount", [None, "1000", 1000.0, 1000, True, DecSubclass("1000")]),
    ("currency", [None, TextSubclass("USD")]),
    ("payment_date", [None, "2027-01-15", datetime(2027,1,15), DateSubclass(2027,1,15)]),
    ("perspective", [None, TextSubclass("investor")]),
):
    for value in values:
        expect(f"{key} rejects {type(value).__name__}", TypeError, lambda k=key,v=value: validate(with_value(k,v)))
for key, values in (
    ("payment_id", ["", " \t\n"]),
    ("currency", ["usd", "JPY", " USD"]),
    ("perspective", ["borrower", "INVESTOR"]),
    ("amount", [Decimal(s) for s in ("NaN","sNaN","Infinity","-Infinity")]),
):
    for i, value in enumerate(values):
        expect(f"{key} domain case {i}", ValueError, lambda k=key,v=value: validate(with_value(k,v)))
for value in (None, [], (), "record", DictSubclass(sample())):
    expect(f"record rejects {type(value).__name__}", TypeError, lambda v=value: validate(v))
class ChangingDict(dict):
    calls=0
    def __getitem__(self, key):
        self.calls += 1
        if key == "amount":
            return Decimal("999")
        return super().__getitem__(key)
custom = ChangingDict(sample())
expect("dictionary subclass with custom lookup rejected", TypeError, lambda: validate(custom))
check("custom lookup not called", custom.calls == 0)
for key in src:
    bad = {k:v for k,v in src.items() if k!=key}
    expect(f"missing {key}", ValueError, lambda d=bad: validate(d))
expect("extra string field", ValueError, lambda: validate({**sample(), "unexpected": 1}))
expect("non-string field key", TypeError, lambda: validate({**sample(), 1: "wrong"}))
badkey = {TextSubclass(k) if k=="amount" else k:v for k,v in src.items()}
expect("string subclass key equivalent to required field rejected", TypeError, lambda: validate(badkey))
class Mimic:
    calls = 0
    def __hash__(self): return hash("amount")
    def __eq__(self, other):
        self.calls += 1
        return other == "amount"
fake = Mimic()
fake_key = {fake if k=="amount" else k:v for k,v in src.items()}
expect("equal non-string key rejected", TypeError, lambda: validate(fake_key))
check("non-string equality never called by validator", fake.calls == 0)

def snapshot(c):
    return (c.prec,c.rounding,c.Emin,c.Emax,c.capitals,c.clamp,dict(c.flags),dict(c.traps))
policy=Context(prec=2,rounding=ROUND_DOWN,Emin=-2,Emax=2,clamp=1)
for signal in policy.traps: policy.traps[signal]=True
for signal in policy.flags: policy.flags[signal]=True
with localcontext(policy) as c:
    before=snapshot(c)
    native(loader.loadTestsFromTestCase(lab.TestPaymentSchema), "six native methods under hostile Decimal context")
    for literal in ("0","-0.000","-250.25","1e10000","1e-10000"):
        value=Decimal(literal)
        rec=with_value("amount",value)
        got=validate(rec)
        check(f"valid exact unrounded amount {literal}", got["amount"] is value)
        check(f"valid amount context {literal}", getcontext() is c and snapshot(c)==before)
    for literal in ("NaN","sNaN","Infinity","-Infinity"):
        expect(f"nonfinite {literal} under hostile context", ValueError, lambda l=literal: validate(with_value("amount",Decimal(l))))
        check(f"nonfinite context {literal}", getcontext() is c and snapshot(c)==before)
    check("caller context fully preserved", getcontext() is c and snapshot(c)==before)
for currency in ("USD","EUR"):
    check(f"allowed currency {currency}", validate(with_value("currency",currency))["currency"]==currency)
p1,p2=sample(),sample()
p2["payment_id"]="P002"
check("separate events with equal amount/date", validate(p1)["payment_id"]!=validate(p2)["payment_id"] and p1["amount"]==p2["amount"] and p1["payment_date"]==p2["payment_date"])
check("row validator doesn't claim collection uniqueness", validate(p1)==validate(p1.copy()))
check("nonblank padded ID retained without normalization", validate(with_value("payment_id"," P001 "))["payment_id"]==" P001 ")
# Supplemental ownership illustration, not a public schema change.
nested={"items":[Decimal("1")]}
shallow=nested.copy();shallow["items"].append(Decimal("2"))
check("shallow copy shares nested mutable child", nested["items"]==[Decimal("1"), Decimal("2")])
print(f"TOTAL {passed}/{passed+failed}, failures={failed}")
sys.exit(bool(failed))
