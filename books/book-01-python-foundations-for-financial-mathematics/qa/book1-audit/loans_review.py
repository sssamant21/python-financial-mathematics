"""Run the Chapter 11 listings from the Book 1 root after reviewing the code."""
import audit as a
import csv, re, tempfile, subprocess
from pathlib import Path
q=a.q
def run():
    rows=list(csv.DictReader((q/'sections.csv').open()))
    failures=[]
    with (q/'loans.log').open('w') as log,tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row['section'].startswith('11.'):continue
            p=Path(row['path'])
            s=p.read_text()
            n=int(p.name[3:5])
            blocks=a.blocks(s)
            if len(blocks)!=(3 if n==12 else 1):raise ValueError(p)
            files={'section.py':blocks[-1]}
            row['blob']=a.blob(p)
            for j,block in enumerate(blocks[:-1],1):
                files[f'demo{j}.py']=block
            r=subprocess.run(['pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p)],capture_output=True,text=True,check=True)
            if r.stderr or '<h1' not in r.stdout:raise ValueError(p)
            with tempfile.TemporaryDirectory() as td:
                wd=Path(td)
                for name,src in files.items():(wd/name).write_text(src)
                stages={'strict':['-m','mypy','--strict','--cache-dir',cache,'.'],'tests':['section.py']}
                for j in range(1,len(blocks)):
                    stages[f'demo{j}']=[f'demo{j}.py']
                for mode,args in stages.items():
                    rc,out=a.run(args,wd)
                    key=f"{row['section']} {mode} exit={rc}"
                    print(key,out,sep='\n',file=log,flush=True)
                    if rc:failures.append(key)
                    elif mode.startswith('demo') and out.split() != {'demo1':['False','True'], 'demo2':['1.01']}[mode]: failures.append(key)
                    elif mode=='tests':
                        count=int(re.search(r'Ran (\d+) tests',out)[1])
                        if count!=int(row['tests_run']) or not out.strip().endswith('OK'):failures.append(key)
                        row.update(test_status='pass',tests_run=count)
                row.update(strict='pass',diagnostics='see loans.log')
    if failures:raise RuntimeError(failures)
    with (q/'sections.csv').open('w') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__':run()
