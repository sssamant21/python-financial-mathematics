import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for first,mid,second,last in [(75,126,26,101),(25,177,27,152),(50,152,27,126),(100,101,26,76)]:
        want=round(float((((200-first)*q-second)*q*q-(last-1)*q)*q*q-q),9)
        for extra in (0,1):
            path.write_text(json.dumps(dict(opening=200,payments=[first,second,last-1,0,1+extra],closing=[mid,last,1,1,0],settlement=0)))
            r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
            if extra:
                assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
            else:
                assert not r.returncode,r.stderr
                assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 5: residual ')]==[want,0]
print('four one-cent balances and four excess payments passed')
