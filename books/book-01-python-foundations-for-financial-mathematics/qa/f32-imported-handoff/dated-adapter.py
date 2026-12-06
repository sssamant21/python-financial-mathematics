"""Supplemental two-month CSV adapter feeding both existing schedule readers."""
import csv,json,subprocess,sys,tempfile
from pathlib import Path
d=Path(__file__).parent
groups={}
with (Path(sys.argv[1]) if len(sys.argv)>1 else d/'dated-payments.csv').open(newline='',encoding='utf-8') as f:
    reader=csv.DictReader(f)
    fields=("case","month","cents")
    if len(reader.fieldnames or [])!=3 or set(reader.fieldnames)!=set(fields):
        raise ValueError("invalid dated payment header")
    for row in reader:
        if None in row or any(not row[k] for k in fields):
            raise ValueError("invalid dated payment row")
        if not all(row[k].isascii() and row[k].isdecimal() for k in ("month","cents")):
            raise ValueError("invalid dated payment integer")
        month,cents=int(row['month']),int(row['cents'])
        if not 0<=month<2 or cents<0: raise ValueError('invalid dated payment')
        groups.setdefault(row['case'],[0,0])[month]+=cents
# This QA fixture has three named reference streams. Validate all before output.
expected={'combined':[100,0],'split':[100,0],'delayed':[40,60]}
if groups!=expected:
    raise ValueError('invalid dated payment case or monthly total')
reports=[]
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'schedule.json'
    for case,pay in groups.items():
        # Independent posted-close fixtures: 350 -> 354 vs 410 -> 414.
        closes=[414 if case=='delayed' else 354,358]
        if not (pay==([40,60] if case=='delayed' else [100,0])): raise ValueError("dated schedule verification failed")
        path.write_text(json.dumps(dict(opening=450,payments=pay,closing=closes,settlement=358)))
        if not (subprocess.check_output(['node',d/'check-tied-schedule.mjs',path],text=True).strip()=='358'): raise ValueError("dated schedule verification failed")
        lines=subprocess.check_output([sys.executable,d/'file-settlement.py',path],text=True).splitlines()
        raw=float(lines[-2].split()[3])
        if not (raw==(-.359 if case=='delayed' else -.965) and float(lines[-1].split()[3])==0): raise ValueError("dated schedule verification failed")
        reports.append((case,pay,closes,raw))
for report in reports:
    print(*report)
