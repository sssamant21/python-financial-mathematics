"""Supplemental adapter/orchestrator; exact source fences with declared fixture assignments."""
from pathlib import Path
from fractions import Fraction as F
from decimal import Decimal, localcontext, getcontext, Inexact, ROUND_UP
from datetime import date
import ast, contextlib, hashlib, io, math, re, sys, unittest, types
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'qa/f32-external-input-2026-11-29'))
from adapter import adapt
print('adapter hash',hashlib.sha256((root/'qa/f32-external-input-2026-11-29/adapter.py').read_bytes()).hexdigest())
def load(sec, marker):
    p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'))
    data=p.read_bytes()
    code=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',data.decode(),re.S) if marker in s)
    print(sec,hashlib.sha256(data).hexdigest(),hashlib.sha256(code.encode()).hexdigest())
    return p,code
def module(sec,marker):
    p,code=load(sec,marker)
    m=types.ModuleType('source_'+sec.replace('.','_'));sys.modules[m.__name__]=m
    exec(compile(code,str(p),'exec'),m.__dict__)
    return m
p,code=load('2.12','initial_investment =')
tvm=module('9.06','def future_value(')
ann=module('10.04','def fv(')
stream=module('10.10','def value_at(')
count=0
def check(label, actual, expected):
    global count
    assert math.isclose(actual,float(expected),rel_tol=5e-13,abs_tol=1e-10),(label,actual,expected)
    print('PASS',label,actual,str(expected));count+=1
base=dict(initial_investment='25000.00',annual_contribution='5000.00',target_balance='100000.00',return_scenarios=['0.03','0.05','0.07','0.09'],maximum_years=20,currency='USD',basis='annual_effective_decimal',as_of='2026-11-29',source='cross-section-fixture')
fixtures=[base,dict(base,initial_investment='100.00',target_balance='100.00',return_scenarios=['0.1']),dict(base,initial_investment='99.99',annual_contribution='0.00',target_balance='100.00',maximum_years=1,return_scenarios=['0','-0.25']),dict(base,initial_investment='100.00',annual_contribution='10.00',target_balance='130.00',maximum_years=3,return_scenarios=['0','-0.1','0.000001'])]
for mode in ('normal','restricted'):
    with localcontext() as ctx:
        if mode=='restricted':
            ctx.prec=5;ctx.rounding=ROUND_UP;ctx.traps[Inexact]=True
        for i,record in enumerate(fixtures):
            saved=str(getcontext());vals=adapt(record,date(2026,11,29))
            tree=ast.parse(code);seen=set()
            for node in tree.body:
                if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in vals:
                    name=node.targets[0].id;seen.add(name);node.value=ast.parse(repr(vals[name]),mode='eval').body
            assert seen==set(vals);ast.fix_missing_locations(tree);env={}
            with contextlib.redirect_stdout(io.StringIO()):exec(compile(tree,str(p),'exec'),env)
            assert not env['errors'] and len(env['results'])==len(vals['return_scenarios'])
            P,C,T=map(F,(vals['initial_investment'],vals['annual_contribution'],vals['target_balance']))
            for j,(row,rate) in enumerate(zip(env['results'],vals['return_scenarios'],strict=True)):
                r=F(rate);g=1+r
                def value(n):return P*g**n+sum(C*g**(n-k) for k in range(1,n+1))
                year=next((n for n in range(vals['maximum_years']+1) if value(n)>=T),None)
                n=year if year is not None else vals['maximum_years']
                label=f'{mode}/{i}/{j}'
                assert row['target_year']==year
                assert abs(F(row['ending_balance'])-value(n))<=max(1,abs(value(n)))*F(1,10**25)
                count+=2;print('PASS',label,'scenario crossing',year,'ending',row['ending_balance'])
                # Explicit bounded Decimal-to-float bridge, not native interoperability.
                a,b,c=float(P),float(C),float(r)
                check(label+' component',tvm.future_value(a,c,n)+ann.fv(b,c,n),value(n))
                check(label+' dated stream',stream.fv([(0,a)]+[(k,b) for k in range(1,n+1)],c,n),value(n))
            assert str(getcontext())==saved;count+=1
for m in (tvm,ann,stream):
    suite=unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(v) for v in vars(m).values() if isinstance(v,type) and issubclass(v,unittest.TestCase))
    result=unittest.TextTestRunner().run(suite);assert result.wasSuccessful()
print('SUMMARY',count,'supplemental predicates')
