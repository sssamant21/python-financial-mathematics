from fractions import Fraction as Q
from pathlib import Path
import json,re
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.14*')
code,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
ns={'__name__':'listing'};exec(compile(code,str(doc),'exec'),ns)
for a,b,q,exp in [('12.3','12.30045',Q(3,82000),-5),('12.30045','12.3',Q(-3,82003),-5),('1.20000','1.2',Q(0),0),('9007199254740992.0','9007199254740992.01',Q(1,900719925474099200),-18)]:
    rows=json.loads(ns['example']());rows[0]['close']=a;rows[1]['close']=b
    out,_=ns['run_pipeline'](json.dumps(rows).encode(),rows[1]['available_at'])
    text=json.loads(out)['simple_return']
    unit=Q(10)**(exp-27)
    assert not q or Q(10)**exp<=abs(q)<Q(10)**(exp+1)
    assert Q(text)==round(q/unit)*unit
    print(a,b,text)
