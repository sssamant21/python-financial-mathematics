"""Run the Chapter 13 listings from the Book 1 root after reviewing the code."""
import audit as a
import csv, re, tempfile, subprocess
from pathlib import Path
q=a.q
def run():
    rows=list(csv.DictReader((q/'sections.csv').open()))
    failures=[]
    with (q/'returns.log').open('w') as log,tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row['section'].startswith('13.'):continue
            p=Path(row['path'])
            s=p.read_text()
            n=int(p.name[3:5])
            blocks=a.blocks(s)
            if len(blocks)!={4:3,8:2,11:2,14:2}.get(n,1):raise ValueError(p)
            files={'section.py':blocks[-1]}
            row['blob']=a.blob(p)
            for j,block in enumerate(blocks[:-1],1):
                if n == 11:
                    demo = block+'\nprint(len(returns))'
                elif n == 4:
                    demo = 'import math\nR=0.1\nell=math.log1p(R)\nprint('+block.strip()+')'
                else:
                    demo = 'import math\nreturns=[.1,-.1]\nprint('+block.strip()+')'
                files[f'demo{j}.py']=demo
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
                    elif mode.startswith('demo'):
                        expected={4:[.09531017980432486,.1],8:[-.005012562893380045],11:[5.],14:[-.005012562893380045]}
                        if not abs(float(out)-expected[n][int(mode[-1])-1])<=1e-14: failures.append(key)
                    elif mode=='tests':
                        count=int(re.search(r'Ran (\d+) tests',out)[1])
                        if count!=int(row['tests_run']) or not out.strip().endswith('OK'):failures.append(key)
                        row.update(test_status='pass',tests_run=count)
                row.update(strict='pass',diagnostics='see returns.log')
    if failures:raise RuntimeError(failures)
    with (q/'sections.csv').open('w') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__':run()
