import json, subprocess, sys, tempfile
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    for pay,due,raw in [(0,1,.0201),(1,0,.0101),(2,0,None)]:
        p.write_text(json.dumps(dict(opening=450,payments=[449,pay],closing=[1,due],settlement=due)))
        for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
            r=subprocess.run([*cmd,p],capture_output=True,text=True)
            if raw is None:
                assert r.returncode and not r.stdout and 'invalid schedule clo' in r.stderr
            else:
                r.check_returncode()
                if cmd[0]=='node': assert int(r.stdout)==due
                else: assert [float(x.split()[3]) for x in r.stdout.splitlines()[-2:]]==[raw,0]
print('4 controls, 2 excess rejections')
