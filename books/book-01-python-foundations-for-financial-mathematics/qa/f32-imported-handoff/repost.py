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
            for delta in (-1,1):
                new=b-delta
                j=30000000000000+(new%100>50)
                payments=[0]+[i]*(m-1)+[a+i-new]+[j]*(m-1)+[new+j]
                closing=[a+i]*m+[new+j]*m+[0]
                path.write_text(json.dumps(dict(opening=a,payments=payments,closing=closing,settlement=0)))
                r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                assert not r.returncode,r.stderr
                want=Fraction(a)
                for payment in payments:
                    want=(want-payment)*q
                vals=[float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith(f'month {n+1}: residual ')]
                assert vals==[round(float(want),9),0],vals
print('16 corrected schedules passed')
