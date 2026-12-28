"""Selected 17.7 covariance and trade-report checks; analytic controls."""
import math
import sys
from fractions import Fraction as F
from section_17_07 import covariance_valid, variance, trade_report

def rejected(fn):
    try:
        fn()
    except ValueError:
        return True
    return False

def finite_report():
    # A complete cost is 1e308 * 1000 / 10000 = 1e307.
    r = trade_report((1., 0.), (.5, .5), 1e308, 1000.)
    assert all(math.isfinite(r[k]) for k in ('gross_turnover','gross_traded_notional','modeled_cost')), r
    assert r['gross_turnover'] == 1 and r['gross_traded_notional'] == 1e308
    assert r['modeled_cost'] == float(F(1e308)/10), r

def tiny_cost():
    # Both signed trades and gross are representable, but the modeled cost is not.
    assert rejected(lambda: trade_report((1., 0.), (.5, .5), 1e-323, 1.))

def huge_gross():
    assert rejected(lambda: trade_report((1., 0.), (0., 1.), 1e308, 0.))

def exact_variance():
    x, y = 6.75e154, -7.5e153
    # The first diagonal term exceeds max float; the negative cross term
    # leaves the complete positive form representable.
    want = float(F(.04)*F(x)**2+2*F(.01)*F(x)*F(y)+F(.09)*F(y)**2)
    assert math.isfinite(want) and variance((x,y)) == want

def variance_underflow():
    assert rejected(lambda: variance((1e-170,0.)))

def check(condition):
    assert condition

cases = {
    'cov-positive-definite': lambda: check(covariance_valid(((.04,.01),(.01,.09)))),
    'cov-zero': lambda: check(covariance_valid(((0.,0.),(0.,0.)))),
    'cov-small-indefinite': lambda: check(not covariance_valid(((1e-8,2e-8),(2e-8,1e-8)))),
    'cov-small-asymmetric': lambda: check(not covariance_valid(((1.,0.),(1e-13,1.)))),
    'cov-huge-rank-one': lambda: check(covariance_valid(((1e200,1e200),(1e200,1e200)))),
    'cov-huge-indefinite': lambda: check(not covariance_valid(((1e200,2e200),(2e200,1e200)))),
    'cov-tiny-indefinite': lambda: check(not covariance_valid(((1e-200,2e-200),(2e-200,1e-200)))),
    'cov-negative-diagonal': lambda: check(not covariance_valid(((-1.,0.),(0.,1.)))),
    'trade-finite-complete-cost': finite_report,
    'trade-unreportable-gross': huge_gross,
    'trade-tiny-unreportable-cost': tiny_cost,
    'trade-tiny-unreportable-signed': lambda: check(rejected(lambda: trade_report((1.,0.),(.5,.5),5e-324,0.))),
    'trade-no-change': lambda: check(trade_report((.5,.5),(.5,.5),1e308,1e308)==dict(signed_trades=(0.,0.),within_limits=None,gross_turnover=0.,gross_traded_notional=0.,modeled_cost=0.)),
    'variance-finite-complete': exact_variance,
    'variance-tiny-nonzero': variance_underflow,
}
if __name__ == '__main__':
    failed = 0
    for name, case in cases.items():
        try:
            case()
        except Exception as exc:
            failed += 1
            print(f'FAIL {name}: {type(exc).__name__}: {exc}')
        else:
            print(f'PASS {name}')
    print(f'{len(cases)-failed}/{len(cases)} passed')
    sys.exit(bool(failed))
