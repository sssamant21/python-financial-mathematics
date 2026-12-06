"""A zero payment still advances the interest clock."""
import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    for opening,closes,last in [(450,[354,358,252],108),(550,[454,459,354],109)]:
        p.write_text(json.dumps(dict(opening=opening,payments=[100,0,last],closing=closes,settlement=closes[-1])))
        g=Fraction(101,100)
        raw=(opening-100)*g**3-last*g-closes[-1]
        assert int(subprocess.check_output(['node',d/'check-tied-schedule.mjs',p]))==closes[-1]
        lines=subprocess.check_output([sys.executable,d/'file-settlement.py',p],text=True).splitlines()
        assert [float(line.split()[3]) for line in lines[-2:]]==[float(raw),0]
        print(closes,float(raw),'corrected to zero')
