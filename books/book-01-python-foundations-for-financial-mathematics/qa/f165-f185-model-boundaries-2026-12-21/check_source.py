"""Exact manuscript execution and independent model-boundary expectations.

Run with normal Python (not -O), NumPy not required, mpmath installed.
New API checks are explicitly labeled extensions on the baseline.
"""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import math
import re
import sys
import mpmath as mp

ROOT = Path(__file__).resolve().parents[2]
mp.mp.dps = 85

def load(section, classname):
    p = next((ROOT / ('chapter-' + section.split('.')[0])).glob(section + '-*.md'))
    data = p.read_bytes()
    code = next(c for _,c in re.findall(r'(?ms)^(`{3,}|~{3,})python[^\n]*\n(.*?)^\1[ \t]*$',data.decode()) if classname in c)
    print(section, 'manuscript_sha256', hashlib.sha256(data).hexdigest(),
          'listing_sha256', hashlib.sha256(code.encode()).hexdigest())
    ns = {'__name__': 'source_review'}
    exec(compile(code, str(p), 'exec'), ns)
    return ns

integ = load('17.08','class IntegrationTests')
sim = load('18.11','class PortfolioTests')
risk = load('18.12','class RiskTests')
print('Python', sys.version.split()[0], 'mpmath', mp.__version__)
counts = dict(PASS=0, FAIL=0)
limitations = 0

def check(label, f):
    try:
        if not f():
            raise AssertionError('predicate false')
    except Exception as e:
        counts['FAIL'] += 1
        print('FAIL', label, repr(e))
    else:
        counts['PASS'] += 1
        print('PASS', label)

def reject(f):
    try:
        f()
    except ValueError:
        return True
    return False

# Independent tail integral. Transform x=z+t, factor out phi(z), then
# integrate the remaining positive integrand on [0,+infinity].
# This deliberately does not call erfc or subtract from 1.
def oracle(z):
    z = mp.mpf(str(z))
    density = mp.exp(-z*z/2)/mp.sqrt(2*mp.pi)
    return density*mp.quad(lambda t: mp.exp(-z*t-t*t/2), [0,1,4,12,mp.inf])

for z in [0, .01, .5, 1, 2, 3, 5, 6, 8, 9, 12, 16, 20]:
    expected = oracle(z)
    density = mp.exp(-mp.mpf(str(z))**2/2)/mp.sqrt(2*mp.pi)
    print('oracle',z,mp.nstr(expected,18),'float complement',1-float(1-expected))
    if z:
        check(f'Mills interval {z}',lambda: density*z/(1+z*z)<expected<density/z)
    check(f'extension direct tail {z}',lambda: abs(mp.mpf(integ['normal_tail_probability'](z))-expected)/expected < mp.mpf('1e-12'))
for a,b in zip([0, .01, .5, 1, 2, 3, 5, 6, 8, 9, 12, 16],[.01,.5,1,2,3,5,6,8,9,12,16,20]):
    check(f'extension monotonic {a} {b}',lambda: 0 < integ['normal_tail_probability'](b) < integ['normal_tail_probability'](a) <= .5)
for z in [-1, 20.00001, True, '3', float('nan'), float('inf'), -float('inf'),10**400]:
    check(f'extension tail rejection {str(z)[:24]}',lambda: reject(lambda: integ['normal_tail_probability'](z)))
for z in [0,1,3]:
    # Historical integrated central CDF remains the pedagogical algorithm.
    check(f'integrated central CDF {z}',lambda: abs(mp.mpf(integ['normal_cdf_integrated'](z,2000))-(1-oracle(z))) < mp.mpf('1e-10'))
check('integrated domain remains bounded',lambda: reject(lambda:integ['normal_cdf_integrated'](7)))

# Actual existing terminal path loses small nonzero returns. This is a
# limitation of the composed reporting workflow, not a converter arithmetic bug.
def prior_loss(initial,r):
    terminal=float(F(str(initial))*(1+F(str(r))))
    return risk['losses_from_values'](initial,[terminal],allow_negative_terminal=True)[0]

def close(a,b):
    if b == 0:
        return a == 0
    return math.isclose(float(a),float(b),rel_tol=2e-15,abs_tol=0)

for initial,r in [(100,-1e-18),(100,1e-18),(10**23,-1e-20),
                  (100,-1.2),(100,-1),(100,0),(100,.2),(100,-.5)]:
    expected=-F(str(initial))*F(str(r))
    old=prior_loss(initial,r)
    print('terminal handoff', initial,r,'prior loss',old,'expected',str(expected))
    if not close(old,expected):
        if abs(r) >= 1e-17 or old != 0 or expected == 0:
            raise AssertionError('unexpected prior composed-path discrepancy')
        limitations += 1
        print('LIMIT prior terminal reporting cannot preserve this nonzero loss')
    else:
        check(f'prior composed path {initial} {r}',lambda:close(old,expected))
    check(f'extension direct loss {initial} {r}',lambda:close(risk['losses_from_returns'](initial,[r],allow_signed_model=True)[0],expected))
for r in [-1.00000001,-2,True,float('nan'),float('inf'),'0.1']:
    check(f'extension ordinary loss rejects {r}',lambda:reject(lambda:risk['losses_from_returns'](100,[r])))
for initial,returns,policy in [(0,[.1],False),(-1,[.1],False),(100,[],False),(100,{.1},False),(100,[.1],1),(1e-300,[1e-300],False),(1e308,[2],True)]:
    check(f'extension invalid loss {initial} {returns} {policy}',lambda:reject(lambda:risk['losses_from_returns'](initial,returns,allow_signed_model=policy)))
for r in [-1,-.5,0,.5]:
    check(f'extension ordinary supported {r}',lambda:close(risk['losses_from_returns'](100,[r])[0],-100*F(str(r))))

# Signed normal source simulation and direct loss reporting: preserve all paths;
# VaR/ES oracle uses probability interval overlaps, not the implementation's count formula.
for label, rows in [('tiny',[(0,0,-1e-18),(0,0,1e-18),(0,0,0)]),
                    ('signed',sim['simulate'](128,42,0,0,2,2,1,.5,.5))]:
    expected=[-100*F(str(row[2])) for row in rows]
    summary=sim['summarize'](rows,100)
    def observed():
        return risk['losses_from_returns'](100,[row[2] for row in rows],allow_signed_model=True)
    check(label+' extension order and count',lambda:len(observed())==len(expected) and all(close(a,b) for a,b in zip(observed(),expected)))
    check(label+' extension frequency',lambda:close(risk['loss_frequency'](observed()),summary['loss_frequency']))
    ordered=sorted(expected,reverse=True)
    for alpha in [F(1,2), F(3,4), F(9,10)]:
        tail=1-alpha
        es=sum(x*max(F(0),min(tail,F(i+1,len(ordered)))-F(i,len(ordered))) for i,x in enumerate(ordered))/tail
        var=sorted(expected)[math.ceil(alpha*len(expected))-1]
        check(label+f' extension VaR {alpha}',lambda:close(risk['nearest_rank_var'](observed(),float(alpha)),var))
        check(label+f' extension ES {alpha}',lambda:close(risk['empirical_es'](observed(),float(alpha)),es))
print('SUMMARY',counts,'known prior composed-path limitations',limitations)
# Baseline is purposefully allowed to fail; corrected prior workflow remains
# a documented unsuitable method, so only new and historical supported cases
# should pass there. Log both separately.
sys.exit(bool(counts['FAIL']))
