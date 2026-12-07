import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    for start,mid in [(125,126),(175,177),(100,101),(0,0)]:
        want=float((start*Fraction(101,100)-mid)*Fraction(101,100)**2)
        for extra in (0,1):
            path.write_text(json.dumps(dict(opening=start,payments=[0,mid,extra],closing=[mid,0,0],settlement=0)))
            r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
            if extra:
                assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
            else:
                assert not r.returncode,r.stderr
                assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 3: residual ')]==[want,0]
print('four zero tails and four overpayments passed')
