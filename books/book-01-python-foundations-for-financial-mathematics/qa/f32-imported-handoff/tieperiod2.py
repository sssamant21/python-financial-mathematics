import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for opening,mid in [(175,177),(225,227),(250,252),(350,354)]:
        for base,end,wrong in [(50,50,51),(150,152,151)]:
            pay=mid-base
            for close in (end,wrong):
                path.write_text(json.dumps(dict(opening=opening,payments=[0,pay],closing=[mid,close],settlement=close)))
                r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                if close!=end:
                    assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
                else:
                    assert not r.returncode,r.stderr
                    want=opening*q*q-pay*q-end
                    assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 2: residual ')]==[float(want),0]
print('eight second-period ties and eight wrong postings passed')
