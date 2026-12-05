"""Both file consumers must reject malformed data before producing a valuation."""
from pathlib import Path
import json,sys,tempfile,subprocess
d=Path(__file__).parent
x=json.loads((d/"tied-schedule.json").read_text())
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/"input.json"
    failures=[]
    for key,val in [('payments',[100.0,104.5]),('payments',[100,True]),('payments',[100]),('closing',[353,252]),('opening',450.5),('payments',[]),('settlement',251)]:
        path.write_text(json.dumps(dict(x,**{key:val})))
        for program in ([sys.executable,d/"file-settlement.py"],['node',d/"check-tied-schedule.mjs"]):
            r=subprocess.run([*program,path],capture_output=True,text=True)
            ok=r.returncode!=0 and 'invalid schedule' in r.stderr and not r.stdout
            print(key,val,program[1].name,'rejected before output' if ok else 'FAIL: missing early rejection')
            if not ok: failures.append((key,program[1].name))
    if failures: sys.exit(1)
