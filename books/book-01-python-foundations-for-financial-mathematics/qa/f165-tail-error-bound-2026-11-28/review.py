from pathlib import Path
import hashlib,math,re,subprocess,sys,tempfile
import mpmath as mp
mp.mp.dps=80
p=Path(__file__).resolve().parents[2]/'chapter-17/17.08-numerical-integration.md'
lab=next(x for x in re.findall(r'```python\n(.*?)```',p.read_text(),re.S) if 'class IntegrationTests' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),'mpmath',mp.__version__,flush=True)
with tempfile.TemporaryDirectory() as t:
 f=Path(t)/'numerical_integration.py';f.write_text(lab)
 subprocess.run([sys.executable,'-m','compileall','-q',str(f)],check=True)
 subprocess.run([sys.executable,str(f)],check=True)
ns={'__name__':'review'};exec(lab,ns)
count=0
def check(p):
 global count
 assert p;count+=1
# phi''''(x)=(x^4−6x²+3)phi(x). Maxima of x^2 exp(-x²/2)
# and x^4 exp(-x²/2) are 2/e and 16/e² respectively.
M=(3+12/mp.e+16/mp.e**2)/mp.sqrt(2*mp.pi)
phi=lambda x:mp.exp(-x*x/2)/mp.sqrt(2*mp.pi)
for z in [1,3,5,6]:
 tail=mp.erfc(mp.mpf(z)/mp.sqrt(2))/2
 for n in [20,200,2000]:
  h=mp.mpf(z)/n
  ideal=h/3*sum((1 if i in (0,n) else 4 if i%2 else 2)*phi(i*h) for i in range(n+1))
  ideal_tail=mp.mpf('.5')-ideal
  trunc=abs(ideal_tail-tail);bound=M*z**5/(180*mp.mpf(n)**4)
  check(trunc<=bound)
  try:actual=ns['normal_cdf_integrated'](-z,n)
  except ValueError:
   check(ideal_tail<0 or ideal_tail>1)
   print('grid rejection',z,n,'ideal tail',mp.nstr(ideal_tail,12));continue
  actual_error=abs(mp.mpf(actual)-tail);float_delta=abs(mp.mpf(actual)-ideal_tail)
  check(actual_error<=trunc+float_delta+mp.mpf('1e-75'))
  print('z',-z,'n',n,'tail',mp.nstr(tail,14),'ideal quadrature error',mp.nstr(trunc,8),'analytic bound',mp.nstr(bound,8),'observed float delta',mp.nstr(float_delta,8),'actual relative error',mp.nstr(actual_error/tail,8),'bound relative',mp.nstr(bound/tail,8))
 # A separate specialized tail call, not a replacement of source CDF.
 specialized=.5*math.erfc(z/math.sqrt(2));check(abs(mp.mpf(specialized)-tail)/tail<mp.mpf('1e-13'))
# truncating a standard normal at +/-3 omits twice its survival probability.
outside=mp.erfc(3/mp.sqrt(2));check(mp.mpf('.0026')<outside<mp.mpf('.0028'))
print('omitted mass +/-3',mp.nstr(outside,16))
print(count,'supplemental predicates passed')
