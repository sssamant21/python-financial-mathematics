"""Shared endpoint must have the same availability instant, even at equal prices."""
import runpy
from pathlib import Path
ctx=runpy.run_path(str(Path(__file__).with_name('interval_link.py')))
def probe(stamp):
    second=[dict(ctx['second'][0], available_at=stamp),ctx['second'][1]]
    return ctx['link']([ctx['first'],second])
assert probe('2026-01-06T17:00:00-05:00')==ctx['ctx']['linked']
for stamp,message in [('2026-01-06T22:00:01Z','interval boundary mismatch'),
                      ('2026-01-11T22:00:00Z','record unavailable at decision time')]:
    try: probe(stamp)
    except ValueError as exc: assert str(exc)==message
    else: raise AssertionError(('changed release accepted',stamp))
print('Equivalent instant accepted; changed release and future release rejected')
