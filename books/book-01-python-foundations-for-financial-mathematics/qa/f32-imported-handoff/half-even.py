import json, subprocess, sys, tempfile
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    for base,interest in [(249,2),(250,2),(251,3),(349,3),(350,4),(351,4)]:
        for posted in (base//100,base//100+1):
            due=base+posted
            p.write_text(json.dumps(dict(opening=base+100,payments=[100],closing=[due],settlement=due)))
            for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
                r=subprocess.run([*cmd,p],capture_output=True,text=True)
                if posted!=interest:
                    assert r.returncode and not r.stdout and 'invalid schedule clo' in r.stderr
                else:
                    r.check_returncode()
                    if cmd[0]=='node': assert int(r.stdout)==due
                    else: assert float(r.stdout.splitlines()[-1].split()[3])==0
print('12 valid, 12 alternative postings rejected')
