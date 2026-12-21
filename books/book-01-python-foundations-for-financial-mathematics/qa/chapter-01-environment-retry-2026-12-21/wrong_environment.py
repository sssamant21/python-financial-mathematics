"""Controlled wrong-interpreter repair; invoke with the intended environment's Python."""
import hashlib,json,os,re,subprocess,sys,tempfile
from pathlib import Path
source=Path(sys.argv[1]).read_bytes()
sha=hashlib.sha1(b'blob '+str(len(source)).encode()+b'\0'+source).hexdigest()
assert sha==sys.argv[2]
block=next(b for b in re.findall(r'^\x60\x60\x60python\n(.*?)^\x60\x60\x60',source.decode(),re.M|re.S)
           if 'cash_flows =' in b)
def execute(args):
    p=subprocess.run(args,text=True,capture_output=True,timeout=60)
    return dict(exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr)
def identify(exe):
    return dict(identity=execute([exe,'-c','import sys; print(sys.executable); print(sys.prefix)']),
                pip=execute([exe,'-m','pip','--version']),
                source_cell=execute([exe,'-c',block]))
with tempfile.TemporaryDirectory(prefix='book1-wrong-env-') as tmp:
    subprocess.run([sys.executable,'-m','venv',tmp],check=True,timeout=60)
    wrong=str(Path(tmp)/('Scripts/python.exe' if os.name=='nt' else 'bin/python'))
    failed=identify(wrong)
    repaired=identify(sys.executable)
    assert failed['identity']['exit_code']==failed['pip']['exit_code']==0
    assert failed['source_cell']['exit_code']!=0 and 'ModuleNotFoundError' in failed['source_cell']['stderr']
    assert repaired['identity']['exit_code']==repaired['pip']['exit_code']==repaired['source_cell']['exit_code']==0
    assert float(repaired['source_cell']['stdout'].splitlines()[-1])==sum((100,120,150))
    assert failed['identity']['stdout']!=repaired['identity']['stdout']
    print(json.dumps(dict(source_blob=sha,wrong=failed,repaired=repaired),indent=2))
