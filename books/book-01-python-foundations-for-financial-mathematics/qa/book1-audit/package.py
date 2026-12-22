"""Run Chapter 5 configuration, research, wheel and solution acceptance tests."""
import audit as a
import tempfile,re,sys
from pathlib import Path
q=a.q
def assemble(n):
    p=next(Path('chapter-05').glob(f'5.{min(n,12)}-*.md'))
    s=p.read_text()
    if n<12:return a.files_for(5,n,False,s,a.blocks(s))
    files=dict(re.findall(r'(?ms)^## 5\.12\.\d+ File — ([^\n]+)\n.*?^```\w+\n(.*?)^```',s))
    if len(files)!=11:raise ValueError(list(files))
    if n==13:
        sol=a.blocks(next(Path('chapter-05/solutions').glob('5.13*')).read_text())[0]
        key='tests/test_inflows.py'
        files[key]=files[key].replace('if __name__',sol+'\n\nif __name__')
        files['verify_package.py']=files['verify_package.py'].replace('EXPECTED_TESTS = 8','EXPECTED_TESTS = 12')
    return files
if __name__=='__main__':
    failures=[]
    with (q/'package.log').open('w') as log:
        for n in range(10,14):
            with tempfile.TemporaryDirectory() as td:
                wd=Path(td)
                for name,body in assemble(n).items():
                    p=wd/name;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(body)
                for mode,args in [('strict',['-m','mypy','--strict','.']),('runtime',['verify_package.py'] if n>=12 else ['-m','unittest','discover','-v'])]:
                    rc,out=a.run(args,wd,240)
                    header=f'5.{n} {mode} exit={rc}'
                    print(header,out,sep='\n',file=log,flush=True)
                    print(header,flush=True)
                    if rc:failures.append(header)
    if failures:raise RuntimeError(failures)
