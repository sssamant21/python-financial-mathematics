"""A bad header or row must fail before either valuation is reported."""
from pathlib import Path
import tempfile,subprocess,sys
d=Path(__file__).parent
src=(d/'dated-payments.csv').read_text()
cases=[('duplicate header',src.replace('case,month,cents','case,month,cents,cents').replace('0,100','0,999,100')),
       ('extra header',src.replace('case,month,cents','case,month,cents,ignored')),
       ('missing header',src.replace('case,month,cents','case,month')),
       ('extra cell',src.replace('0,100','0,100,99')),
       ('out-of-range month',src.replace('combined,0','combined,2')),
       ('negative cents',src.replace('0,100','0,-100')),
       ('decimal cents',src.replace('0,100','0,100.0'))]
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'input.csv'
    for name,body in cases:
        p.write_text(body)
        r=subprocess.run([sys.executable,d/'dated-adapter.py',p],capture_output=True,text=True)
        ok=r.returncode!=0 and not r.stdout and 'invalid dated payment' in r.stderr
        print(name,'early rejection' if ok else 'FAIL',r.returncode)
        failed|=not ok
sys.exit(failed)
