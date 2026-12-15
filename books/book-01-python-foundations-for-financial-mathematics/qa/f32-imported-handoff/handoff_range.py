"""Probe the decimal-return to binary64 conversion outside the receipt fixtures."""
import json,runpy
from pathlib import Path
from fractions import Fraction
h=runpy.run_path(str(Path(__file__).with_name('interval_link.py')))
def pair(n):
    first,last=h['first']
    return [dict(first,close='1'),dict(last,close='1.'+'0'*(n-1)+'1')]
for n in (300,330):
    rows=pair(n)
    data,_=h['ctx']['project']['run_pipeline'](json.dumps(rows).encode(),'2026-01-10T22:00:00Z')
    exact=Fraction(1,10**n)
    assert Fraction(json.loads(data)['simple_return'])==exact
    if n==300: assert h['link']([rows])==float(exact)
    else:
        try: h['link']([rows])
        except ValueError as exc: assert str(exc)=='return outside binary64 handoff range'
        else: raise AssertionError('nonzero chapter return silently became zero')
print('Representable 1e-300 transferred; nonzero 1e-330 rejected at adapter')
