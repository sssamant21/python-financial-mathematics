import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    for n in (40,41,60,120):
        want=Fraction(101,100)**n-1
        assert (want>Fraction(1,2))==(n>=41)
        path.write_text(json.dumps(dict(opening=1,payments=[0]*n,closing=[1]*n,settlement=1)))
        r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
        assert not r.returncode,r.stderr
        vals=[float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith(f'month {n}: residual ')]
        assert vals==[round(float(want),9),0],vals
print('four accumulated rounding cases passed')
