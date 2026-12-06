import json, subprocess, sys, tempfile
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    d=Path(__file__).parent
    p=Path(tmp)/'pay.json'
    for payments,closing,raw in [([450,0,0],[0,0,0],0),([100,354,0],[354,0,0],-.51005)]:
        for extra in (0,1):
            payments[-1]=extra
            p.write_text(json.dumps(dict(opening=450,payments=payments,closing=closing,settlement=0)))
            for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
                r=subprocess.run([*cmd,p],capture_output=True,text=True)
                if extra:
                    assert r.returncode and not r.stdout and 'invalid schedule clo' in r.stderr
                else:
                    r.check_returncode()
                    if cmd[0]=='node': assert int(r.stdout)==0
                    else: assert [float(x.split()[3]) for x in r.stdout.splitlines()[-2:]]==[raw,0]
print('4 payoff controls and 4 excess rejections passed')
