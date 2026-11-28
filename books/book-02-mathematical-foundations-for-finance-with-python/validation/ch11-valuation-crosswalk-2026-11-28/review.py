import hashlib, json, math, subprocess, sys
from pathlib import Path
p=Path(__file__).resolve().parents[2]/'chapter-11/code'
sys.path.insert(0,str(p))
import section_11_03 as m
print('source SHA256',hashlib.sha256((p/'section_11_03.py').read_bytes()).hexdigest())
V=m.Vector
def v(xs): return V(tuple('ABC'[:len(xs)]),tuple(xs),'number')
count=0
def near(a,b):
    global count
    assert math.isclose(a,b,rel_tol=1e-12,abs_tol=1e-14),(a,b)
    count+=1
def reject(fn):
    global count
    try: fn()
    except ValueError: count+=1; return
    raise AssertionError('expected rejection')
for x,y,z in [([2,3,4],[5,-1,2],15),([1,2],[3,4],11),([2,-3],[2,-3],13),([1,0],[0,1],0)]:
    near(m.dot(v(x),v(y)),z); near(m.dot(v(y),v(x)),z)
prices=V(('A','B','C'),(100,50,25),'USD/share')
hold=V(('C','A','B'),(10,2,4),'shares')
short=V(('C','A','B'),(10,2,-4),'shares')
near(m.market_value(V(('A','B'),(100,50),'USD/share'),V(('A','B'),(2,4),'shares')),400)
near(m.market_value(prices,hold),650)
near(m.market_value(prices,short),250)
near(m.gross_notional(prices,short),650)
near(m.weighted_return(V(('A','B','C'),(.5,.3,.2),'weight'),V(('C','A','B'),(.04,.02,-.01),'simple_return')),15/1000)
near(m.factor_pnl(V(('X','Y'),(10000,-5000),'USD/factor_unit','factor'),V(('Y','X'),(-.02,.01),'factor_unit','factor')),200)
near(m.dot(v([2,3]),v([4,6])),m.dot(v([2,3]),v([1,2]))+m.dot(v([2,3]),v([3,4])))
reject(lambda:m.market_value(prices,V(('A','B'),(2,4),'shares')))
reject(lambda:m.market_value(prices,V(('A','B','C'),(2,4,10),'USD')))
reject(lambda:m.weighted_return(V(('A','B'),(.4,.4),'weight'),V(('A','B'),(.1,.2),'simple_return')))
report=json.loads(subprocess.check_output([sys.executable,str(p/'section_11_03.py')]))
for key,val in dict(portfolio_value_USD=650,signed_short_portfolio_value_USD=250,gross_short_portfolio_notional_USD=650,weighted_simple_return=.015,linear_factor_pnl_USD=200).items(): near(report[key],val)
assert report['runtime_certified'] is False and report['independent_review_completed'] is False
count+=2
subprocess.run([sys.executable,'-m','compileall','-q',str(p/'section_11_03.py'),str(p/'check_section_11_03.py')],check=True)
subprocess.run([sys.executable,str(p/'check_section_11_03.py')],check=True)
print(count,'supplemental predicates passed')
