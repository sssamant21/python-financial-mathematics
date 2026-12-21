"""Extract exact source listings, compile every Python fence, run native suites/demos.
Usage: python run_native.py BOOK_ROOT EMPTY_OUTPUT_DIR
"""
import concurrent.futures as cf
import hashlib, os, re, subprocess, sys
from pathlib import Path
root, out = map(lambda s: Path(s).resolve(), sys.argv[1:3])
out.mkdir(parents=True, exist_ok=False)
names = ['visualization_purpose','matplotlib_fundamentals','line_charts','time_series_charts','return_charts','return_histograms','scatter_relationships','portfolio_visualizations','payoff_diagrams','growth_curves','scenario_charts','chart_design','dashboard']
jobs=[]
fences=0
for p in sorted((root/'chapter-08').glob('8.*.md')):
    blocks=re.findall(r'(?ms)^\x60{3}python\n(.*?)^\x60{3}', p.read_text())
    for i,s in enumerate(blocks,1):
        compile(s, f'{p.name}:{i}', 'exec')
        print('FENCE',p.name,i,hashlib.sha256(s.encode()).hexdigest(),flush=True)
        fences+=1
    n=int(p.name[2:4])
    if not blocks: continue
    d=out/f'{n:02d}'; d.mkdir()
    if n==14:
        (d/'chapter08_solutions.py').write_text(blocks[0])
        jobs.append((d,[['chapter08_solutions.py','-v']]))
    else:
        name=names[n-1]
        source,tests=sorted(blocks,key=len,reverse=True)[:2]
        (d/f'{name}.py').write_text(source)
        (d/f'test_{name}.py').write_text(tests)
        cmds=[[f'test_{name}.py','-v'],[f'{name}.py']]
        if n==13:
            csv=re.search(r'(?ms)^\x60{3}csv\n(.*?)^\x60{3}',p.read_text())[1]
            (d/'prices.csv').write_text(csv)
            verify=next(b for b in blocks if 'All recorded output digests match.' in b)
            (d/'verify_outputs.py').write_text(verify)
            cmds.append(['verify_outputs.py'])
        jobs.append((d,cmds))
def execute(job):
    d, cmds=job
    result=[]
    for args in cmds:
        r=subprocess.run([sys.executable,'-B',*args],cwd=d,text=True,capture_output=True,timeout=180,env={**os.environ,'MPLBACKEND':'Agg','OPENBLAS_NUM_THREADS':'1'})
        result.append((d.name,args,r.returncode,r.stdout+r.stderr))
    return result
print('COMPILED',fences,flush=True)
failed=0; methods=0; suites=0
with cf.ThreadPoolExecutor(max_workers=4) as pool:
    for results in pool.map(execute,jobs):
        for n,args,rc,log in results:
            print('COMMAND',n,args,'EXIT',rc,flush=True); print(log,flush=True)
            failed+=bool(rc)
            if ' -v' in ' '+' '.join(args):
                m=re.search(r'Ran (\d+) tests?',log)
                if m: methods+=int(m[1]); suites+=1
                else: failed+=1
for p in sorted(out.rglob('*')):
    if p.is_file() and p.suffix not in ('.py','.pyc'):
        print('ARTIFACT',p.relative_to(out),p.stat().st_size,hashlib.sha256(p.read_bytes()).hexdigest())
print('TOTAL',suites,'native suites',methods,'methods;',len(jobs)-1,'demonstrations scheduled; failures',failed)
sys.exit(bool(failed))
