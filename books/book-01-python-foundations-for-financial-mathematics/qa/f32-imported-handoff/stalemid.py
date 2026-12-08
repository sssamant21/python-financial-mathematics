import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for n in (12,60,120,360):
        m=n//2
        for rem in (49,51):
            a=8000000000000000+rem
            b=3000000000000000+100-rem
            i=80000000000000+(rem==51)
            j=30000000000000+(rem==49)
            payments=[0]+[i]*(m-1)+[a+i-b]+[j]*(m-1)+[b+j]
            closing=[a+i]*m+[b+j]*m+[0]
            for change in (-1,1):
                for offset in (True,False):
                    bad=payments.copy()
                    if offset:
                        bad[m]+=change
                    bad[-1]-=change
                    assert not offset or sum(bad)==sum(payments)
                    path.write_text(json.dumps(dict(opening=a,payments=bad,closing=closing,settlement=0)))
                    r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                    assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
print('32 stale midterm and payoff controls passed')
