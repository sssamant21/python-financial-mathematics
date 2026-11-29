from pathlib import Path
from fractions import Fraction as F
import re,hashlib,types,sys,math
base=Path(__file__).resolve().parents[2]/"chapter-21"
def load(section,name):
    p=next(base.glob(section+"-*"));raw=p.read_bytes();print(section,"SHA256",hashlib.sha256(raw).hexdigest())
    code=re.findall(r"```python\n(.*?)```",raw.decode(),re.S)[0];m=types.ModuleType(name);sys.modules[name]=m;exec(compile(code,str(p),"exec"),m.__dict__);return m
pkg=types.ModuleType("financial_toolkit");pkg.__path__=[];sys.modules[pkg.__name__]=pkg
npv=load("21.06","financial_toolkit.cashflows")
loan=load("21.07","financial_toolkit.loans")
bond=load("21.08","financial_toolkit.bonds")
def loancheck(p,r,n):
    want=F(p)/sum((1+F(r))**-t for t in range(1,n+1))
    got=loan.level_payment(p,r,n);assert got==float(want),(got,float(want))
def bondcheck(p,c,y,n):
    want=sum(F(p)*F(c)/(1+F(y))**t for t in range(1,n+1))+F(p)/(1+F(y))**n
    got=bond.fixed_coupon_bond_price(p,c,y,n);assert got==float(want),(got,float(want))
def reject(fn,*args):
    try:fn(*args)
    except ValueError:return
    raise AssertionError("unreportable result accepted")
tests=[("loan ordinary",lambda:loancheck(1000.,.1,2)),("loan large one period",lambda:loancheck(1e308,.5,1)),("loan small rate long horizon",lambda:loancheck(1000.,2**-53,1200)),("loan zero rate",lambda:loancheck(1000.,0.,10)),("loan final underflow",lambda:reject(loan.level_payment,5e-324,0.,2)),("loan final overflow",lambda:reject(loan.level_payment,1e308,1.,1)),("bond par",lambda:bondcheck(100.,.05,.05,2)),("bond overflowing redemption",lambda:bondcheck(1e308,1.,1.,1)),("bond tiny coupon",lambda:bondcheck(5e-324,.5,0.,1)),("bond negative yield",lambda:bondcheck(100.,.05,-.1,2)),("bond zero coupon",lambda:bondcheck(100.,0.,.05,2)),("bond final underflow",lambda:reject(bond.fixed_coupon_bond_price,5e-324,0.,1.,1)),("bond final overflow",lambda:reject(bond.fixed_coupon_bond_price,1e308,1.,0.,1))]
fail=0
for name,fn in tests:
    try:fn()
    except Exception as e:fail+=1;print("FAIL",name,repr(e))
    else:print("PASS",name)
print("SUMMARY",len(tests)-fail,fail)
raise SystemExit(bool(fail))
