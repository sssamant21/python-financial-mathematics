from fractions import Fraction as Q
from pathlib import Path
import json,re
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.14*')
code,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
ns={'__name__':'listing'};exec(compile(code,str(doc),'exec'),ns)
# Price ticks of 10^-30; first two 28-digit report midpoints above 0.1
# are 50 and 150 ticks, with the even choices at 0 and 200 ticks.
for sign in (-1,1):
    for offset,expected in [(49,0),(50,0),(51,100),(149,100),(150,200),(151,200)]:
        rows=json.loads(ns['example']())
        rows[0]['close']=str(10**30)
        rows[1]['close']=str(10**30+sign*(10**29+offset))
        out,_=ns['run_pipeline'](json.dumps(rows).encode(),rows[1]['available_at'])
        text=json.loads(out)['simple_return']
        assert Q(text)==Q(sign*(10**29+expected),10**30)
        print(sign,offset,text)
