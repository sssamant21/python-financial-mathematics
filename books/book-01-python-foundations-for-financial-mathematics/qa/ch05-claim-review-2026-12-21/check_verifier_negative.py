"""Exercise the exact wheel verifier against deliberate discovery mutations.

Usage: python check_verifier_negative.py EXTRACTED_ROOT
Each case creates a disposable independent project copy. No package index.
Expected: failure without a success marker for every intentionally incomplete suite.
"""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from tempfile import TemporaryDirectory
import os, shutil, subprocess, sys, re

root=Path(sys.argv[1]).resolve()/'5.12-chapter-project-reusable-financial-python-package'
cases={
    'zero': 'import unittest\n',
    'seven': 'import unittest\nclass Tests(unittest.TestCase):\n'+''.join(f'    def test_{i}(self): self.assertTrue(True)\n' for i in range(7)),
    'skip': 'import unittest\nclass Tests(unittest.TestCase):\n    @unittest.skip("deliberate")\n    def test_0(self): pass\n'+''.join(f'    def test_{i}(self): self.assertTrue(True)\n' for i in range(1,8)),
    'expected_failure': 'import unittest\nclass Tests(unittest.TestCase):\n    @unittest.expectedFailure\n    def test_0(self): self.fail("deliberate")\n'+''.join(f'    def test_{i}(self): self.assertTrue(True)\n' for i in range(1,8)),
}
def run(case):
    name,code=case
    with TemporaryDirectory(prefix='book1-count-probe-') as td:
        p=Path(td)
        for d in ('src','fixtures'):
            shutil.copytree(root/d,p/d,ignore=shutil.ignore_patterns('__pycache__','*.egg-info'))
        for f in ('pyproject.toml','README.md','verify_package.py'):
            shutil.copyfile(root/f,p/f)
        (p/'tests').mkdir()
        (p/'tests/test_inflows.py').write_text(code)
        env=os.environ.copy()
        env.update(PIP_NO_INDEX='1',PIP_DISABLE_PIP_VERSION_CHECK='1',PYTHONNOUSERSITE='1')
        env.pop('PYTHONPATH',None);env.pop('PYTHONHOME',None)
        proc=subprocess.run([sys.executable,'verify_package.py'],cwd=p,env=env,capture_output=True,text=True,timeout=180)
        log=proc.stdout+proc.stderr
        # Require evidence that the mutated installed suite actually ran; no pass for unrelated failure.
        count=0 if name=='zero' else 7 if name=='seven' else 8
        ran=re.search(rf'Ran {count} tests? in ',log) is not None
        flag=(name!='skip' or 'skipped=1' in log) and (name!='expected_failure' or 'expected failures=1' in log)
        ok=ran and flag and proc.returncode!=0 and 'PASS: 8 installed tests;' not in log and 'installed test acceptance failed' in log
        return name,proc.returncode,ok,log
with ThreadPoolExecutor(max_workers=2) as pool:
    outcomes=list(pool.map(run,cases.items()))
for name,rc,ok,log in outcomes:
    print(f'===== {name}: {"PASS" if ok else "FAIL"} (exit {rc}) =====')
    print(log,end='\n')
print('TOTAL',sum(o[2] for o in outcomes),'PASS',sum(not o[2] for o in outcomes),'FAIL')
sys.exit(not all(o[2] for o in outcomes))
