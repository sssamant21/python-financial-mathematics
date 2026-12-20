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
from math import isclose
def link(left,right,*,guard):
    rates=[]
    for pair in (left,right):
        output,_=producer['run_pipeline'](json.dumps(pair).encode(),'2026-01-07T22:00:00Z')
        rates.append(float(json.loads(output)['simple_return']))
    if guard and left[-1]!=right[0]:
        raise ValueError('different boundary observation')
    return consumer['linked_return'](rates)
left,right=rows[:2],rows[1:]
assert isclose(link(left,right,guard=True),.04,abs_tol=1e-15,rel_tol=0)
revised=[dict(right[0],close='100.00'),right[1]]
# Individually valid pairs give (101.5/100)*(104/100)-1, not 104/100-1.
assert isclose(link(left,revised,guard=False),.0556,abs_tol=1e-15,rel_tol=0)
try: link(left,revised,guard=True)
except ValueError as exc: assert str(exc)=='different boundary observation'
else: raise AssertionError('mixed revisions accepted')
print('shared record: 4%; unguarded revision mismatch: 5.56%; guarded mismatch rejected')

# The revised availability instant is still eligible. Price arithmetic alone
# cannot distinguish these two histories.
later=[dict(right[0],available_at='2026-01-06T23:00:00Z'),right[1]]
assert later[0]['available_at'] != left[-1]['available_at']
assert isclose(link(left,later,guard=False),.04,abs_tol=1e-15,rel_tol=0)
try: link(left,later,guard=True)
except ValueError as exc: assert str(exc)=='different boundary observation'
else: raise AssertionError('metadata-only revision accepted')
print('metadata-only mismatch: unchanged 4% endpoint; guarded mismatch rejected')

from datetime import datetime
alias=[dict(right[0],available_at='2026-01-06T17:00:00-05:00'),right[1]]
assert datetime.fromisoformat(alias[0]['available_at'])==datetime.fromisoformat(left[-1]['available_at'].replace('Z','+00:00'))
assert isclose(link(left,alias,guard=False),.04,abs_tol=1e-15,rel_tol=0)
try: link(left,alias,guard=True)
except ValueError as exc: assert str(exc)=='different boundary observation'
else: raise AssertionError('different source spelling accepted')
assert isclose(link(left,json.loads(json.dumps(right,sort_keys=True,indent=2)),guard=True),.04,abs_tol=1e-15,rel_tol=0)
print('equivalent instant, distinct field rejected; reformatted JSON accepted')

for first,second in ((left[::-1],right),(left,right[::-1])):
    try: link(first,second,guard=True)
    except ValueError as exc: assert str(exc)=='same instrument and increasing dates required'
    else: raise AssertionError('reversed records accepted')
# Each pair is internally ordered, but intervals are swapped.
assert isclose(link(right,left,guard=False),.04,abs_tol=1e-15,rel_tol=0)
try: link(right,left,guard=True)
except ValueError as exc: assert str(exc)=='different boundary observation'
else: raise AssertionError('reversed intervals accepted')
print('both reversed pairs rejected by producer; swapped intervals rejected by adapter')

# Jan 2 to Jan 6 spans a weekend. No daily interpolation is required.
start=dict(left[0],observation_date="2026-01-02",available_at="2026-01-02T22:00:00Z")
assert isclose(link([start,left[1]],right,guard=True),.04,abs_tol=1e-15,rel_tol=0)
# Two individually ordered pairs omit Jan 5 -> Jan 6, with equal closes
# on those dates. The endpoint arithmetic cannot detect the missing join.
jan5=dict(left[1],observation_date="2026-01-05",available_at="2026-01-05T22:00:00Z")
assert isclose(link([start,jan5],right,guard=False),.04,abs_tol=1e-15,rel_tol=0)
try: link([start,jan5],right,guard=True)
except ValueError as exc: assert str(exc)=='different boundary observation'
else: raise AssertionError('missing join accepted')
print('weekend span accepted; missing join rejected despite identical endpoint return')
