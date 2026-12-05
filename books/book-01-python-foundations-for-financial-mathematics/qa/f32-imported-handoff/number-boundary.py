"""Literal JSON tokens: do not round the test inputs in the test harness."""
from pathlib import Path
import subprocess,tempfile,sys
d=Path(__file__).parent
m=2**53-1
bad=[]
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/"schedule.json"
    for token,pay,ok in [(str(m),m-350,True),(str(m+1),m-349,False),(str(m)+".1",m-350,False),("450.0",100,False),("45e1",100,False)]:
        p.write_text('{"opening":'+token+',"payments":['+str(pay)+',104],"closing":[354,252],"settlement":252}')
        for cmd in (['node',d/'check-tied-schedule.mjs'],[sys.executable,d/'file-settlement.py']):
            r=subprocess.run([*cmd,p],capture_output=True,text=True)
            good=(r.returncode==0 if ok else r.returncode!=0 and 'invalid schedule' in r.stderr and not r.stdout)
            print(token,cmd[1].name,'PASS' if good else 'FAIL','expected', 'accepted' if ok else 'early rejection')
            if not good: bad.append(token)
if bad: sys.exit(1)
