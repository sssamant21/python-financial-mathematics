"""Source listings with a supplemental two-interval adapter and call count."""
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
rows=json.loads(producer['example']())
rows.append(dict(rows[-1],close="104.00",observation_date="2026-01-07",available_at="2026-01-07T22:00:00Z"))
calls=[]
def chain(t):
    rates=[]
    for i in range(2):
        data,_=producer['run_pipeline'](json.dumps(rows[i:i+2]).encode(),t)
        rates.append(float(json.loads(data)['simple_return']))
    calls.append(tuple(rates))
    return consumer['linked_return'](rates)
try: chain('2026-01-07T21:59:59.999999Z')
except ValueError as exc: assert str(exc)=='record unavailable at decision time'
else: raise AssertionError('partial chain accepted')
assert not calls
import math
assert math.isclose(chain('2026-01-07T22:00:00Z'),float(Fraction(104,100)-1),abs_tol=1e-15,rel_tol=0)
assert len(calls)==1 and len(calls[0])==2
print('early chain rejected before linking; eligible chain returned 4% within 1e-15')
