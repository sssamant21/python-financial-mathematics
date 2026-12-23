"""Run the Chapter 14 listings from the Book 1 root after reviewing the code."""
import audit as a
import csv, re, tempfile, subprocess
from pathlib import Path
q=a.q
def run():
    rows=list(csv.DictReader((q/'sections.csv').open()))
    failures=[]
    with (q/'probability.log').open('w') as log,tempfile.TemporaryDirectory() as cache:
        for row in rows:
            if not row['section'].startswith('14.'):continue
            p=Path(row['path'])
            s=p.read_text()
            n=int(p.name[3:5])
            blocks=a.blocks(s)
            if len(blocks)!=(2 if n in (14,15,16) else 1):raise ValueError(p)
            lab='financial_probability_simulator.py' if n==16 else 'section.py'
            files={lab:max(blocks,key=len)}
            if len(blocks)==2:
                demo=min(blocks,key=len)
                if n==14:
                    demo+='\nprint(with_replacement, without_replacement)\n'
                files['demo.py']=demo
            row['blob']=a.blob(p)
            r=subprocess.run(['pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p)],capture_output=True,text=True,check=True)
            if r.stderr or '<h1' not in r.stdout:raise ValueError(p)
            with tempfile.TemporaryDirectory() as td:
                wd=Path(td)
                for name,src in files.items():(wd/name).write_text(src)
                stages={'strict':['-m','mypy','--strict','--cache-dir',cache,'.'],'tests':[lab]}
                if 'demo.py' in files:
                    stages['demo']=['demo.py']
                for mode,args in stages.items():
                    rc,out=a.run(args,wd)
                    key=f"{row['section']} {mode} exit={rc}"
                    print(key,out,sep='\n',file=log,flush=True)
                    if rc:failures.append(key)
                    elif mode=='demo':
                        repeat,second=a.run(args,wd)
                        if repeat or not out.strip() or second!=out:failures.append(key)
                        print('deterministic replay',repeat==0 and second==out,file=log)
                    elif mode=='tests':
                        count=int(re.search(r'Ran (\d+) tests',out)[1])
                        if count!=int(row['tests_run']) or not out.strip().endswith('OK'):failures.append(key)
                        row.update(test_status='pass',tests_run=count)
                row.update(strict='pass',diagnostics='see probability.log')
    if failures:raise RuntimeError(failures)
    with (q/'sections.csv').open('w') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__':run()
