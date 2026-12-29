"""Recalculate cited examples using exact rational arithmetic before rounding."""
from fractions import Fraction as Q
from decimal import Decimal, localcontext
import csv
tests=[]
def test(page,what,formula,result,expected):
 with localcontext() as c:
  c.prec=60
  n=Decimal(result.numerator)/result.denominator
  assert n.quantize(Decimal(expected))==Decimal(expected),(page,n,expected)
 tests.append([page,what,formula,str(result),expected])
test('A9.10','effective percent','100*((1+.06/12)^12-1)',100*((1+Q(6,1200))**12-1),'6.16778119')
test('A9.10','balance','10000*(1+.06/12)^12',10000*(1+Q(6,1200))**12,'10616.78')
pv=sum(100*Q(10,11)**i for i in (1,2,3))
test('A10.03','ordinary annuity','sum of three discounted payments',pv,'248.6852')
test('A10.03','one-period delay','PV / 1.1',pv*Q(10,11),'226.0775')
test('A10.13','IRR percent','100*(110/100-1)',100*(Q(110,100)-1),'10')
test('A12.13','slope in basis points','(4.5-3)*100',150,'150')
test('A12.14','zero coupon','1000/(1.04)^3',1000*Q(25,26)**3,'889.00')
test('A12.15','forward percent','100*(1.035^2/1.03-1)',100*(Q(207,200)**2/Q(103,100)-1),'4.0024')
test('A12.15','continuous forward percent','2*4-3',2*4-3,'5')
test('A13.09','TWR percent','100*(110/100*144/160-1)',100*(Q(110,100)*Q(144,160)-1),'-1')
test('A13.10','XNPV','-100+120/1.10',-100+120*Q(10,11),'9.09')
test('A13.10','XIRR percent','100*(120/100-1)',100*(Q(120,100)-1),'20')
test('B4.06','linked percent','100*(110/100*152/160-1)',100*(Q(110,100)*Q(152,160)-1),'4.5')
test('B4.06','compounded percent','100*(1.10*.95*1.08-1)',100*(Q(11,10)*Q(95,100)*Q(108,100)-1),'12.86')
test('B6.05','growing perpetuity','100/(.05-.02)',Q(10000,3),'3333.33')
test('B6.05','beginning timing','105/(.05-.02)',Q(10500,3),'3500')
for y,amount in [(0,'100'),(10,'-86.77686'),(5,'0')]:
 v=Q(100,100+y)
 test('B7.07','yield residual at '+str(y)+' percent','50v+1050v^2-1000',50*v+1050*v*v-1000,amount)
with open('examples.csv','w') as f:
 w=csv.writer(f);w.writerow(['section','quantity','calculation','exact','reported']);w.writerows(tests)
