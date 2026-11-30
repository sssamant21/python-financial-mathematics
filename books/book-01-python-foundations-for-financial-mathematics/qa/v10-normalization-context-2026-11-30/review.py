from pathlib import Path
from decimal import Decimal, DefaultContext, getcontext, Inexact, Rounded, ROUND_HALF_EVEN, ROUND_HALF_UP
import re,hashlib,unittest
root=Path(__file__).resolve().parents[2]
fail=0
for sec in ('19.10','20.02','20.06','20.11'):
    p=next(root.glob('chapter-*/'+sec+'-*.md'))
    raw=p.read_bytes()
    print(sec,hashlib.sha256(raw).hexdigest())
    src=next(b for b in re.findall(r'~~~python\n(.*?)\n~~~',raw.decode(),re.S) if 'class ' in b and 'unittest' in b)
    m={'__name__':'review'}
    exec(compile(src,str(p),'exec'),m)
    for mode in ('normal','inexact','rounded','restricted'):
        old=DefaultContext.copy();caller=getcontext().copy()
        try:
            if mode=='inexact':DefaultContext.traps[Inexact]=True
            if mode=='rounded':DefaultContext.traps[Rounded]=True
            if mode=='restricted':DefaultContext.Emin=-2;DefaultContext.Emax=1
            if sec=='19.10':
                cases=[('percent_to_decimal',('5',),'.05'),('basis_points_to_decimal',('1',),'.0001'),('cents_to_dollars',('100000',),'1000'),('convert_target_per_source',('100','1.10'),'110'),('reciprocal',('3',),'0.'+'3'*28),('round_usd_cents',('1.005',),'1.00')]
            elif sec=='20.06':
                cases=[('simple_interest',('10000','.1'),'1000'),('simple_return',('3','4'),'0.'+'3'*28),('round_cents',('1.005',ROUND_HALF_EVEN),'1.00'),('round_cents',('1.005',ROUND_HALF_UP),'1.01')]
            else:cases=[('decimal_return',(Decimal('3'),Decimal('4')),'0.'+'3'*28),('decimal_return',(Decimal('1'),Decimal('1001')),'1000')]
            for fn,args,want in cases:assert m[fn](*args)==Decimal(want),(fn,want)
            assert str(caller)==str(getcontext())
        except Exception as exc:fail+=1;print('FAIL',sec,mode,repr(exc))
        else:print('PASS',sec,mode)
        finally:
            for k in ('prec','Emin','Emax','rounding','clamp','capitals'):setattr(DefaultContext,k,getattr(old,k))
            DefaultContext.traps=old.traps.copy();DefaultContext.flags=old.flags.copy()
    r=unittest.TextTestRunner().run(unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(v) for v in m.values() if isinstance(v,type) and issubclass(v,unittest.TestCase)))
    if not r.wasSuccessful():fail+=1
print('SUMMARY failures',fail)
raise SystemExit(bool(fail))
