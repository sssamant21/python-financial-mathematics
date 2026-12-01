from pathlib import Path
from decimal import Decimal,DefaultContext,getcontext,Inexact,Rounded
import hashlib,re,unittest,math
root=Path(__file__).resolve().parents[2];fail=0
for sec in ('11.11','11.14'):
 p=next(root.glob('chapter-11/'+sec+'-*.md'));raw=p.read_bytes();print(sec,hashlib.sha256(raw).hexdigest())
 src=next(b for b in re.findall(r'```python\n(.*?)\n```',raw.decode(),re.S) if 'def periodic_irr' in b)
 m={'__name__':'review'};exec(compile(src,str(p),'exec'),m)
 # Principal 120, two zero-note payments of 60. At q=1/4 their PV is 48+38.4=86.4; fee=33.6.
 for mode in ('normal','inexact','rounded','restricted'):
  old=DefaultContext.copy();caller=getcontext().copy()
  try:
   if mode=='inexact':DefaultContext.traps[Inexact]=True
   if mode=='rounded':DefaultContext.traps[Rounded]=True
   if mode=='restricted':DefaultContext.Emin=-2;DefaultContext.Emax=1
   q=m['periodic_irr'](120,0,2,33.6)
   assert math.isclose(q,.25,abs_tol=1e-14,rel_tol=0),q
   assert str(caller)==str(getcontext())
  except Exception as e:fail+=1;print('FAIL',sec,mode,repr(e))
  else:print('PASS',sec,mode,q)
  finally:
   for k in ('prec','Emin','Emax','rounding','clamp','capitals'):setattr(DefaultContext,k,getattr(old,k))
   DefaultContext.traps=old.traps.copy();DefaultContext.flags=old.flags.copy()
 r=unittest.TextTestRunner().run(unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(v) for v in m.values() if isinstance(v,type) and issubclass(v,unittest.TestCase)))
 if not r.wasSuccessful():fail+=1
print('SUMMARY failures',fail)
raise SystemExit(bool(fail))
