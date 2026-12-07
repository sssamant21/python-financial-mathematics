import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    for start,mid,pay,end in [(125,126,0,127),(175,177,0,179),(150,152,2,152),(250,252,2,252)]:
        want=float(start*Fraction(101,100)**2-pay*Fraction(101,100)-end)
        for delta in (0,1):
            path.write_text(json.dumps(dict(opening=start,payments=[0,pay],closing=[mid+delta,end],settlement=end)))
            r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
            if delta:
                assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
            else:
                assert not r.returncode,r.stderr
                vals=[float(line.split()[3]) for line in r.stdout.splitlines() if line.startswith('month 2: residual ')]
                assert vals==[want,0],vals
print('four schedules and four corrupt intermediate balances passed')
