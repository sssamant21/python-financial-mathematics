"""Exact Section 20.8 source: invalid scalar rate must not consume an upstream source."""
from pathlib import Path
import ast, hashlib, math, re, subprocess, sys, unittest
from fractions import Fraction
book=Path(__file__).resolve().parents[2]
p=book/'chapter-20/20.08-input-validation.md'
raw=p.read_bytes()
code=re.findall(r'~~~python\n(.*?)\n~~~',raw.decode(),re.S)
assert len(code)==1
print("source sha256",hashlib.sha256(raw).hexdigest(),"listing sha256",hashlib.sha256(code[0].encode()).hexdigest())
ns={'__name__':'source20'}
exec(compile(code[0],str(p),'exec'),ns)
npv=ns['npv']
cases=[]
def record(name, fn):
    try: fn()
    except Exception as exc: cases.append(False); print("FAIL",name,repr(exc))
    else: cases.append(True); print("PASS",name)
class Upstream:
    def __init__(self): self.calls=[]
    def __iter__(self):
        self.calls.append('iter')
        return self
    def __next__(self):
        self.calls.append('next')
        raise RuntimeError('controlled upstream failure')
def reject_rate(rate):
    source=Upstream()
    try: npv(source,rate)
    except ValueError as exc:
        assert str(exc)=='finite rate greater than -1 required',str(exc)
        assert source.calls==[],source.calls
    except RuntimeError as exc:
        raise AssertionError(f'upstream accessed before rate validation: {source.calls}') from exc
    else: raise AssertionError('invalid rate accepted')
for label,rate in [('bool',True),('text','0.1'),('none',None),('nan',float('nan')),('inf',float('inf')),('minus one',-1),('below -1',-2),('oversized integer',10**400)]:
    record(label,lambda r=rate:reject_rate(r))
# islice can call iter twice; do not assert interpreter-specific exact count of iter calls.
def valid_failure():
    source=Upstream()
    try: npv(source,.1)
    except RuntimeError as exc: assert str(exc)=='controlled upstream failure' and source.calls.count('next')==1
    else: raise AssertionError('upstream error suppressed')
record('valid rate preserves controlled upstream failure',valid_failure)
def valid_known():
    values=[-100,20,110]; rate=.1
    expected=sum(Fraction(v)/(1+Fraction(rate))**t for t,v in enumerate(values))
    assert math.isclose(npv(iter(values),rate),float(expected),rel_tol=0,abs_tol=1e-10)
record('valid ordered generator matches independent rational oracle',valid_known)
print('SUMMARY',sum(cases),'/',len(cases),'passed')
sys.exit(not all(cases))
