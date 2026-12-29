"""Record supplemental evidence without altering the full phase 1 logs."""
import audit as a
import tempfile,csv,re
from pathlib import Path
p=next(Path('chapter-05').glob('5.09-*.md'))
s=p.read_text()
files=a.files_for(5,9,False,s,a.blocks(s))
with tempfile.TemporaryDirectory() as td,(a.q/'layout.log').open('w') as log:
    wd=Path(td)
    for name,src in files.items():
        f=wd/name
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(src)
    for args in (['-m','unittest','discover','-v'],['-m','mypy','--strict','.']):
        rc,out=a.run(args,wd)
        print(args,rc,out,file=log)
        if rc:raise RuntimeError(out)
        if 'unittest' in args:count=int(re.search(r'Ran (\d+) tests',out)[1])
rc,out=a.run(['-c','import subprocess,sys;sys.exit(subprocess.call(sys.argv[1:]))','pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p.resolve())],a.q)
if rc or '<h1' not in out:raise RuntimeError('conversion')
rows=list(csv.DictReader((a.q/'sections.csv').open()))
labs=(a.q/'labs.log').read_text()
for row in rows:
    sid=row['section']
    row['offline_lab']=''
    if sid in ('5.6','5.7','5.8'):
        for mode,key in [('script','offline_lab'),('strict','strict')]:
            code=re.search(re.escape(sid)+' '+mode+r' exit=(\d+)',labs)[1]
            row[key]='pass' if code=='0' else 'inspect'
        row['diagnostics']='see labs.log'
    if sid=='5.9':
        if count!=int(row['tests_run']):raise RuntimeError(count)
        row.update(blob=a.blob(p),strict='pass',diagnostics='see layout.log')
    if row['blob']!=a.blob(Path(row['path'])):raise RuntimeError(sid)
with (a.q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
