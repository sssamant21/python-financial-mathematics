"""Supplemental identity bridge over exact Sections 7.01 and 10.10."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,re,sys,types,unittest,math
import pandas as pd
root=Path(__file__).resolve().parents[2]
def load(sec,marker,name):
 p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'));raw=p.read_bytes();src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s)
 print(sec,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest());m=types.ModuleType(name);sys.modules[name]=m;exec(compile(src,str(p),'exec'),m.__dict__);return m
align=load('7.01','def contributions','alignment');at=load('7.01','class AlignmentTests','test_alignment');stream=load('10.10','def value_at','payment_stream_values')
def transactions(opening,portfolio,currency,report):
 if not all(isinstance(x,str) and x and x==x.strip() for x in (portfolio,currency)):raise ValueError('portfolio and currency required')
 rows=[]
 for asset,row in report.iterrows():
  start=opening*row['weight']; end=start*(1+row['return'])
  rows += [dict(transaction_id=f'{portfolio}:OPEN:{asset}',portfolio_id=portfolio,asset=asset,currency=currency,period=0,amount=-start),dict(transaction_id=f'{portfolio}:CLOSE:{asset}',portfolio_id=portfolio,asset=asset,currency=currency,period=1,amount=end)]
 ids=[x['transaction_id'] for x in rows]
 if len(ids)!=len(set(ids)):raise ValueError('duplicate transaction identity')
 if {x['portfolio_id'] for x in rows}!={portfolio} or {x['currency'] for x in rows}!={currency}:raise ValueError('mixed identity metadata')
 return rows
w=pd.Series([.6,.3,.1],index=['ALPHA','BETA','CASH']);r=pd.Series([0,.1,-.05],index=['CASH','ALPHA','BETA']);report,total=align.contributions(w,r)
rows=transactions(1000,'PORT-1','USD',report);flows=[(x['period'],x['amount']) for x in rows];checks=0
def check(v):
 global checks;assert v;checks+=1
check(F(6,10)*F(1,10)+F(3,10)*F(-5,100)==F(45,1000));check(len(rows)==6);check(len({x['transaction_id'] for x in rows})==6);check({x['portfolio_id'] for x in rows}=={'PORT-1'});check({x['currency'] for x in rows}=={'USD'});check({x['asset'] for x in rows}=={'ALPHA','BETA','CASH'});check(math.isclose(sum(x['amount'] for x in rows if x['period']==0),-1000));check(math.isclose(sum(x['amount'] for x in rows if x['period']==1),1045));check(math.isclose(stream.pv(flows,.045),0,abs_tol=1e-12));check(math.isclose(stream.fv(flows,.045,1),0,abs_tol=1e-12));check([x['asset'] for x in rows[::2]]==['ALPHA','BETA','CASH']);check(math.isclose(total,.045,abs_tol=1e-15))
for bad in [('', 'USD'),('PORT-1','')]:
 try: transactions(1000,*bad,report)
 except ValueError: checks+=1
 else: raise AssertionError('missing identity accepted')
print('supplemental predicates',checks)
for m in (at,stream):
 z=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m));assert z.wasSuccessful()
