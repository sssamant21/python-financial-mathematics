"""Supplemental two-month CSV adapter feeding both existing schedule readers."""
import csv,json,subprocess,sys,tempfile
from pathlib import Path
d=Path(__file__).parent
groups={}
with (d/'dated-payments.csv').open(newline='',encoding='utf-8') as f:
    for row in csv.DictReader(f):
        month,cents=int(row['month']),int(row['cents'])
        if not 0<=month<2 or cents<0: raise ValueError('invalid dated payment')
        groups.setdefault(row['case'],[0,0])[month]+=cents
assert set(groups)=={'combined','split','delayed'}
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'schedule.json'
    for case,pay in groups.items():
        # Independent posted-close fixtures: 350 -> 354 vs 410 -> 414.
        closes=[414 if case=='delayed' else 354,358]
        assert pay==([40,60] if case=='delayed' else [100,0])
        path.write_text(json.dumps(dict(opening=450,payments=pay,closing=closes,settlement=358)))
        assert subprocess.check_output(['node',d/'check-tied-schedule.mjs',path],text=True).strip()=='358'
        lines=subprocess.check_output([sys.executable,d/'file-settlement.py',path],text=True).splitlines()
        raw=float(lines[-2].split()[3])
        assert raw==(-.359 if case=='delayed' else -.965) and float(lines[-1].split()[3])==0
        print(case,pay,closes,raw)
