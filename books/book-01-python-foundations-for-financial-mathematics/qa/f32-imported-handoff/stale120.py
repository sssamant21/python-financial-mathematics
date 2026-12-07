import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    for old,new in [(1,2),(40,41),(119,120),(2,1),(41,40),(120,119)]:
        path.write_text(json.dumps(dict(opening=2,payments=[0]*(new-1)+[1]+[0]*(120-new),closing=[2]*(old-1)+[1]*(121-old),settlement=1)))
        result=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
        assert result.returncode and not result.stdout and 'invalid schedule close' in result.stderr
print('six stale schedules rejected')
