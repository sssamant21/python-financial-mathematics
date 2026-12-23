"""Independent contract checks on the Book 1 teaching code. Run without -O."""

from pathlib import Path
from datetime import date
from decimal import Decimal, localcontext, ROUND_DOWN, Inexact
import json, random, types, sys, itertools
import audit as a

if not __debug__:
    raise RuntimeError("Do not disable assertions")


def module(n, needle):
    m = types.ModuleType("example" + str(n))
    sys.modules[m.__name__] = m
    m.__file__ = "lesson.py"
    exec(next(b for b in a.code(5, n) if needle in b), m.__dict__)
    return m


class Hidden(list):
    def __iter__(self):
        return iter([])


class Row(dict):
    pass


class Key(str):
    pass


def reject(fn, arg):
    try:
        fn(arg)
    except TypeError:
        return
    raise AssertionError("Expected TypeError")


for i in (1, 5, 9):
    m = module(i, "def capture_holdings" if i != 9 else "def active_ids")
    f = m.active_ids if i != 5 else m.capture_holdings
    row = dict(security_id="A", quantity="1" if i == 9 else Decimal(1))
    assert f([row])
    reject(f, Hidden([{}]))
    reject(f, [Row(row)])
    reject(f, [{Key(k): v for k, v in row.items()}])
wire = module(3, "def parse_schedule")
util = module(4, "def normalize_schedule")
for events in itertools.permutations(wire.wire_schedule()["events"]):
    w = dict(wire.wire_schedule(), events=events)
    s = wire.parse_schedule(json.dumps(w))
    assert sum(row["amount"] for row in s["events"]) == 40
    assert [
        r["event_id"] for r in util.events_on_or_after(s, date(2028, 2, 29))["events"]
    ] == ["E1", "E2"]
reject(util.normalize_schedule, Row(s))
reject(util.normalize_schedule, dict(s, events=Hidden([{}])))
reject(util.normalize_schedule, dict(s, events=[Row(s["events"][0])]))
reject(util.normalize_schedule, {Key(k): v for k, v in s.items()})
print("13 container and key rejections, six cross-section schedule permutations passed")
cfg = b'{"currency":"USD","scale":"0.01","rounding":"ROUND_HALF_EVEN"}'
rng = random.Random(512)
cases = [[v] for v in range(1000)] + [
    [10000000000] * 1000,
    [100050, 200050],
    [9999999999] * 1000,
]
cases.extend(
    [
        [rng.randrange(10000000001) for _ in range(rng.randint(1, 32))]
        for _ in range(100)
    ]
)


def payload(values):
    return json.dumps(
        [
            dict(id=str(k), currency="USD", amount=f"{v//10000}.{v%10000:04d}")
            for k, v in enumerate(values)
        ]
    ).encode()


for n in (11, 12):
    m = module(n, "def analyze")
    with localcontext() as ctx:
        ctx.prec = 2
        ctx.rounding = ROUND_DOWN
        ctx.traps[Inexact] = True
        ctx.clear_flags()
        for values in cases:
            cents, tail = divmod(sum(values), 100)
            cents += int(tail > 50 or (tail == 50 and cents % 2 == 1))
            expected = f"{cents//100}.{cents%100:02d}"
            result = m.analyze(payload(values), cfg)
            assert result["total"] == expected and result["count"] == len(values)
        assert ctx.prec == 2 and not any(ctx.flags.values())
    print(n, len(cases), "integer-reference totals passed")
    for mode, amount, wrong in [
        ("ROUND_HALF_UP", 10050, "1.01"),
        ("ROUND_DOWN", 10150, "1.01"),
    ]:
        src = next(b for b in a.code(5, n) if "def analyze" in b)
        exec(
            src.replace("rounding=ROUND_HALF_EVEN", "rounding=" + repr(mode)),
            m.__dict__,
        )
        assert m.analyze(payload([amount]), cfg)["total"] == wrong
        print(n, mode, "produces incorrect tie result", wrong)
