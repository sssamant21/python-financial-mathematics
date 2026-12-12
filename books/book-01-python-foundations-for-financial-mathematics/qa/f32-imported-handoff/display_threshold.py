"""Selected §2.12 fixture literals changed; calculation and printing left intact."""
from contextlib import redirect_stdout
from decimal import Decimal
from pathlib import Path
import io,json,re
from tempfile import TemporaryDirectory
doc,=Path(__file__).resolve().parents[2].glob('chapter-02/2.12-*.md')
source,=re.findall(r'^```python\n(.*?)^```',doc.read_text(),re.M|re.S)
# 25000*(103/100)^3 + 5000*(1 + 103/100 + (103/100)^2)
exported=[]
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
    exported.append([target,str(row['ending_balance']),row['target_year'],row['outcome']])
with TemporaryDirectory() as tmp:
    path=Path(tmp)/'results.json'
    path.write_text(json.dumps(exported[::-1]),encoding='utf-8')
    recovered=json.loads(path.read_bytes())
    assert len(recovered)==3
    for target,balance,year,outcome in recovered:
        assert type(balance) is str and Decimal(balance)==Decimal('42772.675')
        reached=Decimal(target)<=Decimal('42772.675')
        assert (type(year) is int and year==3) if reached else year is None
        assert outcome==('Target reached within 10 years' if reached else 'Target not reached')
print('Three threshold records retained exact balance, year and outcome across JSON file round trip')
print('Three thresholds, identical displayed balance, correct stopping decisions')
