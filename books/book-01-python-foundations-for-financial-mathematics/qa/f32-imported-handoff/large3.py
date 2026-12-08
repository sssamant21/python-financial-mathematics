import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for a in (0,1,25,49,50,51,75,99):
        for b in (49,51,50):
            opening=8000000000000000+a
            mid=opening+80000000000000+(a>50)
            base=8000000000000000+b
            pay=mid-base
            end=base+80000000000000+(b>50)
            path.write_text(json.dumps(dict(opening=opening,payments=[0,pay,end-base],closing=[mid,end,end],settlement=end)))
            r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
            assert not r.returncode,r.stderr
            assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 3: residual ')]==[float((opening*q*q-pay*q-end+base)*q-end),0]
print('24 large three-period schedules passed')
