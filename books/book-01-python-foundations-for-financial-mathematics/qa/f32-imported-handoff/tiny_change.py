"""Exercise exact manuscript producer with changes below unit-price precision."""
import re,json
from fractions import Fraction
from pathlib import Path
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.14*')
code,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.S|re.M)
ns={'__name__':'listing'};exec(compile(code,str(doc),'exec'),ns)
for k in (28,40,324):
    for sign in (-1,0,1):
        rows=json.loads(ns['example']())
        rows[0]['close']=str(10**k);rows[1]['close']=str(10**k+sign)
        payload,_=ns['run_pipeline'](json.dumps(rows).encode(),rows[1]['available_at'])
        got=Fraction(json.loads(payload)['simple_return'])
        assert got==Fraction(sign,10**k)
        print('scale',k,'change',sign,'exact decimal retained; binary64',float(got))
