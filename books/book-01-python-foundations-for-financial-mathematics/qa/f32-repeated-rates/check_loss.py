"""Reject incomplete producer output, including loss hidden by set(rate)."""
import json
import runpy
from pathlib import Path

ctx = runpy.run_path(str(Path(__file__).with_name("review.py")))
rows = ctx["rows"]
for omitted in ([2], [0, 3], [3, 4, 5]):
    damaged = [r for i, r in enumerate(rows) if i not in omitted]
    if omitted == [2]:
        assert {r[3] for r in damaged if r[1]=='A'} == {'0', '-0.1'}
    try:
        ctx["verify"](json.dumps(damaged))
    except ValueError as exc:
        assert "missing association" in str(exc)
    else:
        raise AssertionError(omitted)
ctx["verify"](json.dumps(rows))
print("Three incomplete producer outputs rejected; intact six-slot control accepted")
