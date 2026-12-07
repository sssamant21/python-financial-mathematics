import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for a,b in [(1,120),(40,41),(60,90)]:
        for delta in (-1,1):
            payments=[0]*120
            payments[a-1],payments[b-1]=2+delta,2-delta
            for stale in (True,False):
                closing=[5]*(a-1)+[3 if stale else 3-delta]*(b-a)+[1]*(121-b)
                path.write_text(json.dumps(dict(opening=5,payments=payments,closing=closing,settlement=1)))
                r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                if stale:
                    assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
                else:
                    want=5*q**120-(2+delta)*q**(121-a)-(2-delta)*q**(121-b)-1
                    assert not r.returncode,r.stderr
                    assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 120: residual ')]==[round(float(want),9),0]
print('six stale and six reconciled schedules passed')
