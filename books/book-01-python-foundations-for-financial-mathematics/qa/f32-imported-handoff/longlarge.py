import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for n in (12,60,120,360):
        for rem in (49,51):
            opening=8000000000000000+rem
            interest=80000000000000+(rem==51)
            due=opening+interest
            payments=[0]+[interest]*(n-1)+[due]
            path.write_text(json.dumps(dict(opening=opening,payments=payments,closing=[due]*n+[0],settlement=0)))
            r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
            assert not r.returncode,r.stderr
            want=Fraction(49 if rem==49 else -49,100)*q*(q**n-1)/(q-1)
            vals=[float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith(f'month {n+1}: residual ')]
            assert vals==[round(float(want),9),0],(vals,want)
print('eight long payoffs passed')
