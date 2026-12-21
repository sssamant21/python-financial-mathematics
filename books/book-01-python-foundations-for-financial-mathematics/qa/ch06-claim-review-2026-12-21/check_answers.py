"""Check selected answer-display details and independently derive the fixtures.
This is not execution of the worked prose or an independent grading of all prompts.
Usage: python check_answers.py BOOK_ROOT
"""
from pathlib import Path
from fractions import Fraction as F
import sys,re
p=next((Path(sys.argv[1])/'chapter-06').glob('6.17-solutions*'))
s=p.read_text().split('## Complete Runnable Reference Suite')[0]
answers={int(n):body for n,body in re.findall(r'(?ms)^### Solution (\d+) —[^\n]+\n(.*?)(?=^### Solution|\Z)',s)}
tests=[]
def check(num, label, expected, detail):
    passed=all(x in answers[num] for x in detail)
    tests.append(passed)
    print('PASS' if passed else 'FAIL',num,label,'independent expected:',expected)
source=[100.,101.,102.];source[1]=0.;copy=source[1:];copy[0]=9.
check(3,'source after both edits',source,['[100., 0., 102.]','assigning 9'])
p0=[100,100];p1=[[110,95],[80,105]]
r=[[F(y-x,x) for x,y in zip(p0,row)] for row in p1]
check(5,'output axes and shape',(len(r),len(r[0]),r),['output has shape (2,2)','[[.10,-.05],[-.20,.05]]'])
pv=sum(F(c)/(F(21,20)**t) for c,t in zip([100,100,1100],[1,2,3]))
check(7,'vector and scalar discounted cash flow',str(pv)+' = '+format(float(pv),'.9f'),['np.sum(c / 1.05**t)','100/1.05 + 100/1.05² + 1100/1.05³',format(float(pv),'.9f')])
x,y=F(2),F(1);residual=[2*x+y-5,x+3*y-5]
check(11,'two equation residual',residual,['2×2+1=5','2+3×1=5','residual [0,0]'])
q=[6,3,1];p0=[100]*3;weights=[F(x*price,1000) for x,price in zip(q,p0)]
p1=[[110,95,100],[80,105,100],[100,100,100]]
returns=[sum(w*F(y-x,x) for w,x,y in zip(weights,p0,row)) for row in p1]
pnl=[sum(x*y for x,y in zip(q,row))-1000 for row in p1]
assert [1000*x for x in returns]==pnl
check(19,'opening weight reconciliation',(weights,returns,pnl),['Opening weights [.6,.3,.1]','.6×.10 + .3×(−.05) = .045','.6×(−.20) + .3×.05 = −.105'])
print('TOTAL',sum(tests),'PASS',len(tests)-sum(tests),'FAIL')
sys.exit(not all(tests))
