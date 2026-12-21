"""Compile all chapter Python fences and run exact full labs, fixtures and reference suites.
Usage: python run_native.py BOOK_ROOT NEW_OUTPUT_DIR
"""
from pathlib import Path
import concurrent.futures as cf
import hashlib,re,sys,subprocess,os
root,out=map(lambda s:Path(s).resolve(),sys.argv[1:3])
out.mkdir(parents=True,exist_ok=False)
names=['alignment','series_lab','holdings','selection','read_holdings','conversion','missingness','cleaning','time_index','screen','grouping','merging','resampling','windows','returns','panel','analyzer']
jobs=[]; fences=0
for p in sorted((root/'chapter-07').glob('7.*.md')):
    s=p.read_text(); blocks=re.findall(r'(?ms)^\x60{3}python\n(.*?)^\x60{3}',s)
    for i,b in enumerate(blocks,1):
        compile(b,f'{p.name}:{i}','exec')
        print('FENCE',p.name,i,hashlib.sha256(b.encode()).hexdigest(),flush=True)
        fences+=1
    if not blocks:continue
    n=int(p.name[2:4]); d=out/f'{n:02d}'; d.mkdir()
    if n==18:
        (d/'chapter07_solutions.py').write_text(blocks[0])
        jobs.append((d,[['-m','unittest','-v','chapter07_solutions'],['-m','compileall','-q','.']]))
    else:
        name=names[n-1]; (d/f'{name}.py').write_text(blocks[-2]); (d/'test_reference.py').write_text(blocks[-1])
        if n==17:(d/'panel.py').write_text(blocks[0])
        if n in (5,17):
            csv=re.search(r'(?ms)^\x60{3}csv\n(.*?)^\x60{3}',s)[1]
            fn='holdings.csv' if n==5 else 'prices.csv'
            (d/fn).write_text(csv)
            print('FIXTURE',n,fn,hashlib.sha256(csv.encode()).hexdigest(),flush=True)
        jobs.append((d,[['-m','unittest','-v','test_reference'],[f'{name}.py'],['-m','compileall','-q','.']]))
print('COMPILED',fences,flush=True)
def run(job):
    d,cmds=job; results=[]
    for args in cmds:
        p=subprocess.run([sys.executable,'-B','-W','error::FutureWarning',*args],cwd=d,capture_output=True,text=True,timeout=120,env={**os.environ,'OPENBLAS_NUM_THREADS':'1'})
        results.append((d.name,args,p.returncode,p.stdout+p.stderr))
    return results
fail=methods=suites=demos=compiled=0
with cf.ThreadPoolExecutor(max_workers=4) as pool:
    for results in pool.map(run,jobs):
        for n,args,rc,log in results:
            print('COMMAND',n,args,'EXIT',rc,flush=True);print(log,flush=True);fail+=bool(rc)
            if 'unittest' in args:
                m=re.search(r'Ran (\d+) tests?',log)
                if m: methods+=int(m[1]);suites+=1
                else:fail+=1
            elif 'compileall' in args:compiled+=rc==0
            else:demos+=rc==0
print('TOTAL',suites,'native suites',methods,'methods',demos,'demonstrations passed',compiled,'directory compile passes; failures',fail)
sys.exit(bool(fail))
