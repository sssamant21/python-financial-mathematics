"""From Book 1 root, after reviewing the chapter listings. Optional fresh image folder."""
import audit as a
import concurrent.futures, csv, re, tempfile, subprocess, sys, shutil, hashlib, json
from pathlib import Path
q=a.q
def run():
    rows=list(csv.DictReader((q/'sections.csv').open()))
    folder=Path(sys.argv[1]) if len(sys.argv)>1 else None
    if folder: folder.mkdir(parents=True,exist_ok=False)
    def check(row):
        p=Path(row['path'])
        s=p.read_text()
        n=int(p.name[2:4])
        files=a.files_for(8,n,'solutions' in p.name,s,a.blocks(s))
        row['blob']=a.blob(p)
        r=subprocess.run(['pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p)],capture_output=True,text=True,check=True)
        if r.stderr or '<h1' not in r.stdout:raise ValueError(p)
        if not files:
            if n!=14 or a.blocks(s):raise ValueError(p)
            row.update(strict='no code',test_status='see companion')
            return True,''
        entries=[]
        good=True
        with tempfile.TemporaryDirectory() as td:
            wd=Path(td)
            for name,src in files.items():(wd/name).write_text(src)
            stages={'tests':['-m','unittest','discover','-v']}
            if n!=14:stages['demo']=[next(iter(files))]
            for mode,args in stages.items():
                rc,out=a.run(args,wd)
                key=f"{row['section']} {mode} exit={rc}"
                entries.extend([key,out])
                if rc:
                    good=False
                    print(key,out[-440:],flush=True)
                elif mode=='tests':
                    count=int(re.search(r'Ran (\d+) tests',out)[1])
                    if count<1 or not out.strip().endswith('OK'):good=False
                    row.update(test_status='pass',tests_run=count)
                else:
                    outputs=sorted((wd/'output').rglob('*'))
                    if not any(x.suffix=='.png' for x in outputs):good=False
                    if n==13:
                        ev=wd/'output/run01/evidence.json'
                        hashes=json.loads(ev.read_text())['output_sha256']
                        if len(hashes)!=6 or any(hashlib.sha256((ev.parent/f).read_bytes()).hexdigest()!=h for f,h in hashes.items()):good=False
                        entries.append('Dashboard exports checked against manifest: '+str(len(hashes)))
                    if folder:shutil.copytree(wd/'output',folder/str(n))
        return good,'\n'.join(entries)
    group=[r for r in rows if r['section'].startswith('8.')]
    good=True
    with concurrent.futures.ThreadPoolExecutor(3) as pool,(q/'charts.log').open('w') as log,tempfile.TemporaryDirectory() as cache:
        pending=[pool.submit(check,r) for r in group]
        for row in group:
            p=Path(row['path']);s=p.read_text()
            files=a.files_for(8,int(p.name[2:4]),'solutions' in p.name,s,a.blocks(s))
            if not files:continue
            with tempfile.TemporaryDirectory() as td:
                wd=Path(td)
                for name,src in files.items():(wd/name).write_text(src)
                rc,out=a.run(['-m','mypy','--strict','--cache-dir',cache,'.'],wd)
                print(row['section'],'strict exit='+str(rc),out,file=log,flush=True)
                if rc:good=False
                row.update(strict='pass' if not rc else 'inspect',diagnostics='see charts.log')
        for future in pending:
            ok,entry=future.result()
            print(entry,file=log,flush=True)
            good=good and ok
    if not good:raise RuntimeError('Review charts.log before updating tracker')
    with (q/'sections.csv').open('w') as out:
        w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
if __name__=='__main__':run()
