"""Run from the Book 1 directory in a disposable Python environment."""
import csv, sys, tempfile
from pathlib import Path
import numpy as np
import audit as a

print(sys.version.split()[0], np.__version__, a.importlib.metadata.version('mypy'))
with tempfile.TemporaryDirectory() as cache:
    for row in csv.DictReader((a.q/'sections.csv').open()):
        sid = row['section']
        if not sid.startswith('6.') or sid=='6.17':
            continue
        s = Path(row['path']).read_text()
        blocks = a.blocks(s)
        for src in blocks:
            compile(src, row['path'], 'exec')
        files = a.files_for(6, int(sid.split('.')[1].split('-')[0]), 'solutions' in sid, s, blocks)
        with tempfile.TemporaryDirectory() as td:
            wd = Path(td)
            for name, body in files.items():
                (wd/name).write_text(body)
            for args in [['-m','unittest','test_section'], ['-m','mypy','--strict','--cache-dir',cache,'.']]:
                rc,out = a.run(args,wd,180)
                print(sid,args[1],rc,out.strip(),flush=True)
                if rc or (args[1]=='unittest' and ('Ran '+row['tests_run']+' tests' not in out or not out.strip().endswith('OK'))):
                    raise ValueError(sid)
