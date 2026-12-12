"""Supplemental adapter contract; execute both manuscript listings verbatim."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from pathlib import Path
import io, math, re
root = Path(__file__).resolve().parents[2]
def listing(pattern):
    doc, = root.glob(pattern)
    code, = re.findall(r'^```python\n(.*?)^```', doc.read_text(), re.M|re.S)
    ns = {'__name__':'listing'}
    with redirect_stdout(io.StringIO()):
        exec(compile(code,str(doc),'exec'),ns)
    return ns
scenario = listing('chapter-02/2.12-*.md')
fv = listing('chapter-10/10.10-*.md')['fv']
assert len(scenario['results']) == 4
for row in scenario['results']:
    q = 1+F(row['annual_return'])
    # Determine the stopping year without using the reported target year.
    def value(t):
        return 25000*q**t + 5000*(q**t-1)/(q-1)
    t = next(i for i in range(21) if value(i)>=100000)
    assert t == row['target_year'] and abs(F(row['ending_balance'])-value(t)) < F(1,10**12)
    # Principal at zero, contributions at year end; terminal balance is an output, never another flow.
    flows = [(0,25000)] + [(i,5000) for i in range(1,t+1)]
    assert math.isclose(fv(flows,float(q-1),t),float(value(t)),rel_tol=2e-14)
    print(row['annual_return'],t)
