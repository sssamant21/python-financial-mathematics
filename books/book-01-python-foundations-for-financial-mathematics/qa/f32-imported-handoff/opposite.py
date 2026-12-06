"""Opposite half-cent postings do not cancel at a common terminal date."""
import json, subprocess, sys, tempfile
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'schedule.json'
    # Exact unrounded recurrence: (opening-100)*1.01, subtract second payment, grow again.
    for opening,pay,first,last,raw in [(450,104,354,252,-.005),(550,104,454,354,.005)]:
        p.write_text(json.dumps(dict(opening=opening,payments=[100,pay],closing=[first,last],settlement=last)))
        assert (opening-100)*101**2-pay*10100-last*10000==int(raw*10000)
        assert int(subprocess.check_output(['node',d/'check-tied-schedule.mjs',p]))==last
        lines=subprocess.check_output([sys.executable,d/'file-settlement.py',p],text=True).splitlines()
        assert [float(line.split()[3]) for line in lines[-2:]]==[raw,0]
        print(first,last,raw,'corrected to zero')
