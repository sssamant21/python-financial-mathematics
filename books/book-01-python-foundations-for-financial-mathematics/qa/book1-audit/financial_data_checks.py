"""Run from Book 1 root after financial_data_review.py. Execute only trusted manuscript code."""

import csv
import math
import sys
import types
from collections import Counter
from fractions import Fraction
from pathlib import Path

import audit as a

tracker = a.q / "sections.csv"
rows = list(csv.DictReader(tracker.open()))
modules = {}
results = []
for row in rows:
    if row["section"].startswith("19."):
        i = int(row["section"][3:])
        p = Path(row["path"])
        if a.blob(p) != row["blob"]:
            raise RuntimeError(p)
        mod = types.ModuleType(f"financial_data{i}")
        sys.modules[mod.__name__] = mod
        exec(
            compile(max(a.blocks(p.read_text()), key=len), str(p), "exec"), mod.__dict__
        )
        modules[i] = mod

m = modules


def prior(section):
    row = next(r for r in rows if r["section"] == section)
    path = Path(row["path"])
    if a.blob(path) != row["blob"]:
        raise RuntimeError(path)
    mod = types.ModuleType("prior" + section)
    sys.modules[mod.__name__] = mod
    exec(
        compile(max(a.blocks(path.read_text()), key=len), str(path), "exec"),
        mod.__dict__,
    )
    return mod


from decimal import Decimal as D, localcontext, ROUND_UP, Underflow, Inexact
from datetime import date, datetime, timezone
from io import BytesIO
from zipfile import ZipFile
import openpyxl
import json, hashlib


def check(n, label, value, expected):
    if value != expected:
        raise AssertionError((n, label, value, expected))
    results.append((f"19.{n}", label, value, expected, "exact"))


def reject(n, label, fn, exc=ValueError):
    try:
        fn()
    except exc:
        check(n, label, exc.__name__, exc.__name__)
    else:
        raise AssertionError((n, label))


returns = prior("13.2")
timing = prior("15.13")
for i in range(1, 9):
    for start, end in [(100, 0), (100, 100), (80, 120), (100, 101.5), (110, 99)]:
        got = m[i].simple_return(D(str(start)), D(str(end)))
        check(
            i,
            f"13.2 return {start} to {end}",
            got,
            D(str(returns.simple_return(start, end))),
        )
    for bad in [D(0), D("-10"), D("NaN"), D("Infinity")]:
        reject(i, f"bad start {bad}", lambda: m[i].simple_return(bad, D(1)))
    with localcontext() as c:
        c.prec = 3
        c.rounding = ROUND_UP
        c.traps[Inexact] = True
        for delta in [-1, 1]:
            check(
                i,
                f"small move {delta}",
                m[i].simple_return(D(10**40), D(10**40 + delta)),
                D(f"{delta}e-40"),
            )
        check(i, "third", m[i].simple_return(D(3), D(4)), D("0." + "3" * 34))
text = a.blocks(next(Path("chapter-19").glob("19.02*")).read_text(), "csv")[0]
base = [
    dict(instrument="EXAMPLE", date=f"2026-01-0{k}", close=v, currency="USD")
    for k, v in [(5, "100.00"), (6, "101.50")]
]
for i, parser in [(1, m[1].parse_prices), (2, lambda t: m[2].parse_csv(t.encode()))]:
    for label, modified in [
        ("quoted comma", text.replace("EXAMPLE", '"EX,AMPLE"')),
        ("crlf", text.replace("\n", "\r\n")),
    ]:
        rec = parser(modified)
        check(i, label + " price", rec[-1]["close"], D("101.50"))
        check(
            i,
            label + " ID",
            rec[0]["instrument"],
            "EX,AMPLE" if label == "quoted comma" else "EXAMPLE",
        )
    for label, bad in [
        ("quote", text.rstrip()[:-3] + '"USD'),
        ("duplicate", text.replace("01-06", "01-05")),
        ("missing price", text.replace("101.50", "")),
        ("extra", text.replace("101.50", "101.50,1")),
    ]:
        reject(i, label, lambda: parser(bad))
check(
    2,
    "BOM",
    m[2].parse_csv(b"\xef\xbb\xbf" + text.encode()),
    m[2].parse_csv(text.encode()),
)
reject(2, "bad encoding", lambda: m[2].parse_csv(b"\xff"))
quote = dict(
    instrument="EXAMPLE",
    observation_date="2026-01-05",
    close="100.00",
    currency="USD",
    price_type="unadjusted_close",
)
encode = lambda obj: json.dumps(obj).encode()
for i, fn in [(3, lambda row: m[3].parse_record(encode(row))), (7, m[7].parse_record)]:
    check(i, "date", fn(quote)["observation_date"], date(2026, 1, 5))
    for key, value in [
        ("close", None),
        ("close", True),
        ("close", 0),
        ("currency", "EUR"),
        ("price_type", "adjusted"),
        ("observation_date", "2026-02-29"),
    ]:
        reject(i, f"{key} {value}", lambda: fn({**quote, key: value}))
reject(
    3,
    "duplicate key",
    lambda: m[3].parse_record(encode(quote).replace(b"{", b'{"close":"9",')),
)
for val in ["1e3", "1.001", "1000000", "-1", "0"]:
    reject(7, "price " + val, lambda: m[7].parse_record({**quote, "close": val}))
reject(7, "duplicate key", lambda: m[7].validate_unique([quote, quote]))


def workbook(last, stale):
    book = openpyxl.load_workbook(BytesIO(m[4].example_workbook()))
    sheet = book["Prices"]
    sheet.append(["EXAMPLE", "2026-01-07", last, "USD"])
    raw = BytesIO()
    book.save(raw)
    book.close()
    if not stale:
        return raw.getvalue()
    dest = BytesIO()
    with ZipFile(raw) as source, ZipFile(dest, "w") as out:
        for key in source.namelist():
            data = source.read(key)
            if key.endswith("/sheet1.xml"):
                assert b"A1:D4" in data
                data = data.replace(b"A1:D4", b"A1:D3")
            out.writestr(key, data)
    return dest.getvalue()


for stale in [False, True]:
    parsed = m[4].parse_workbook(workbook("102.25", stale))
    check(4, f"count stale={stale}", len(parsed), 3)
    check(4, f"price stale={stale}", parsed[-1]["close"], D("102.25"))
    for value in ["=50*2", None, True]:
        reject(
            4,
            f"cell {value} stale={stale}",
            lambda: m[4].parse_workbook(workbook(value, stale)),
        )
check(4, "midnight", m[4].parse_day(datetime(2026, 1, 1)), date(2026, 1, 1))
reject(4, "time", lambda: m[4].parse_day(datetime(2026, 1, 1, 12)))
calls = []


def fetch(cursor):
    calls.append(cursor)
    return m[5].mock_fetch(cursor)


check(5, "mock rows", m[5].collect_pages(fetch), m[2].parse_csv(text.encode()))
check(5, "cursor order", calls, [None, "p2"])
reject(
    5,
    "repeated page",
    lambda: m[5].collect_pages(
        lambda c: dict(records=[base[0]], next_cursor="x" if c is None else None)
    ),
)
reject(
    5,
    "cycle",
    lambda: m[5].collect_pages(
        lambda c: dict(records=[], next_cursor="b" if c == "a" else "a")
    ),
)
reject(5, "page limit", lambda: m[5].collect_pages(fetch, 1), RuntimeError)
batch = base + [base[1], {**base[0], "close": None}, {**base[0], "currency": "CAD"}]
for i, fn in [(6, m[6].validate_batch), (11, m[11].check_batch)]:
    audit = fn(batch)
    check(i, "accepted", len(audit["accepted"]), 2)
    check(i, "reject count", len(audit["rejected"]) if i == 6 else audit["rejected"], 3)
    check(i, "incomplete", audit["complete"], False)
    check(i, "empty policy", fn([])["complete"], i == 6)
check(11, "missing rate", m[11].check_batch(batch)["missing_close_rate"], 0.2)
check(11, "empty ratio", m[11].check_batch([])["missing_close_rate"], None)
for i, (value, expected) in enumerate(
    [
        (None, "null"),
        ("", "empty"),
        ("N/A", "source_missing"),
        (" ", "malformed"),
        ("NaN", "nonfinite"),
        ("0", "nonpositive"),
        (1, "invalid_type"),
        ("10", "valid"),
    ]
):
    check(8, f"case {i}", m[8].classify_close({"close": value})[0], expected)
check(8, "absent", m[8].classify_close({})[0], "missing_key")
check(8, "empty policy", m[8].classify_batch([])["complete"], True)
for i, fn in [(9, m[9].normalize_utc), (13, m[13].instant), (14, m[14].instant)]:
    for tz, hour in [("-04:00", 5), ("-05:00", 6)]:
        check(
            i,
            "fall-back " + tz,
            fn("2026-11-01T01:30:00" + tz),
            datetime(2026, 11, 1, hour, 30, tzinfo=timezone.utc),
        )
    for bad in [
        "2026-01-01T10:00:00",
        "2026-01-01T10:00:00+02:60",
        "2026-01-01T10:00:00+24:00",
        "2026-02-29T00:00:00Z",
        "0001-01-01T00:00:00+01:00",
    ]:
        reject(i, bad, lambda: fn(bad))
for available in ["11:59:59", "12:00:00", "12:00:01"]:
    stamp = "2026-05-01T" + available + "Z"
    cut = "2026-05-01T12:00:00Z"
    check(
        9,
        "15.13 " + stamp,
        m[9].available_by(stamp, cut),
        not timing.audit_asof(
            [(datetime.fromisoformat(cut), datetime.fromisoformat(stamp))]
        )[0],
    )
for name, divisor in [
    ("percent_to_decimal", 100),
    ("basis_points_to_decimal", 10000),
    ("cents_to_dollars", 100),
]:
    fn = getattr(m[10], name)
    for amount in ["-125", "0", "1", "12.3456", "10000"]:
        check(10, name + amount, Fraction(fn(amount)), Fraction(amount) / divisor)
    reject(10, "underflow " + name, lambda: fn("1e-1000026"), Underflow)
for amount, expected in [
    ("1.005", "1.00"),
    ("1.015", "1.02"),
    ("-1.025", "-1.02"),
    ("0.001", "0.00"),
]:
    check(10, "round " + amount, m[10].round_usd_cents(amount), D(expected))
check(10, "FX", m[10].convert_target_per_source("100", "1.05"), D(105))
check(10, "inverse", m[10].reciprocal("1.25"), D(".8"))
vintages = m[13].example_rows()
for datepart, expected in [
    ("01T12:00:59", None),
    ("01T12:01:00", 100),
    ("10T12:00:59", 100),
    ("10T12:01:00", 105),
]:
    rec = m[13].select_as_of(
        reversed(vintages), "EXAMPLE", "2026-03-31", "2026-05-" + datepart + "Z"
    )
    check(13, "revision " + datepart, rec["value"] if rec else None, expected)
reject(
    13,
    "tie",
    lambda: m[13].select_as_of(
        vintages + [vintages[-1]], "EXAMPLE", "2026-03-31", "2026-06-01T00:00:00Z"
    ),
)
for i, fn, raw in [
    (12, m[12].transform, encode(base)),
    (14, lambda r: m[14].run_pipeline(r, "2026-01-06T22:00:00Z"), m[14].example()),
]:
    output, meta = fn(raw)
    check(i, "return", json.loads(output)["simple_return"], "0.015")
    check(i, "input digest", meta["input_sha256"], hashlib.sha256(raw).hexdigest())
    check(i, "output digest", meta["output_sha256"], hashlib.sha256(output).hexdigest())
    check(i, "whitespace", fn(raw + b" ")[0], output)
    check(i, "precision", meta["decimal_precision"], 28)
    for precision in [3, 12, 45]:
        with localcontext() as ctx:
            ctx.prec = precision
            ctx.rounding = ROUND_UP
            ctx.traps[Inexact] = True
            out, _ = fn(raw.replace(b"100.00", b"99.00"))
            check(
                i,
                f"context {precision}",
                json.loads(out)["simple_return"],
                "0.02525252525252525252525252525",
            )
    for bad in [
        raw.replace(b"101.50", b"NaN"),
        raw.replace(b"01-06", b"01-05"),
        raw.replace(b"USD", b"EUR"),
        raw.replace(b'"close"', b'"close":"4","close"'),
    ]:
        reject(i, "invalid " + hashlib.sha256(bad).hexdigest()[:8], lambda: fn(bad))
    tiny = raw.replace(b"101.50", b"100." + b"0" * 39 + b"1")
    check(i, "small move", D(json.loads(fn(tiny)[0])["simple_return"]), D("1e-42"))
reject(
    14,
    "late by microsecond",
    lambda: m[14].run_pipeline(m[14].example(), "2026-01-06T21:59:59.999999Z"),
)
check(15, "decimal example", m[15].result, D(".015"))
check(
    15,
    "equivalence with project",
    m[15].result,
    D(json.loads(m[14].run_pipeline(m[14].example(), cut)[0])["simple_return"]),
)
counts = Counter(r[0] for r in results)
for row in rows:
    if row["section"] in counts:
        row.update(
            benchmarks=counts[row["section"]],
            math_finance="selected financial data checks only",
            sources="retrieved, see financial_data_sources.tsv",
        )
with (a.q / "financial_data_checks.csv").open("w", newline="") as out:
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(["section", "case", "observed", "reference", "comparison"])
    writer.writerows(results)
with tracker.open("w", newline="") as out:
    writer = csv.DictWriter(out, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print(
    len(results),
    sum(int(r["benchmarks"] or 0) for r in rows),
    Counter(r["strict"] for r in rows),
)
