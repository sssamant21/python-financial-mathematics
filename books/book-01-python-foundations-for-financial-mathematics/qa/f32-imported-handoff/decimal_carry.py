from fractions import Fraction as Q
from pathlib import Path
import json,re
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.14*')
code,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
ns={'__name__':'listing'};exec(compile(code,str(doc),'exec'),ns)
# At the last 28-digit coefficient below 0.1 the retained digit is odd.
base=10**30
for sign in (-1,1):
    for delta in (-6,-5,-4,0):
        change=sign*(10**29+delta)
        rows=json.loads(ns['example']())
        rows[0]['close']=str(base); rows[1]['close']=str(base+change)
        out,_=ns['run_pipeline'](json.dumps(rows).encode(),rows[1]['available_at'])
        text=json.loads(out)['simple_return']
        want=Q(sign*(10**29-(10 if delta==-6 else 0)),base)
        assert Q(text)==want
        print(sign,delta,text)
