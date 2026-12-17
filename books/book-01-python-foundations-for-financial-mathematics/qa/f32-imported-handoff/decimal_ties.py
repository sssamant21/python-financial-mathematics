from fractions import Fraction as Q
from pathlib import Path
import json,re
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.14*')
code,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
ns={'__name__':'listing'};exec(compile(code,str(doc),'exec'),ns)
base=10**30
for sign in (-1,1):
    for k in (10**27,10**27+1):
        for digit in (4,5,6):
            rows=json.loads(ns['example']())
            rows[0]['close']=str(base); rows[1]['close']=str(base+sign*(10*k+digit))
            out,_=ns['run_pipeline'](json.dumps(rows).encode(),rows[1]['available_at'])
            expected=k+(digit>5 or (digit==5 and k%2==1))
            got=Q(json.loads(out)['simple_return'])
            assert got==Q(sign*expected*10,base)
            print(sign,k%2,digit,got)
