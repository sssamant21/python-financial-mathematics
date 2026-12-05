"""The first 100-cent payment leaves 350 cents; 3.5 rounds to 4."""
from pathlib import Path
import json, subprocess, sys, tempfile
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/"schedule.json"
    for payment,close in [(353,1),(354,0),(355,0)]:
        p.write_text(json.dumps(dict(opening=450,payments=[100,payment],closing=[354,close],settlement=close)))
        for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
            r=subprocess.run([*cmd,p],capture_output=True,text=True)
            if payment==355:
                assert r.returncode!=0 and not r.stdout and 'invalid schedule clos' in r.stderr,r
            else:
                assert r.returncode==0,r.stderr
                if cmd[0]=='node': assert int(r.stdout)==close
                else:
                    lines=r.stdout.splitlines()
                    # +0.5 cents posted in month one, then either -0.01 or 0.
                    raw=-.505+(.01 if close else 0)
                    assert float(lines[-2].split()[3])==raw
                    assert float(lines[-1].split()[3])==0
            print(cmd[1].name,payment,'rejected' if payment==355 else f'accepted, closing {close}')
