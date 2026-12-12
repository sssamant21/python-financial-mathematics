"""Supplemental adapter contract; vary §2.12 target and horizon literals; execute §10.10 verbatim."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
import io, math, re
root = Path(__file__).resolve().parents[2]
def listing(pattern,target=None,horizon=None):
    doc, = root.glob(pattern)
    code, = re.findall(r'^```python\n(.*?)^```', doc.read_text(), re.M|re.S)
    if target is not None:
        original='target_balance = Decimal("100000.00")'
        assert code.count(original)==1
        code=code.replace(original,f'target_balance = Decimal("{target}")')
    if horizon is not None:
        assert code.count("maximum_years = 20")==1
        code=code.replace("maximum_years = 20",f"maximum_years = {horizon}")
    ns = {'__name__':'listing'}
    with redirect_stdout(io.StringIO()):
        exec(compile(code,str(doc),'exec'),ns)
    return ns
fv = listing('chapter-10/10.10-*.md')['fv']
for target,stop,t in ((25000,0,0),(10**9,None,20)):
    scenario=listing('chapter-02/2.12-*.md',target)
    assert len(scenario['results'])==4
    for row in scenario['results']:
        q=1+F(row['annual_return'])
        want=25000*q**t+5000*(q**t-1)/(q-1)
        assert (want>=target)==(stop is not None)
        assert row['target_year']==stop and abs(F(row['ending_balance'])-want)<F(1,10**12)
        flows=[(0,25000)]+[(i,5000) for i in range(1,t+1)]
        assert math.isclose(fv(flows,float(q-1),t),float(want),rel_tol=2e-14)
print("Four immediate targets and four exhausted horizons passed")
# Same balance, same horizon, different attainment marker at the cent boundary.
for target,marker in (("30750.00",1),("30750.01",None)):
    scenario=listing('chapter-02/2.12-*.md',target,1)
    row,=[r for r in scenario['results'] if F(r['annual_return'])==F(3,100)]
    assert row['target_year']==marker and row['ending_balance']==30750
    assert fv([(0,25000),(1,5000)],0.03,1)==30750
print("Final-year equality and one-cent shortfall passed")
