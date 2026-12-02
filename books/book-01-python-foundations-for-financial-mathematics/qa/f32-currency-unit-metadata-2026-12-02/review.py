"""Supplemental unit bridge over exact Sections 7.01 and 10.10."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,re,sys,types,unittest,math
import pandas as pd
root=Path(__file__).resolve().parents[2]
def load(sec,marker,name):
 p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md')); raw=p.read_bytes()
 src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s)
 print(sec,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest())
 m=types.ModuleType(name);sys.modules[name]=m;exec(compile(src,str(p),'exec'),m.__dict__);return m
align=load('7.01','def contributions','alignment')
align_tests=load('7.01','class AlignmentTests','test_alignment')
stream=load('10.10','def value_at','payment_stream_values')

def terminal_schedule(opening, currency, report, total, report_currency, contribution_unit):
 if not isinstance(currency,str) or not currency or currency!=currency.strip(): raise ValueError('currency required')
 if report_currency!=currency: raise ValueError('currency metadata mismatch')
 if contribution_unit!='return fraction': raise ValueError('dimensionless contribution unit required')
 if list(report.columns)!=['weight','return','contribution']: raise ValueError('unexpected contribution schema')
 if not math.isclose(float(report['contribution'].sum()),total,rel_tol=0,abs_tol=1e-15): raise ValueError('unreconciled return')
 return [(0,-opening),(1,opening*(1+total))]
w=pd.Series([.6,.3,.1],index=['ALPHA','BETA','CASH'])
r=pd.Series([0,.1,-.05],index=['CASH','ALPHA','BETA'])
report,total=align.contributions(w,r)
checks=0
def check(v):
 global checks;assert v;checks+=1
check(F(6,10)*F(1,10)+F(3,10)*F(-5,100)==F(45,1000))
check(math.isclose(total,.045,abs_tol=1e-15))
flows=terminal_schedule(1000,'USD',report,total,'USD','return fraction')
check(flows==[(0,-1000),(1,1045.)])
check(math.isclose(stream.pv(flows,.045),0,abs_tol=1e-12))
check(math.isclose(stream.fv(flows,.045,1),0,abs_tol=1e-12))
check(terminal_schedule(1000,'USD',report,total,'USD','return fraction')==flows)
for args in [('USD','EUR','return fraction'),('USD','USD','currency P&L'),('','', 'return fraction')]:
 try: terminal_schedule(1000,args[0],report,total,args[1],args[2])
 except ValueError: checks+=1
 else: raise AssertionError('bad unit metadata accepted')
bad=report.copy();bad.loc['ALPHA','contribution']+=.01
try: terminal_schedule(1000,'USD',bad,total,'USD','return fraction')
except ValueError: checks+=1
else: raise AssertionError('unreconciled report accepted')
check(report.index.tolist()==['ALPHA','BETA','CASH'])
check(math.isclose(float(report['contribution'].sum()),.045,abs_tol=1e-15))
print('supplemental predicates',checks)
for m in (align_tests,stream):
 z=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m));assert z.wasSuccessful()
