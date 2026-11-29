from pathlib import Path
from fractions import Fraction as F
import math,hashlib,re,subprocess,sys,tempfile
book=Path(__file__).resolve().parents[2]
ns=[]
with tempfile.TemporaryDirectory() as t:
 for section,name in [('18.11','portfolio_simulation'),('18.12','risk_simulation')]:
  p=next((book/'chapter-18').glob(section+'*'));lab=next(x for x in re.findall(r'~~~python\n(.*?)~~~',p.read_text(),re.S) if 'unittest.TestCase' in x)
  print(section,'source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
  f=Path(t)/(name+'.py');f.write_text(lab)
  subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
  subprocess.run([sys.executable,str(f)],check=True)
  n={'__name__':'review'};exec(lab,n);ns.append(n)
sim,risk=ns;passed=failed=0
def ck(name,fn):
 global passed,failed
 try:assert fn()
 except Exception as e:failed+=1;print('FAIL',name,repr(e))
 else:passed+=1;print('PASS',name)
def near(a,b):return math.isclose(a,float(b),rel_tol=1e-12,abs_tol=1e-12)
def reject(fn):
 try:fn()
 except ValueError:return True
 return False
conv=risk['losses_from_values']
# Negative values remain a domain error under the original default.
ck('default rejects signed terminals',lambda:reject(lambda:conv(100,[-20,0,100,120])))
ck('explicit signed terminal policy',lambda:conv(100,[-20,0,100,120],allow_negative_terminal=True)==[120,100,0,-20])
ck('invalid bool policy',lambda:reject(lambda:conv(100,[90],allow_negative_terminal=1)))
ck('signed nonfinite rejected',lambda:reject(lambda:conv(100,[float('nan')],allow_negative_terminal=True)))
ck('signed nonpositive initial rejected',lambda:reject(lambda:conv(0,[-1],allow_negative_terminal=True)))
ck('signed empty rejected',lambda:reject(lambda:conv(100,[],allow_negative_terminal=True)))
for label,rows in [('finite fixture',[(-1.2,-1.2,-1.2),(0,0,0),(.2,.2,.2),(-.5,-.5,-.5)]),('seeded high-volatility',sim['simulate'](128,42,0,0,2,2,1,.5,.5))]:
 summary=sim['summarize'](rows,100)
 terminal=[float(100*(1+F(str(row[2])))) for row in rows]
 expected=[F(100)-F(str(v)) for v in terminal]
 print(label,'count',len(terminal),'negative terminals',sum(v<0 for v in terminal),'min terminal',min(terminal),'max loss',float(max(expected)))
 ck(label+' negative terminal exists',lambda:any(v<0 for v in terminal))
 ck(label+' default rejects',lambda:reject(lambda:conv(100,terminal)))
 try:losses=conv(100,terminal,allow_negative_terminal=True)
 except Exception as e:
  ck(label+' explicit integration',lambda:False);continue
 ck(label+' count/order',lambda:len(losses)==len(terminal) and all(near(x,y) for x,y in zip(losses,expected)))
 ck(label+' no loss clipping',lambda:max(losses)>100)
 ck(label+' loss frequency',lambda:near(risk['loss_frequency'](losses),summary['loss_frequency']))
 ck(label+' mean terminal/loss identity',lambda:near(sum(losses)/len(losses),100-summary['mean_terminal']))
 ordered=sorted(expected,reverse=True);n=len(ordered)
 for alpha in [F(1,2),F(3,4),F(9,10)]:
  # independently integrate upper tail using overlap of equal-probability intervals
  tail=1-alpha
  es=sum(x*max(F(0),min(tail,F(i+1,n))-F(i,n)) for i,x in enumerate(ordered))/tail
  var=sorted(expected)[math.ceil(alpha*n)-1]
  ck(label+' VaR '+str(alpha),lambda:near(risk['nearest_rank_var'](losses,float(alpha)),var))
  ck(label+' ES '+str(alpha),lambda:near(risk['empirical_es'](losses,float(alpha)),es))
print('SUMMARY',passed,failed)
raise SystemExit(bool(failed))
