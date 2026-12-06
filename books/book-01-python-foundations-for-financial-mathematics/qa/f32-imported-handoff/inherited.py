import os,sys,json,tempfile,subprocess
from pathlib import Path
d=Path(__file__).parent
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'test.json'
    for level in '012':
        env=dict(os.environ,PYTHONOPTIMIZE=level,PYTHONDONTWRITEBYTECODE='1')
        out=subprocess.check_output([sys.executable,d/'dated-adapter.py'],env=env,text=True)
        assert sorted(out.splitlines())==['combined [100, 0] [354, 358] -0.965','delayed [40, 60] [414, 358] -0.359','split [100, 0] [354, 358] -0.965']
        for close,end in [(100,100),(101,100)]:
            p.write_text(json.dumps(dict(opening=100,payments=[0],closing=[close],settlement=end)))
            r=subprocess.run([sys.executable,d/'file-settlement.py',p],env=env,capture_output=True)
            assert r.returncode and not r.stdout and b'invalid schedule' in r.stderr
print('three inherited reports and six invalid schedules passed')
