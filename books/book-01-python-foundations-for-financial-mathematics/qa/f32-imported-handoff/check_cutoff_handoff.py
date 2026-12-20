"""Source listings with a supplemental one-interval adapter and call count."""
from pathlib import Path
from fractions import Fraction
import json,re
root=Path(__file__).resolve().parents[2]
def listing(pattern, fence, marker):
    doc,=root.glob(pattern)
    block,=[x for x in re.findall('^'+fence+'python\n(.*?)^'+fence,doc.read_text(),re.M|re.S) if marker in x]
    ns={'__name__':'source'}
    exec(block,ns)
    return ns
producer=listing('chapter-19/19.14*','~~~','def run_pipeline')
consumer=listing('chapter-21/21.09*',chr(96)*3,'def linked_return')
raw=producer['example']()
calls=[]
def bridge(cutoff):
    data,m=producer['run_pipeline'](raw,cutoff)
    rate=Fraction(json.loads(data)['simple_return'])
    calls.append(m['decision_utc'])
    return consumer['linked_return']([float(rate)])
for t in ['2026-01-06T22:00:00Z','2026-01-07T03:30:00+05:30']:
    assert bridge(t)==float(Fraction(10150-10000,10000))
try: bridge('2026-01-06T21:59:59.999999Z')
except ValueError as exc: assert str(exc)=='record unavailable at decision time'
else: raise AssertionError('early cutoff accepted')
assert calls==['2026-01-06T22:00:00+00:00']*2
print('two eligible consumer calls; no call for the ineligible batch')
