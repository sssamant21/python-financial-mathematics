"""Targeted editorial predicates and unchanged Python listing verification.
Usage: python check_editorial.py BASELINE_BOOK CANDIDATE_BOOK
"""
from pathlib import Path
import re, sys, hashlib
base, candidate = map(Path, sys.argv[1:3])

def files(root):
    return {int(p.name[3:5]): p.read_text() for p in (root/"chapter-11").glob("11.*.md")}
old, new = files(base), files(candidate)
assert len(old) == len(new) == 14
for i in sorted(old):
    extract = lambda s: re.findall(r"(?m)^\x60{3}python[^\n]*\n(.*?)^\x60{3}\s*$", s, re.S | re.M)
    a,b = extract(old[i]),extract(new[i])
    assert a == b, i
    print("UNCHANGED",i,len(a),hashlib.sha256("\0".join(a).encode()).hexdigest())
pred = {
 "11.2 feasible inverse loan inputs": lambda s: "requires a positive integer term" in s[2] and "at least L/n" in s[2],
 "11.2 APR-named helper scope": lambda s: "it is not a regulatory APR conversion" in s[2],
 "11.5 portable caption": lambda s: "<text " not in s[5],
 "11.8 ARM reset rule": lambda s: "index value and contractual margin" in s[8],
 "11.11 irregular cash-flow root limits": lambda s: "multiple roots or no admissible root" in s[11],
 "11.13 portable project workflow and limited runtime": lambda s: "<escape>" not in s[13] and "remaining acceptance limits" in s[13],
 "11.14 one-time extra numerical answer and source distinction": lambda s: "$57.42" in s[14] and "$9.74" in s[14] and "does not directly implement a one-time payment" in s[14],
 "all fourteen sections cite specific amortization source": lambda s: all("/pages/8-3-loan-amortization" in s[i] for i in s)
}
for label, f in pred.items():
    print(("PASS" if f(new) else "FAIL"),label)
print("EDITORIAL",sum(f(new) for f in pred.values()),"/",len(pred))
sys.exit(not all(f(new) for f in pred.values()))
