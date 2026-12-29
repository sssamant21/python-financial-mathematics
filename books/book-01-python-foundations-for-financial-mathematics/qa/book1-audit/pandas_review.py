"""Run the Chapter 7 listings from the Book 1 root after reviewing the code."""
import audit as a
import csv, json, re, tempfile, subprocess
from pathlib import Path
q=a.q
def run():
    rows=list(csv.DictReader((q/'sections.csv').open()))
    failures=[]
    with (q/'pandas.log').open('w') as log,tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row['section'].startswith('7.'):continue
            p=Path(row['path'])
            s=p.read_text()
            n=int(p.name[2:4])
            files=a.files_for(7,n,'solutions' in p.name,s,a.blocks(s))
            row['blob']=a.blob(p)
            r=subprocess.run(['pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p)],capture_output=True,text=True,check=True)
            if r.stderr or '<h1' not in r.stdout:raise ValueError(p)
            if not files:
                if n!=18 or a.blocks(s):raise ValueError(p)
                row.update(strict='no code',test_status='see companion')
                continue
            with tempfile.TemporaryDirectory() as td:
                wd=Path(td)
                for name,src in files.items():(wd/name).write_text(src)
                stages={'strict':['-m','mypy','--strict','--cache-dir',cache,'.'],'tests':['-m','unittest','discover','-v']}
                if n!=18:stages['demo']=[next(name for name in files if name.endswith('.py') and not name.startswith('test_'))]
                for mode,args in stages.items():
                    rc,out=a.run(args,wd)
                    key=f"{row['section']} {mode} exit={rc}"
                    print(key,out,sep='\n',file=log,flush=True)
                    if rc:failures.append(key)
                    elif mode=='tests':
                        count=int(re.search(r'Ran (\d+) tests',out)[1])
                        if count<1 or not out.strip().endswith('OK'):failures.append(key)
                        row.update(test_status='pass',tests_run=count)
                    elif mode=='demo' and not out.strip():failures.append(key)
                row.update(strict='pass',diagnostics='see pandas.log')
    if failures:raise RuntimeError(failures)
    with (q/'sections.csv').open('w') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__':run()
