from pathlib import Path
from decimal import Decimal,localcontext,ROUND_DOWN,ROUND_UP,ROUND_HALF_EVEN,Inexact
from fractions import Fraction as F
import ast,contextlib,io,hashlib,re,subprocess,sys
p=next((Path(__file__).resolve().parents[2]/'chapter-02').glob('2.12*'))
raw=subprocess.check_output(['git','show','478e2a96f45c1a98c890c567fe33b15805ec9226:'+str(p.relative_to(p.parents[3]))]) if '--baseline' in sys.argv else p.read_bytes()
code=re.findall(r'```python\n(.*?)```',raw.decode(),re.S)[0]
print('source SHA256',hashlib.sha256(raw).hexdigest())
passed=failed=0
def ck(name,fn):
 global passed,failed
 try:assert fn()
 except Exception as e:failed+=1;print('FAIL',name,repr(e))
 else:passed+=1;print('PASS',name)
def run(prec,rounding,trap,overrides=None):
 tree=ast.parse(code)
 for node in tree.body:
  if isinstance(node,ast.Assign):
   for n in node.targets:
    if isinstance(n,ast.Name) and n.id in (overrides or {}):node.value=ast.parse(overrides[n.id],mode='eval').body
 ast.fix_missing_locations(tree)
 state={}
 with localcontext() as ctx:
  ctx.prec=prec;ctx.rounding=rounding;ctx.traps[Inexact]=trap
  before=(ctx.prec,ctx.rounding,ctx.traps[Inexact],dict(ctx.flags))
  with contextlib.redirect_stdout(io.StringIO()):exec(compile(tree,str(p),'exec'),state)
  unchanged=before==(ctx.prec,ctx.rounding,ctx.traps[Inexact],dict(ctx.flags))
  print('observed caller context',prec,rounding,trap,'unchanged',unchanged,'target years',[x['target_year'] for x in state['results']], 'ending balances',[str(x['ending_balance']) for x in state['results']])
  assert unchanged
 return state['results']
# Independent rational ending balances/first crossing.
def oracle():
 rows=[]
 for rate in ['.03','.05','.07','.09']:
  r=F(rate);P=F(25000);C=F(5000);T=F(100000)
  balance=lambda n:P*(1+r)**n+C*((1+r)**n-1)/r
  y=next((n for n in range(21) if balance(n)>=T),None)
  rows.append((y,balance(20 if y is None else y)))
 return rows
ref=oracle()
for prec,rounding,trap in [(28,ROUND_HALF_EVEN,False),(6,ROUND_DOWN,False),(6,ROUND_UP,False),(60,ROUND_DOWN,False),(28,ROUND_HALF_EVEN,True),(6,ROUND_DOWN,True)]:
 def test():
  rows=run(prec,rounding,trap)
  return all(r['target_year']==y and abs(F(r['ending_balance'])-v)<=max(abs(v),1)*F(1,10**26) for r,(y,v) in zip(rows,ref))
 ck(f'caller context {prec} {rounding} trap={trap}',test)
# A low-precision ambient context can round balance to target prematurely.
fixture={'initial_investment':'Decimal("99.999")','annual_contribution':'Decimal("0")','target_balance':'Decimal("100")','maximum_years':'1','return_scenarios':'[Decimal("0")]'}
ck('near threshold remains below',lambda:run(3,ROUND_UP,False,fixture)[0]['target_year'] is None)
print('SUMMARY',passed,failed)
raise SystemExit(bool(failed))
