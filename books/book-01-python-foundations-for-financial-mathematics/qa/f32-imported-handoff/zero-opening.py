import json, subprocess, sys, tempfile
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    for payments,raw in [([0,0],0),([1,0],None),([0,1],None)]:
        p.write_text(json.dumps(dict(opening=0,payments=payments,closing=[0,0],settlement=0)))
        for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
            r=subprocess.run([*cmd,p],capture_output=True,text=True)
            if raw is None:
                assert r.returncode and not r.stdout and 'invalid schedule clo' in r.stderr
            else:
                r.check_returncode()
                if cmd[0]=='node': assert int(r.stdout)==0
                else: assert [float(x.split()[3]) for x in r.stdout.splitlines()[-2:]]==[raw,0]
print('2 controls, 4 excess rejections')
