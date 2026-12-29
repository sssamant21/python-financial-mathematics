"""Run reviewed Python fence bodies unchanged from the Book 1 directory."""
import csv, hashlib, json, platform, subprocess, sys, tempfile
from pathlib import Path
import audit as a

records = []
for row in csv.DictReader((a.q/'sections.csv').open()):
    if not row['section'].startswith('17.'):
        continue
    path = Path(row['path'])
    if a.blob(path) != row['blob']:
        raise ValueError(path)
    blocks = a.blocks(path.read_text())
    with tempfile.TemporaryDirectory() as td:
        files = []
        for i, code in enumerate(blocks, 1):
            name = 'financial_solver.py' if row['section']=='17.14' and i==1 else f'block{i}.py'
            script = Path(td)/name
            script.write_bytes(code.encode())
            files.append(script)
        for i, script in enumerate(files, 1):
            r = subprocess.run([sys.executable,script.name],cwd=td,capture_output=True,timeout=120)
            records.append(dict(section=row['section'],blob=row['blob'],block=i,name=script.name,
                                sha256=hashlib.sha256(script.read_bytes()).hexdigest(),
                                stdout=r.stdout.decode(),stderr=r.stderr.decode(),exit=r.returncode))
(a.q/'ch17_replay.json').write_text(json.dumps(dict(python=platform.python_version(),records=records),indent=2)+'\n')
print(len(records), 'blocks', sum(r['exit']!=0 for r in records), 'failures')
if len(records)!=31 or any(r['exit'] for r in records):
    raise RuntimeError('review replay results')
