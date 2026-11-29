from pathlib import Path
from fractions import Fraction as F
import hashlib, math, re
p=Path(__file__).resolve().parents[2]/"chapter-20/20.08-input-validation.md"
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),e)
validate=e["validate_cashflows"];npv=e["npv"]
def over(fn):
    seen=[]
    def stream():
        for i in range(1005):
            seen.append(i);yield 1
    try:fn(stream())
    except ValueError as exc:assert "count" in str(exc)
    else:raise AssertionError("oversized input accepted")
    assert seen==list(range(1001)),len(seen)
def late():
    error=RuntimeError("upstream")
    def stream():
        yield 1
        raise error
    try:validate(stream())
    except RuntimeError as exc:assert exc is error
    else:raise AssertionError("upstream failure suppressed")
def rational():
    flows=[-100,20,110];r=.1
    assert math.isclose(npv(iter(flows),r),float(sum(F(c)/(1+F(r))**i for i,c in enumerate(flows))),abs_tol=1e-10,rel_tol=0)
def exact():
    assert validate(iter(range(1000)))==list(range(1000))
def rejects(v):
    try:validate(v)
    except ValueError:return
    raise AssertionError("invalid collection accepted")
tests=[("bounded validation",lambda:over(validate)),("bounded NPV",lambda:over(lambda v:npv(v,.1))),("exact count",exact),("late exception identity",late),("rational NPV",rational),("empty",lambda:rejects([])),("unordered",lambda:rejects({1,2})),("nonfinite",lambda:rejects([float("nan")])),("bool",lambda:rejects([True]))]
failed=0
for label,fn in tests:
    try:fn()
    except Exception as exc:failed+=1;print("FAIL",label,repr(exc))
    else:print("PASS",label)
print("SUMMARY",len(tests)-failed,failed)
raise SystemExit(bool(failed))
