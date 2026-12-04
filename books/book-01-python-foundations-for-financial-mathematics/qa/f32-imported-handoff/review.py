"""Carry verified, reordered Section 2.12 JSON results into the Section 10.10 listing."""
import json, math, re, runpy
from pathlib import Path

qa = Path(__file__).resolve().parents[1]
ctx = runpy.run_path(str(qa/"f32-repeated-rates/review.py"))
payload = json.dumps(ctx["rows"][::-1]).encode()
ctx["verify"](payload)
document = next(qa.parent.glob("chapter-10/10.10-*.md"))
source, = [s for s in re.findall(r"(?:```|~~~)python\n(.*?)\n(?:```|~~~)",document.read_text(),re.S) if "def value_at(" in s]
env = {"__name__":"source_handoff"}
exec(compile(source,str(document),"exec"),env)
# Continue each scenario for one more year with a 10-unit end-of-year deposit.
# Positive cases: 130+10 or 110+10. At -10%, 100*.9+10 stays 100.
expected = {"A":[140,100,140], "B":[120,100,120]}
for day,identity,slot,rate,year,balance,outcome in json.loads(payload):
    # Explicit text-to-binary64 bridge; section 10.10 has no scenario schema.
    got = env["fv"]([(0,float(balance)),(1,10)],float(rate),1)
    assert math.isclose(got,expected[identity][slot],rel_tol=0,abs_tol=1e-12)
print("Six reordered Section 2.12 rows continued through Section 10.10")
