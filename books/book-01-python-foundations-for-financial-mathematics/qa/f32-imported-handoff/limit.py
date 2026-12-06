import json,subprocess,sys,tempfile
from pathlib import Path
from fractions import Fraction as F
d=Path(__file__).parent
m=2**53-1
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'s.json'
    for n in (m*100//101,m*100//101-1,m*100//101+1,m+1):
        due=round(F(n*101,100))
        p.write_text(json.dumps(dict(opening=n,payments=[0],closing=[due],settlement=due)))
        for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
            r=subprocess.run([*cmd,p],capture_output=True,text=True)
            print(n,due,cmd[0],r.returncode,r.stderr.splitlines()[-1:])
            if due>m: assert r.returncode and not r.stdout and 'cents' in r.stderr
            elif cmd[0]=='node': assert int(r.stdout)==due
            else: assert not r.returncode and [float(x.split()[3]) for x in r.stdout.splitlines()[-2:]]==[float(F(n*101,100)-due),0]
