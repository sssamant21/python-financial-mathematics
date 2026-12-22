"""Execute exact listings and independent reconciliation/representation tests."""
from pathlib import Path
from collections import Counter
from contextlib import redirect_stdout, redirect_stderr
from itertools import product
import hashlib
import io
import re
import sys
import types
import unittest

source = Path(sys.argv[1]).read_text()
blocks = re.findall(r"(?ms)^\x60\x60\x60python[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$", source)
assert len(blocks) == 5
print(sys.version, sys.platform)
for i, code in enumerate(blocks):
    compile(code, f"listing-{i+1}", "exec")
    print("COMPILE", i+1, hashlib.sha256(code.encode()).hexdigest())
scope = {}
for i, code in enumerate(blocks[:3]):
    exec(code, scope)
    print("EXEC", i+1)
module = types.ModuleType("sets_lab")
sys.modules[module.__name__] = module
capture = io.StringIO()
with redirect_stdout(capture), redirect_stderr(capture):
    exec(blocks[3], module.__dict__)
assert not capture.getvalue()
exec(blocks[4], {})
print("EXEC 5; lab import silent")
loader = unittest.defaultTestLoader
suite = loader.loadTestsFromModule(module)
assert suite.countTestCases() == 6
result = unittest.TextTestRunner(stream=sys.stdout, verbosity=2).run(suite)
assert result.wasSuccessful()
for method in loader.getTestCaseNames(module.TestIdentifierSets):
    result = unittest.TestResult()
    module.TestIdentifierSets(method).run(result)
    assert result.wasSuccessful(), method
print("NATIVE 6 together and individually")

reconcile = module.reconcile_ids
passed = failed = 0

def check(name, test):
    global passed, failed
    try:
        assert test(), name
    except Exception as exc:
        failed += 1
        print("FAIL", name, repr(exc))
    else:
        passed += 1

def raises(kind, a, b):
    try:
        reconcile(a, b)
    except kind:
        return True
    return False

def oracle(a, b):
    ac, bc = Counter(a), Counter(b)
    return {
        "missing": {k for k in ac if bc[k] == 0},
        "unexpected": {k for k in bc if ac[k] == 0},
        "matched": {k for k in ac if bc[k] > 0},
        "duplicate_received": {k for k, n in bc.items() if n > 1},
    }

def valid(a,b):
    before_a, before_b = a[:], b[:]
    r = reconcile(a,b)
    if r != oracle(a,b) or a != before_a or b != before_b:
        return False
    if any(type(group) is not set for group in r.values()):
        return False
    if len({id(g) for g in r.values()}) != 4:
        return False
    if r["missing"] & r["matched"] or r["unexpected"] & r["matched"]:
        return False
    if r["missing"] | r["matched"] != set(a) or r["unexpected"] | r["matched"] != set(b):
        return False
    if not r["duplicate_received"] <= set(b):
        return False
    again = reconcile(a,b)
    r["missing"].add("SENTINEL")
    return a == before_a and b == before_b and again == oracle(a,b) and all(
        "SENTINEL" not in r[key] for key in ("matched","unexpected","duplicate_received")
    )

alphabet = ("A","B","a"," A ")
expected = [list(x) for n in range(4) for x in product(alphabet, repeat=n) if len(set(x)) == n]
received = [list(x) for n in range(5) for x in product(alphabet, repeat=n)]
for a in expected:
    for b in received:
        check(f"oracle {a!r} {b!r}", lambda: valid(a,b))
print("GRID", len(expected), len(received), len(expected)*len(received))
for a in (["A","A"],["A","B","A"],[" A "," A "]):
    check(f"duplicate expected {a}", lambda: raises(ValueError,a,[]))
class Text(str):
    pass
for invalid in (None, "A", ("A",), {"A"}, {"A":1}, frozenset({"A"}), iter(["A"])):
    for side in range(2):
        check(f"container {type(invalid).__name__} side={side}", lambda: raises(TypeError,invalid,[]) if side==0 else raises(TypeError,[],invalid))
for invalid in (1, True, 1.0, b"A", None, [], {}, Text("A")):
    for side in range(2):
        check(f"element {type(invalid).__name__} side={side}", lambda: raises(TypeError,[invalid],[]) if side==0 else raises(TypeError,[],[invalid]))
for invalid in ("", " ", "\t\r\n", "\u00a0"):
    for side in range(2):
        check(f"blank {invalid!r} side={side}", lambda: raises(ValueError,[invalid],[]) if side==0 else raises(ValueError,[],[invalid]))

class Hidden(list):
    def __iter__(self):
        return iter(["A"])
class Mutating(list):
    def __iter__(self):
        self.append("INJECTED")
        return super().__iter__()
class Plain(list):
    pass
for cls in (Hidden, Mutating, Plain):
    for side in range(2):
        def boundary():
            values = cls([1] if cls is Hidden else ["A"])
            before = list.copy(values)
            rejected = raises(TypeError,values,[]) if side==0 else raises(TypeError,[],values)
            return rejected and list.copy(values) == before
        check(f"exact list {cls.__name__} side={side}", boundary)
# Short prompts: 1 constructors, 2 directional differences, 3 repeated unexpected,
# 4 absent removal, 5 multiplicity, 6 compound namespace, 7 partition grid,
# 8 presentation vs time, 9 design only (see review README).
check("P1", lambda: type({}) is dict and type(set()) is set)
check("P2", lambda: reconcile(["A","B","C"],["B","C","D"]) == {"missing":{"A"},"unexpected":{"D"},"matched":{"B","C"},"duplicate_received":set()})
check("P3", lambda: reconcile(["A"],["A","D","D","D"])["duplicate_received"] == {"D"})
def absent():
    s = {"A"}
    s.discard("B")
    try:
        s.remove("B")
    except KeyError:
        return s == {"A"}
    return False
check("P4", absent)
check("P5", lambda: len(set([100,100])) == 1 and len([100,100]) == 2 and len({1,True,1.0}) == 1)
check("P6", lambda: len({("SYS1","P001"),("SYS2","P001")}) == 2)
check("P8", lambda: sorted(set(["B","A","B"])) == ["A","B"] and ["B","A","B"] != ["A","B"])
print("TOTAL", passed+failed, "PASS", passed, "FAIL", failed)
sys.exit(bool(failed))
