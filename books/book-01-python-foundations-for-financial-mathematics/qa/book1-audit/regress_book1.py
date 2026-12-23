"""Run the trusted Book 1 audit programs in disposable, separate chapter trees.
Usage from Book 1: python qa/book1-audit/regress_book1.py NEW_OUTPUT [group ...]
Each group gets independent tracker copies. Never run on unreviewed inputs.
"""
from pathlib import Path
import csv, json, os, re, shutil, site, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import audit as a

jobs = {
    1:'test_foundation_coverage foundation_review foundation_checks input_checks ch01_checks ch02_checks test_ch02_report ch03_suites ch03_checks',
    4:'ch04_suites ch04_checks holdings',
    5:'ch05_modules labs package inflows ch05_checks',
    6:'ch06_suites numpy_oracles ch06_checks',
    7:'pandas_review pandas_checks ch07_checks',
    8:'charts_review chart_checks ch08_checks',
    18:'simulation_review simulation_checks ch18_tail ch18_replay',
    19:'financial_data_review financial_data_checks ch19_edges ch19_replay',
    20:'testing_review testing_checks ch20_replay',
    21:'capstone_review capstone_wheel capstone_checks ch21_edges benchmarks',
}
for i, name in enumerate('tvm streams loans bonds returns probability stats portfolio numerics'.split(),9):
    jobs[i] = f'{name}_review {name}_checks ch{i:02}_checks' + (f' ch{i}_replay' if i>=14 else '')

def run(key):
    wd = out / str(key)
    wd.mkdir()
    for d in Path.cwd().glob('chapter-??'):
        shutil.copytree(d,wd/d.name,ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copy('MASTER-TOC.md',wd)
    dest = wd/'qa/book1-audit'
    dest.mkdir(parents=True)
    for pattern in ['*.py','base.json','ch*_manifest.txt','foundation_context.json','sections.csv','testing_checks.csv']:
        for p in a.q.glob(pattern):
            shutil.copy(p,dest)
    env = dict(os.environ, PYTHONUSERBASE=site.getuserbase(),MPLBACKEND='Agg',
               OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',MPLCONFIGDIR=str(wd/'mpl'),
               PIP_NO_INDEX='1',PYTHONDONTWRITEBYTECODE='1')
    results = {}
    for name in jobs[key].split():
        log = wd/(name+'.txt')
        with log.open('w') as f:
            rc = subprocess.run([sys.executable,str(dest/(name+'.py'))],cwd=wd,env=env,
                                stdout=f,stderr=subprocess.STDOUT).returncode
        if name=='labs' and not rc:
            if len(re.findall(r'^5\.[678] (?:script|strict) exit=0$',(dest/'labs.log').read_text(),re.M))!=6:
                rc=1
        results[name] = rc
        print(key,name,rc,flush=True)
        (wd/'results.json').write_text(json.dumps(results,indent=2))
    return results

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    rows=list(csv.DictReader((a.q/'sections.csv').open()))
    if len(rows)!=330 or any(a.blob(Path(r['path']))!=r['blob'] for r in rows):
        raise RuntimeError('Manuscript does not match tracker')
    out=Path(sys.argv[1]).resolve()
    out.mkdir(exist_ok=False)
    keys=list(map(int,sys.argv[2:])) or [1,8,7,5,17,21,6,4,19,18,16,15,14,13,12,11,10,9,20]
    with ThreadPoolExecutor(max_workers=6) as pool:
        results=dict(zip(keys,pool.map(run,keys)))
    (out/'results.json').write_text(json.dumps(results,indent=2))
    if any(rc for group in results.values() for rc in group.values()):
        raise SystemExit(1)
