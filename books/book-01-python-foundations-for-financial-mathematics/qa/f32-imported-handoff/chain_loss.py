import runpy
from pathlib import Path
from fractions import Fraction
h = runpy.run_path(str(Path(__file__).with_name('interval_link.py')))
for k in (26,27):
    rows = [dict(row,close=str(2**e)) for row,e in zip([*h['first'],h['ctx']['last']],(2*k,k,0))]
    pairs = [rows[:2],rows[1:]]
    assert all(h['link']([p]) == Fraction(1,2**k)-1 for p in pairs)
    exact = Fraction(1,2**(2*k))-1
    if k == 26: assert h['link'](pairs) == exact
    else:
        try: result = h['link'](pairs)
        except ValueError as exc: assert str(exc) == 'return outside reportable float range'
        else: raise AssertionError(f'{exact} became {result}')
print('Two 2^-26 factors transferred; two 2^-27 factors rejected.')
