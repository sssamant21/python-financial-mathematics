from pathlib import Path
from decimal import DefaultContext,getcontext,Inexact,Rounded
import hashlib,re,unittest,math,sys,types
root=Path(__file__).resolve().parents[2];fail=0
cases={'12.04':('price',(120,0.5,1,1),80.),
       '12.06':('ytm',(100,0.25,2,650/9,1),.5),
       '12.13':('discount_factor',([(1,.5),(2,.5)],1),2/3),
       '12.14':('df_from_spot',(.5,1),2/3),
       '12.15':('discount_factor',(.5,1),2/3)}
for sec,(fn,args,want) in cases.items():
 p=next(root.glob('chapter-12/'+sec+'-*.md'));raw=p.read_bytes();print(sec,hashlib.sha256(raw).hexdigest())
 src=next(b for b in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if 'Context(prec=750' in b)
 mod=types.ModuleType('review_'+sec.replace('.','_'));sys.modules[mod.__name__]=mod;m=mod.__dict__;exec(compile(src,str(p),'exec'),m)
 for mode in ('normal','inexact','rounded','restricted'):
  old=DefaultContext.copy();caller=getcontext().copy()
  try:
   if mode=='inexact':DefaultContext.traps[Inexact]=True
   if mode=='rounded':DefaultContext.traps[Rounded]=True
   if mode=='restricted':DefaultContext.Emin=-2;DefaultContext.Emax=1
   actual=m[fn](*args);assert math.isclose(actual,want,abs_tol=1e-12,rel_tol=1e-12),actual
   assert str(caller)==str(getcontext())
  except Exception as e:fail+=1;print('FAIL',sec,mode,repr(e))
  else:print('PASS',sec,mode,actual)
  finally:
   for k in ('prec','Emin','Emax','rounding','clamp','capitals'):setattr(DefaultContext,k,getattr(old,k))
   DefaultContext.traps=old.traps.copy();DefaultContext.flags=old.flags.copy()
 r=unittest.TextTestRunner().run(unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(v) for v in m.values() if isinstance(v,type) and issubclass(v,unittest.TestCase)))
 if not r.wasSuccessful():fail+=1
print('SUMMARY failures',fail)
raise SystemExit(bool(fail))
