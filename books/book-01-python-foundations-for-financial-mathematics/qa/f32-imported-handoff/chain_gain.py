import runpy
from pathlib import Path
from fractions import Fraction
h = runpy.run_path(str(Path(__file__).with_name('interval_link.py')))
for power in (150,155):
    rows = [dict(row,close=str(10**e)) for row,e in zip([*h['first'],h['ctx']['last']],(0,power,2*power))]
    pairs = [rows[:2],rows[1:]]
    r=float(10**power-1)
    assert all(h['link']([p])==r for p in pairs)
    exact=(1+Fraction(r))**2-1
    if power==150: assert h['link'](pairs)==float(exact)
    else:
        try: float(exact)
        except OverflowError: pass
        else: raise AssertionError('oracle should overflow')
        try: h['link'](pairs)
        except ValueError as exc: print('Consumer rejected cumulative overflow:',exc)
        else: raise AssertionError('unreportable chain accepted')
print('Finite control and four individual transfers passed.')
