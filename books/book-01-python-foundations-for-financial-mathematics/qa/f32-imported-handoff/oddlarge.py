import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    for whole in (50000000000000,80000000000001):
        for rem in (49,51):
            opening=100*whole+rem
            end=opening+whole+(rem==51)
            for stale in (True,False):
                close=end+stale*(1 if rem==49 else -1)
                path.write_text(json.dumps(dict(opening=opening,payments=[0],closing=[close],settlement=close)))
                r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                if stale:
                    assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
                else:
                    if rem==49:
                        assert r.returncode and "material FV discrepancy" in r.stderr and not r.stdout
                        print("blocked",opening)
                        continue
                    assert not r.returncode
                    print("reported",opening)
                    assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith('month 1: residual ')]==[.49 if rem==49 else -.49,0]
print('four near ties and four false closes classified')
