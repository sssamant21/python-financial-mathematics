"""Two contiguous synthetic price intervals; only the adapter is supplemental."""
import json,re,runpy
from pathlib import Path
from fractions import Fraction as F
here=Path(__file__).resolve().parent
project=runpy.run_path(str(here/'project19_contract.py'))['ns']
doc,=here.parents[1].glob('chapter-21/21.09-*.md')
code,=[s for s in re.findall(r'^```python\n(.*?)^```',doc.read_text(),re.M|re.S) if 'def linked_return(' in s]
env={}
exec(compile(code,str(doc),'exec'),env)
rows=json.loads(project['example']())
last=dict(rows[1],observation_date='2026-01-07',available_at='2026-01-07T22:00:00Z',close='100.00')
rates=[]
for pair in (rows,[rows[1],last]):
    payload,_=project['run_pipeline'](json.dumps(pair).encode(),last['available_at'])
    record=json.loads(payload)
    rate=float(record['simple_return'])
    assert rate==env['simple_price_return'](*(float(r['close']) for r in pair))
    rates.append(rate)
try: env['linked_return']([record['simple_return']])
except ValueError: pass
else: raise AssertionError('text accepted as a float')
linked=env['linked_return'](rates)
assert linked==float((1+F(rates[0]))*(1+F(rates[1]))-1)
assert 0 < abs(linked) < 1e-17
print('Price round trip: exact endpoint return zero; linked represented rates:',linked)
