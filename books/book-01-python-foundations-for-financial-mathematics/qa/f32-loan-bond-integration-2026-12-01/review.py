"""Supplemental cross-section convention bridge; exact manuscript listings."""
from pathlib import Path
from fractions import Fraction as F
from decimal import localcontext, Inexact, ROUND_UP
import hashlib,re,sys,types,unittest,math
root=Path(__file__).resolve().parents[2]
def load(sec,marker):
    p=next(root.glob('chapter-'+sec.split('.')[0]+'/'+sec+'-*.md'))
    raw=p.read_bytes()
    src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s)
    print(sec,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest())
    m=types.ModuleType('source_'+sec.replace('.','_'));sys.modules[m.__name__]=m
    exec(compile(src,str(p),'exec'),m.__dict__);return m
loan=load('11.02','def monthly_rate_from_nominal_apr')
schedule=load('11.05','def amortization')
bond=load('12.06','def ytm')
count=0
def check(label,actual,expected):
    global count
    assert math.isclose(actual,float(expected),rel_tol=5e-12,abs_tol=1e-10),(label,actual,expected)
    print('PASS',label,actual,str(expected));count+=1
for mode in ('normal','restricted'):
    with localcontext() as c:
        if mode=='restricted':c.prec=5;c.rounding=ROUND_UP;c.traps[Inexact]=True
        for label,P,r,n in [('zero',1200,F(0),12),('monthly',10000,F(1,200),24),('one',1000,F(1,100),1),('tiny',1000,F(1,1000000),12)]:
            saved=str(c);apr=12*r;effective=(1+r)**12-1
            a=loan.monthly_rate_from_nominal_apr(float(apr))
            b=loan.monthly_rate_from_annual_effective(float(effective))
            check(label+' nominal',a,r);check(label+' effective',b,r)
            A=F(P)/sum((1+r)**(-k) for k in range(1,n+1))
            check(label+' payment',loan.payment(P,a,n),A)
            check(label+' effective payment',loan.payment(P,b,n),A)
            rows=schedule.amortization(P,a,n);assert len(rows)==n
            bal=F(P)
            for k,row in enumerate(rows,1):
                interest=bal*r;principal=A-interest;bal-=principal
                assert row['period']==k
                for key,expected in [('payment',A),('interest',interest),('principal',principal),('balance',bal)]:
                    check(label+f'/{k}/'+key,row[key],expected)
            check(label+' interest',loan.interest_total(P,a,n),n*A-P)
            # Same monthly discount convention, coupon-only annuity plus maturity principal.
            coupon=F(1,25);C=P*coupon/12
            expected=sum(C*(1+r)**(-k) for k in range(1,n+1))+P*(1+r)**(-n)
            market=bond.price(P,float(coupon),n,float(apr),12)
            check(label+' bond PV',market,expected)
            check(label+' bond annual nominal yield',bond.ytm(P,float(coupon),n,market,12),apr)
            assert str(c)==saved;count+=1
for m in (loan,schedule,bond):
    suite=unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(v) for v in vars(m).values() if isinstance(v,type) and issubclass(v,unittest.TestCase))
    result=unittest.TextTestRunner().run(suite);assert result.wasSuccessful()
print('SUMMARY',count,'supplemental predicates')
