import json, subprocess, sys, tempfile
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    for payments,first in [([100,0],354),([40,60],414)]:
        for settlement in (357,358,359):
            p.write_text(json.dumps(dict(opening=450,payments=payments,closing=[first,settlement],settlement=settlement)))
            for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
                r=subprocess.run([*cmd,p],capture_output=True,text=True)
                if settlement!=358:
                    assert r.returncode and not r.stdout and ("invalid schedule closing balance at period 2" if cmd[0]=="node" else "invalid schedule close") in r.stderr
                else:
                    r.check_returncode()
                    if cmd[0]=='node': assert r.stdout.strip()=='358'
                    else: assert float(r.stdout.splitlines()[-1].split()[3])==0
print('4 valid controls, 8 paired corruption rejections')
