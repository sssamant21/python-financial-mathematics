"""Independent price-path, regression and input checks. Run from Book 1."""
from fractions import Fraction as F
from pathlib import Path
import math, random, tempfile, types
import numpy as np
from scipy import stats
import audit as a

m = types.ModuleType("financial_statistics_toolkit")
exec(max(a.code(15,14),key=len),m.__dict__)
rng = random.Random(20261223)
count = 0
def check(x,y):
    global count
    if not math.isclose(x,float(y),rel_tol=1e-10,abs_tol=1e-12):
        raise AssertionError((x,y))
    count += 1

for i in range(100):
    n = rng.choice([6,12,24,36])
    p,b = [[rng.randrange(9000,11001) for _ in range(n+1)] for _ in range(2)]
    report = m.report(p,b,3)
    y,x = (np.diff(v)/np.array(v[:-1]) for v in (p,b))
    design = np.column_stack((np.ones(n), x))
    alpha,beta = np.linalg.lstsq(design,y,rcond=None)[0]
    residual = y-alpha-beta*x
    sse = residual@residual
    for key,expected in dict(mean_return=y.mean(),volatility=y.std(ddof=1),
                             cumulative_return=F(p[-1],p[0])-1,
                             correlation=np.corrcoef(x,y)[0,1]).items():
        check(report[key],expected)
    for key,expected in dict(alpha=alpha,beta=beta,r2=1-sse/(n*y.var()),sse=sse).items():
        check(report['regression'][key],expected)
    for actual,ref in zip(report['normal_ci_approx'],stats.norm.interval(.95,loc=y.mean(),scale=stats.sem(y)),strict=True):
        check(actual,ref)
    for actual,ref in zip(report['rolling_mean'],np.convolve(y,np.ones(3)/3,'valid'),strict=True):
        check(actual,ref)
print(count,"comparisons on 100 price histories passed")
for start in [3,7,1001,10**8+3,3*10**15]:
    for end in [start, start+1, start*2, start//2]:
        path = [start,1,start,end]
        gross = math.prod(F(y,x) for x,y in zip(path,path[1:]))
        actual = m.report(path,[100,101,99,102])['cumulative_return']
        if actual != float(gross-1):
            raise AssertionError((actual,gross))
        count += 1
print("20 exact price-path comparisons passed")
fixture = a.blocks(next(Path("chapter-15").glob("15.14*")).read_text(),"csv")[0]
with tempfile.TemporaryDirectory() as td:
    path = Path(td)/"prices.csv"
    for token in ["1__0","1_.2","1e_2","100_","_12","1.2.3","1e","1e+","1 2"]:
        path.write_text(fixture.replace(",101,",","+token+","))
        try:
            m.load_prices_csv(path)
        except ValueError:
            count += 1
        else:
            raise AssertionError(token)
    for token in ["101"," 101 ","1.01e2","+101.0","101."]:
        path.write_text(fixture.replace(",101,",","+token+","))
        check(m.load_prices_csv(path)[1][1],101)
print("14 CSV cases passed")
print(count,"total checks passed")
