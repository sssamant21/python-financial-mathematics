from pathlib import Path
from decimal import DefaultContext,getcontext,Inexact,Rounded,ROUND_DOWN
import json,re,hashlib
base=Path(__file__).resolve().parents[2]/"chapter-05"
def load(pattern):
    p=next(base.glob(pattern));raw=p.read_bytes();print(p.name,hashlib.sha256(raw).hexdigest())
    e={"__name__":"review"};exec(compile(next(b for b in re.findall(r"```python\n(.*?)\n```",raw.decode(),re.S) if "def analyze(" in b),str(p),"exec"),e);return e
a,b=(load(p) for p in ("5.11-*","5.12-*"))
config=b'{"currency":"USD","rounding":"ROUND_HALF_EVEN","scale":"0.01"}'
rows=[{"id":"A","currency":"USD","amount":"10.005"},{"id":"B","currency":"USD","amount":"20.005"}]
def check(m):
    assert m["analyze"](json.dumps(rows).encode(),config)=={"currency":"USD","count":2,"total":"30.01","method":"sum_then_round","rounding":"ROUND_HALF_EVEN"}
    assert m["analyze"](json.dumps([{"id":"A","currency":"USD","amount":"1000000"}]).encode(),config)["total"]=="1000000.00"
    assert m["analyze"](json.dumps([rows[0]]).encode(),config)["total"]=="10.00"
def policy(name):
    if name=="inexact":DefaultContext.traps[Inexact]=True
    if name=="rounded":DefaultContext.traps[Rounded]=True
    if name=="restricted":DefaultContext.Emin=-9;DefaultContext.Emax=1
    if name=="rounding":DefaultContext.rounding=ROUND_DOWN
def restore(old):
    for k in ("prec","Emin","Emax","rounding","clamp","capitals"):setattr(DefaultContext,k,getattr(old,k))
    DefaultContext.traps=old.traps.copy();DefaultContext.flags=old.flags.copy()
fail=0
for name in ("default","inexact","rounded","restricted","rounding"):
    for label,m in (("research",a),("package",b)):
        old=DefaultContext.copy();caller=getcontext().copy()
        try:
            policy(name);check(m);assert str(getcontext())==str(caller)
        except Exception as exc:fail+=1;print("FAIL",name,label,repr(exc))
        else:print("PASS",name,label)
        finally:restore(old)
print("SUMMARY",10-fail,fail)
raise SystemExit(bool(fail))
