"""Run the three offline environment labs in separate temporary directories."""
import audit as a
import tempfile
from pathlib import Path
names={6:'pip_dependency_lab.py',7:'virtual_environment_lab.py',8:'reproducibility_lab.py'}
with (a.q/'labs.log').open('w') as log:
    for n,name in names.items():
        with tempfile.TemporaryDirectory() as td:
            wd=Path(td)
            for i in ([6,8] if n==8 else [n]):
                (wd/names[i]).write_text(a.code(5,i)[0])
            for mode,args in [('script',[name]),('strict',['-m','mypy','--strict','.'])]:
                rc,out=a.run(args,wd,200)
                print(f'5.{n} {mode} exit={rc}',out,sep='\n',file=log,flush=True)
                print(n,mode,rc,flush=True)
