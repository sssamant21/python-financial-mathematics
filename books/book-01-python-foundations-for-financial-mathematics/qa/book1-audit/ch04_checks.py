"""Run from the Book 1 directory after inspecting the chapter listings."""

import audit as a
import sys, types, itertools
from datetime import date, datetime
from decimal import Decimal as D, localcontext
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
mods = []
for i in range(1, 15):
    p = next(
        Path("chapter-04/solutions" if i == 14 else "chapter-04").glob(f"4.{i:02}*")
    )
    name = "portfolio_holdings_manager" if i == 13 else "m" + str(i)
    m = types.ModuleType(name)
    sys.modules[name] = m
    exec(max(a.blocks(p.read_text()), key=len), m.__dict__)
    mods.append(m)
(
    payment,
    flows,
    periods,
    index,
    ids,
    nested,
    active,
    ranking,
    schedule,
    enrich,
    frozen,
    views,
    manager,
    answers,
) = mods


def rejects(error, f, *args, **kwargs):
    try:
        f(*args, **kwargs)
    except error:
        return
    raise AssertionError(f)


x = payment.sample_payment()
rejects(
    TypeError, payment.validate_payment, dict(x, payment_date=datetime(2027, 1, 15))
)
assert payment.validate_payment(dict(x, amount=D("-0")))["amount"].is_signed()
assert flows.positive_cash_flows(list(map(D, ["-0", "1E-90", "-1", "2", "2"]))) == [
    D("1E-90"),
    2,
    2,
]
rejects(ValueError, flows.positive_cash_flows, [D(1), D("sNaN")])
gain = next(b for b in a.code(4, 3) if "def amount_and_gain" in b)
ns = {"Decimal": D}
exec(gain, ns)
assert ns["amount_and_gain"](D("125.25"), D("99.95")) == (D("99.95"), D("-25.30"))
assert periods.positive_period_flows([(1000, D(2)), (0, D(1)), (0, D(1))]) == [
    (1000, 2),
    (0, 1),
    (0, 1),
]
rejects(TypeError, periods.positive_period_flows, [(False, D(1))])
row = index.sample_payment()
rejects(ValueError, index.index_payments, [row, row])
assert len(index.index_payments([row, dict(row, payment_id=" P001")])) == 2
assert ids.reconcile_ids(["A", "B"], ["B", "C", "B"]) == dict(
    missing={"A"}, unexpected={"C"}, matched={"B"}, duplicate_received={"B"}
)
assert nested.flatten_portfolio(nested.sample_portfolio([])) == []
assert [
    r["quantity"]
    for r in nested.flatten_portfolio(
        nested.sample_portfolio(nested.sample_positions())
    )
] == [0, D("25.5")]
assert active.build_active_views(active.sample_positions())[1] == {
    "BOND-A": D("12.5"),
    "ETF-B": 3,
}
with localcontext() as ctx:
    ctx.prec = 2
    for order in itertools.permutations(ranking.sample_positions()):
        rows = ranking.ranked_positions(
            list(order), currency="USD", minimum=D(100), limit=2
        )
        assert [r["position_id"] for r in rows] == ["BETA", "ALPHA"]
s = schedule.sample_schedule()
for order in itertools.permutations(s["events"]):
    normal, bydate = schedule.normalize_schedule(dict(s, events=list(order)))
    assert [r["amount"] for r in normal["events"]] == [-1000, 0, 40, 1000]
    assert [r["event_id"] for r in bydate[date(2028, 1, 15)]] == ["E-2", "E-3"]
    assert bydate == answers.group_events(list(order))
    normal["events"][-1]["amount"] = None
    assert bydate[date(2028, 1, 15)][1]["amount"] == 1000
assert sum(r["amount"] for r in s["events"]) == 40
joined = enrich.enrich_portfolio(enrich.sample_catalog(), enrich.sample_portfolio())
assert [(r["quote_currency"], r["quantity"]) for r in joined["holdings"]] == [
    ("EUR", 0),
    ("USD", D("12.5")),
]
for order in itertools.permutations(answers.fixture()):
    rows = list(order)
    snap = frozen.capture_holdings(rows)
    new = frozen.replace_quantity(snap, "SEC-B", D(7))
    assert dict(snap)["SEC-B"] == 0 and dict(new)["SEC-B"] == 7
    assert (
        views.build_views(rows)
        == answers.views(rows)
        == (
            snap,
            {"SEC-A": D("12.5"), "SEC-B": 0, "SEC-C": 3},
            frozenset(["SEC-A", "SEC-B", "SEC-C"]),
        )
    )
    assert answers.at_least(rows, D(3)) == [
        r for r in rows if r["security_id"] != "SEC-B"
    ]
    assert [r["security_id"] for r in answers.id_report(rows)] == [
        "SEC-A",
        "SEC-B",
        "SEC-C",
    ]
cat = manager.sample_catalog()
p = manager.sample_portfolio()
for i, (op, sid, q, expected) in enumerate(
    [
        ("add", "SEC-C", D(3), [0, D("12.5"), 3]),
        ("replace", "SEC-A", D(20), [0, 20, 3]),
        ("remove", "SEC-B", None, [20, 3]),
    ],
    1,
):
    p = manager.apply_command(
        cat, p, operation=op, security_id=sid, quantity=q, next_snapshot_id=f"S{i}"
    )
    assert [r["quantity"] for r in p["holdings"]] == expected
assert answers.find_holding(cat, p, "SEC-A")["quantity"] == 20
rejects(ValueError, answers.find_holding, cat, p, "SEC-B")
print(
    "Passed Chapter 4 contract checks including 120 rankings, 24 schedules and 6 holdings orders."
)
