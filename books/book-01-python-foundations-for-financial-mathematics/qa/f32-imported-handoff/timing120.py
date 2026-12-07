import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    n=120
    for k in (1,40,41,60,119,120):
        q=Fraction(101,100)
        want=2*q**n-q**(n-k+1)-1
        path.write_text(json.dumps(dict(opening=2,payments=[0]*(k-1)+[1]+[0]*(n-k),closing=[2]*(k-1)+[1]*(n-k+1),settlement=1)))
        r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
        assert not r.returncode,r.stderr
        vals=[float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith(f'month {n}: residual ')]
        assert vals==[round(float(want),9),0],vals
print('six payment timing cases passed')
