"""Selected §2.12 fixture literals changed; calculation and printing left intact."""
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path
import io,re
doc,=Path(__file__).resolve().parents[2].glob('chapter-02/2.12-*.md')
source,=re.findall(r'^```python\n(.*?)^```',doc.read_text(),re.M|re.S)
# 25000*(103/100)^3 + 5000*(1 + 103/100 + (103/100)^2)
for target,marker in [('42772.675',3),('42772.676',None),('42772.68',None)]:
    code=source
    for old,new in [('maximum_years = 20','maximum_years = 3'),('target_balance = Decimal("100000.00")',f'target_balance = Decimal("{target}")')]:
        assert code.count(old)==1
        code=code.replace(old,new)
    ns={}
    with redirect_stdout(out:=io.StringIO()):
        exec(compile(code,str(doc),'exec'),ns)
    row,=[r for r in ns['results'] if r['annual_return']==Decimal('.03')]
    assert row['ending_balance']==Decimal('42772.675') and row['target_year']==marker
    assert 'Balance: $42,772.68' in out.getvalue()
print('Three thresholds, identical displayed balance, correct stopping decisions')
