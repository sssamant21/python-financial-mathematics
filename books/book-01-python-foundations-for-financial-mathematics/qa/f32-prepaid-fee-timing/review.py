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
loan=load('11.11','def periodic_irr')
stream=load('10.10','def value_at')
# Construct a zero-note loan paying 121 at each period end. At 10%,
# two payments are worth exactly 110+100. Withholding 32 from 242
# produces those proceeds; withholding 32 at maturity would not.
for principal,fee,n,rate in [(242,32,2,F(1,10)),(121,11,1,F(1,10)),(242,0,2,F(0))]:
    amount=principal/n
    proceeds=principal-fee
    flows=[(0,proceeds)]+[(k,-amount) for k in range(1,n+1)]
    assert loan.net_proceeds(principal,fee)==proceeds
    irr=loan.periodic_irr(principal,0,n,fee)
    assert math.isclose(irr,float(rate),rel_tol=1e-12,abs_tol=1e-14)
    assert abs(stream.pv(flows,irr))<1e-10
    # Move the fee from origination to maturity, keeping the note fixed.
    late=[(0,principal),*flows[1:],(n,-fee)]
    expected=fee*(1-(1+rate)**(-n))
    assert math.isclose(stream.pv(late,irr),float(expected),abs_tol=1e-10)
    print(principal,fee,n,irr,'deferred fee NPV',float(expected))
for m in (loan,stream):
    r=unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromModule(m))
    assert r.wasSuccessful()
