"""Exercise both file entry points with literal duplicate object members."""
import subprocess,sys,tempfile
from pathlib import Path
root=Path(__file__).parent
valid=(root/'tied-schedule.json').read_text()
failed=False
with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/'schedule.json'
    for name,member in [('equal','"opening":450'),('conflict','"opening":0'),('escaped',r'"open\u0069ng":0')]:
        path.write_text(valid.replace('{','{'+member+',',1))
        for cmd in ([sys.executable,root/'file-settlement.py'],['node',root/'check-tied-schedule.mjs']):
            r=subprocess.run([*cmd,path],capture_output=True,text=True)
            ok=r.returncode!=0 and not r.stdout and 'duplicate schedule field' in r.stderr
            print(name,cmd[1].name,'rejected' if ok else 'FAIL',r.returncode)
            failed|=not ok
sys.exit(failed)
