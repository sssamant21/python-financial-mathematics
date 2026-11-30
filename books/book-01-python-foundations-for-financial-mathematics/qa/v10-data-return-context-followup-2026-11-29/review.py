from pathlib import Path
from decimal import Decimal, DefaultContext, getcontext, Inexact, Rounded, ROUND_DOWN
import re,hashlib,json,unittest
root=Path(__file__).resolve().parents[2]
fail=0
for section in ('19.01','19.04','19.05','19.07','19.08'):
    p=next((root/'chapter-19').glob(section+'-*'))
    raw=p.read_bytes()
    print(section,hashlib.sha256(raw).hexdigest())
    source=next(b for b in re.findall(r'~~~python\n(.*?)\n~~~',raw.decode(),re.S) if ('def simple_return(' in b or 'def run_pipeline(' in b))
    m={'__name__':'review'}
    exec(compile(source,str(p),'exec'),m)
    for mode in ('normal','inexact','rounded','restricted'):
        old=DefaultContext.copy(); caller=getcontext().copy()
        try:
            if mode=='inexact': DefaultContext.traps[Inexact]=True
            if mode=='rounded': DefaultContext.traps[Rounded]=True
            if mode=='restricted': DefaultContext.Emin=-2; DefaultContext.Emax=1
            for start,end,want in [('3','4','0.'+'3'*(28 if section=='19.14' else 34)),('1','1001','1000'),('4','0','-1')]:
                if section=='19.14':
                    rows=json.loads(m['example']());rows[0]['close']=start;rows[1]['close']=end
                    # Pipeline requires positive closes.
                    if end=='0':continue
                    encoded,manifest=m['run_pipeline'](json.dumps(rows).encode(),'2026-01-07T12:00:00Z')
                    actual=Decimal(json.loads(encoded)['simple_return'])
                    assert manifest['output_sha256']==hashlib.sha256(encoded).hexdigest()
                else:actual=m['simple_return'](Decimal(start),Decimal(end))
                assert actual==Decimal(want),(actual,want)
            assert str(getcontext())==str(caller)
        except Exception as exc:fail+=1;print('FAIL',section,mode,repr(exc))
        else:print('PASS',section,mode)
        finally:
            for k in ('prec','Emin','Emax','rounding','clamp','capitals'):setattr(DefaultContext,k,getattr(old,k))
            DefaultContext.traps=old.traps.copy();DefaultContext.flags=old.flags.copy()
    suite=unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(v) for v in m.values() if isinstance(v,type) and issubclass(v,unittest.TestCase))
    result=unittest.TextTestRunner(verbosity=1).run(suite)
    if not result.wasSuccessful():fail+=1
print('SUMMARY failures',fail)
raise SystemExit(bool(fail))
