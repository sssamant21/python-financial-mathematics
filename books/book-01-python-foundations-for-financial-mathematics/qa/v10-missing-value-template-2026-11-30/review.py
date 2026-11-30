from pathlib import Path
from decimal import Decimal,DefaultContext,getcontext,InvalidOperation
import hashlib,re,unittest
p=next(Path(__file__).resolve().parents[2].glob('chapter-19/19.08-*.md'))
raw=p.read_bytes();print('SOURCE',hashlib.sha256(raw).hexdigest())
src=next(b for b in re.findall(r'~~~python\n(.*?)\n~~~',raw.decode(),re.S) if 'def classify_close' in b)
m={'__name__':'review'};exec(compile(src,str(p),'exec'),m)
fail=0
for enabled in (True,False):
 old=DefaultContext.copy();caller=getcontext().copy()
 try:
  DefaultContext.traps[InvalidOperation]=enabled
  for text,want in [('abc','malformed'),(' ','malformed'),('NaN','nonfinite'),('0','nonpositive'),('1.25','valid')]:
   actual=m['classify_close']({'close':text})[0]
   ok=actual==want;fail+=not ok;print('PASS' if ok else 'FAIL',enabled,repr(text),want,actual)
  batch=m['classify_batch']([{'close':'abc'},{'close':'1.25'}])
  ok=batch['rejected']==[{'record_number':1,'reason':'malformed'}] and batch['accepted']==[{'record_number':2,'close':Decimal('1.25')}] and not batch['complete']
  fail+=not ok;print('PASS' if ok else 'FAIL',enabled,'batch')
  assert str(caller)==str(getcontext())
 finally:DefaultContext.traps=old.traps.copy()
r=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(m['MissingValueTests']))
print('SUMMARY',12-fail,fail,'native',r.testsRun,r.wasSuccessful())
raise SystemExit(bool(fail) or not r.wasSuccessful())
