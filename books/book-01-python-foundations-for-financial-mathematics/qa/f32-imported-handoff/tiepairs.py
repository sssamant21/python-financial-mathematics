import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    # Opening = tie + 10; payments total 20. Half-even at 0.5 and 1.5.
    for tie,mids,ends in [(50,[49,50,52],[40,40,41]),(150,[150,152,153],[142,143,143])]:
        for i in range(3):
            for stale in (True,False):
                j=(i+1)%3 if stale else i
                path.write_text(json.dumps(dict(opening=tie+10,payments=[11-i,9+i],closing=[mids[j],ends[j]],settlement=ends[j])))
                r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                if stale:
                    assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
                else:
                    want=(tie-1+i)*q*q-(9+i)*q-ends[i]
                    assert not r.returncode,r.stderr
                    assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 2: residual ')]==[float(want),0]
print('six paired schedules and six stale controls passed')
