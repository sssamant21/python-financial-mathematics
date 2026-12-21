"""Supplemental selected answer completeness checks, separate from native source methods."""
import csv, re, sys
from fractions import Fraction as F
from pathlib import Path
from io import StringIO
p=next((Path(sys.argv[1])/'chapter-07').glob('7.18-solutions-*'))
text=p.read_text()
answers={int(n):s for n,s in re.findall(r'(?ms)^### Solution (\d+) [^\n]*\n(.*?)(?=^### Solution|^## |\Z)',text)}
assert len(answers)==20
checks=[]
def contains(n,label,*expected):
    checks.append((n,label,all(x in answers[n] for x in expected),expected))
contains(2,'explicit Series metadata and values','A=600.0','B=300.0','opening_value','index name asset','float64')
values=dict(A=600,B=300,C=100)
contains(4,'requested selection in order',f'C={values["C"]} and A={values["A"]} in that order')
rows=list(csv.DictReader(StringIO('asset,price\n00123,100\nNA,80\n')))
contains(5,'literal identifiers and parsed numbers','['+', '.join(x['asset'] for x in rows)+']',str([int(x['price']) for x in rows]))
eligible=sorted([(a,v) for a,v,s in [('B',600,'equity'),('A',600,'equity'),('C',300,'equity'),('D',800,'bond')] if s=='equity' and v>=300],key=lambda x:(-x[1],x[0]))
contains(12,'eligible mask/query and sorted values',f'{eligible[0][0]} and {eligible[1][0]} are selected in that order, both with value {eligible[0][1]}','same three eligible records','market_value >= @floor and sector == @sector')
bars=[[100,102,100,102],[101,101,101,101]]
contains(16,'all three bins and volumes',str(bars[0]).replace(' ',''),'volume 30','all OHLC fields and volume are NaN',str(bars[1]).replace(' ',''),'volume 5')
a=[100,110,99];b=[200,None,220];r=[F(a[i],a[i-1])-1 for i in range(1,3)]
contains(19,'price matrix and return matrix','A='+str(a).replace(' ',''),'B=[200,NaN,220]','[NaN,.1,-.1]','[NaN,NaN,NaN]')
assert r==[F(1,10),F(-1,10)]
contains(20,'expected cells, source records, both path flags, endpoint and linked outputs','five source records','six cells','3/3 prices, complete path true, endpoint -.01 and linked -.01','2/3 prices, complete path false, endpoint .10 and linked unknown')
for n,label,ok,expect in checks:print('PASS' if ok else 'FAIL',n,label,expect)
print('TOTAL',sum(x[2] for x in checks),'passed',sum(not x[2] for x in checks),'failed')
sys.exit(not all(x[2] for x in checks))
