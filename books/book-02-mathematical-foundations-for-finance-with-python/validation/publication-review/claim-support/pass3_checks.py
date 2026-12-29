"""Independent Pass 3 examples. Run with Python, SciPy and NumPy."""
import math
from datetime import date
from fractions import Fraction as F
import numpy as np
import scipy
from scipy import optimize, interpolate, stats, special, linalg
import sys

results = {}
def check(name, condition):
    if name in results or not condition:
        raise AssertionError(name)
    results[name] = True
    print('PASS', name)

print(sys.version.split()[0], 'NumPy', np.__version__, 'SciPy', scipy.__version__)
days=(date(2024,3,1)-date(2024,2,28)).days
check('leap_360', F(9000*4*days,100*360)==2)
check('leap_365F', F(9000*4*days,100*365)==F(144,73))
check('basis_point', F(1,100)/100==F(1,10000))
check('nav', (1050+50-100)==1000)
check('coupon_actual', round(30*(date(2026,4,1)-date(2026,1,1)).days/(date(2026,7,1)-date(2026,1,1)).days,2)==14.92)
check('coupon_30_360', F(1000*6*90,100*360)==15)
check('zero_coupon', F(1000)*F(25,26)**3==F(15625000,17576))
check('call_profit', [max(x-100,0)-6 for x in (100,106,110)]==[-6,0,4])
check('put_profit', [max(100-x,0)-4 for x in (90,96,100)]==[6,0,-4])
f=lambda x: math.exp(1e10*x)
r,info=optimize.newton(f,0.,fprime=lambda x: 1e10*f(x),full_output=True)
check('false_step_convergence',info.converged and info.iterations==1 and r==-1e-10 and abs(f(r)-1/math.e)<1e-15)
x=np.array([0.,1.,3.])
d=np.gradient(x**2,x)
check('uneven_first',np.allclose(d,[1,2,4]))
check('uneven_second',np.isclose(np.gradient(d,x)[1],1) and 2*(4-1)/(3-0)==2)
x=np.arange(4.)
y=np.array([0.,1.,1.1,4.])
p=interpolate.PchipInterpolator(x,y,extrapolate=False)
s=interpolate.CubicSpline(x,y,extrapolate=False)
def jump(fn,order):
    return abs(fn(1-1e-10,order)-fn(1+1e-10,order))
check('pchip',jump(p,1)<1e-8 and jump(p,2)>.1 and np.all(np.diff(p(np.linspace(0,3,501)))>=0))
check('cubic',jump(s,2)<1e-8 and np.isnan(s(4)))
check('linear_endpoints',np.interp(-1,x,y)==y[0] and np.interp(5,x,y)==y[-1])
check('bracket',optimize.bisect(lambda x:x*x-4,0,4)==2)
check('root_result',optimize.root_scalar(lambda x:x*x-2,bracket=(0,2)).converged)
check('stable_sum',special.logsumexp([1000.,1000.])==1000+math.log(2))
check('squared_residuals',np.isclose(optimize.least_squares(lambda z:z[0]-np.array([1.,3.]),[0]).cost,1))
check('constraint',np.isclose(optimize.minimize(lambda z:z[0]**2,[2.],method='SLSQP',bounds=[(1,None)]).x[0],1))
check('step_accuracy',np.expm1(1e-20)==1e-20 and np.exp(1e-20)-1==0)
check('asymmetric',np.isclose(1,2,rtol=.6,atol=0) and not np.isclose(2,1,rtol=.6,atol=0))
check('scale_default',np.isclose(1e-9,0) and not np.isclose(1e-9,0,atol=0))
check('broadcast',not np.broadcast_to([1,2],(2,2)).flags.writeable)
a=np.arange(6.)
check('copy_views',np.shares_memory(a,a[:2]) and not np.shares_memory(a,a[[0,1]]))
check('histogram',np.array_equal(np.histogram([0,1,2],bins=[0,1,2])[0],[1,2]))
check('sample_std',np.std([1,2,3],ddof=1)==1)
check('kurtosis',np.isclose(stats.kurtosis(a,fisher=False)-stats.kurtosis(a),3))
check('skew',abs(stats.skew(a))<1e-14)
check('rank_correlation',np.isclose(stats.spearmanr(a,a**2).statistic,1) and stats.pearsonr(a,a**2).statistic<.99)
A=np.array([[3.,0],[0,2],[0,0]])
b=np.array([3.,4.,6.])
Q,R=np.linalg.qr(A)
check('qr',np.allclose(Q.T@Q,np.eye(2)) and np.allclose(Q@R,A))
check('triangular',np.allclose(linalg.solve_triangular(R,Q.T@b),[1,2]))
check('least_squares',np.allclose(np.linalg.lstsq(A,b,rcond=None)[0],[1,2]))
check('normal_equations',np.isclose(np.linalg.cond(A.T@A),np.linalg.cond(A)**2))
check('condition',np.isclose(np.linalg.cond(A),1.5))
check('rank_threshold',np.linalg.matrix_rank(np.diag([1,1e-10]),tol=1e-9)==1 and np.linalg.matrix_rank(np.diag([1,1e-10]),tol=1e-11)==2)
check('singular_values',np.allclose(np.linalg.svd(A,compute_uv=False),[3,2]))
check('pinv',np.allclose(A@np.linalg.pinv(A)@A,A))
check('norm',np.isclose(np.linalg.norm(A,2),3))
check('eigenvalues',np.allclose(np.linalg.eigvalsh(A.T@A),[4,9]))
check('cholesky',np.allclose(np.linalg.cholesky(A.T@A),np.diag([3,2])))
check('covariance_orientation',np.allclose(np.cov(A,rowvar=False),np.cov(A.T)))
check('product',np.allclose(np.cumprod([1.1,.95,1.08]),[1.1,1.045,1.1286]))
print(len(results),'checks passed')
import sympy as sy
print('SymPy',sy.__version__)
x,y,h,r,t,C,T,g=sy.symbols('x y h r t C T g',real=True)
def identity(name,a,b):
    check(name,sy.simplify(a-b)==0)
identity('B6.08',sy.limit(((1+r)**12-1)/r,r,0),12)
identity('B7.06_log',sy.limit(sy.log(1+h)/h,h,0),1)
identity('B7.06_sin',sy.limit(sy.sin(h)/h,h,0),1)
identity('B7.10',60/F(106,100)+1060/F(106,100)**2,1000)
identity('B8.01',sy.limit(((x+h)**2-x**2)/h,h,0),2*x)
n=sy.symbols('n',integer=True,positive=True)
identity('B8.02',sy.diff(x**n,x),n*x**(n-1))
identity('B8.03',sy.diff(x**2*(3*x+1),x),9*x**2+2*x)
identity('B8.04',sy.diff((1+3*x*x)**-4,x),-24*x/(1+3*x*x)**5)
identity('B8.05',sy.diff(sy.exp(-x*x/2),x),-x*sy.exp(-x*x/2))
poly=3*x**4-2*x**3+5*x-7
for i,diff in enumerate([12*x**3-6*x*x+5,36*x*x-12*x,72*x-12,72],1):
    identity('B8.06_'+str(i),sy.diff(poly,x,i),diff)
circle=x**2+y**2-25
identity('B8.07',-sy.diff(circle,x)/sy.diff(circle,y),-x/y)
identity('B8.10',sy.diff((2*x+1)/(x*x+4),x),(8-2*x-2*x*x)/(x*x+4)**2)
pv=C*sy.exp(-r*t)
identity('B9.06_duration',-sy.diff(pv,r)/pv,t)
identity('B9.06_convexity',sy.diff(pv,r,2)/pv,t*t)
for i,v in enumerate(['8187.307531','-40936.537654','204682.688269']):
    actual=sy.diff(pv,r,i).subs({C:10000,r:sy.Rational(1,25),t:5}).evalf(55)
    check('B9.06_round_'+str(i),abs(actual-sy.Rational(v))<sy.Rational(1,2000000))
identity('B10.03',sy.integrate(600+50*t,(t,0,3)),2025)
identity('B10.04',sy.diff(C*(sy.exp(g*T)-1)/g,T),C*sy.exp(g*T))
identity('B10.06_zero',sy.limit(C*(1-sy.exp(-r*T))/r,r,0),C*T)
spread=sy.symbols('spread',positive=True)
identity('B10.06_tail',sy.integrate(C*sy.exp(-spread*t),(t,0,sy.oo)),C/spread)
print(len(results),'total checks passed')
