"""Final totals cannot excuse an omitted accrual."""
import json, subprocess, sys, tempfile
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    for opening,first,last,due in [(450,354,108,252),(550,454,109,354)]:
        for end in (due,248 if opening==450 else 348):
            p.write_text(json.dumps(dict(opening=opening,payments=[100,0,last],closing=[first,first,end],settlement=end)))
            for cmd,msg in [(['node',d/'check-tied-schedule.mjs'],'invalid schedule closing balance at period 2'),
                            ([sys.executable,d/'file-settlement.py'],'invalid schedule close')]:
                r=subprocess.run([*cmd,p],capture_output=True,text=True)
                assert r.returncode and not r.stdout and msg in r.stderr
print('8 skipped accrual rejections')
