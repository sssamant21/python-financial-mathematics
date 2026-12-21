"""Replay the manifest from a book directory; store individual outcomes as they finish."""
import concurrent.futures, hashlib, json, os, pathlib, subprocess, sys
root=pathlib.Path(sys.argv[1]).resolve()
inventory=pathlib.Path(sys.argv[2]).read_text().splitlines()
paths=[]
def verify():
    for line in inventory:
        sha,p=line.split(' ',1)
        data=(root/p).read_bytes()
        if hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()!=sha:
            raise RuntimeError(p)
verify()
for line in inventory:
    _,p=line.split(' ',1)
    if p.endswith('.py'):
        compile((root/p).read_bytes(),p,'exec')
        paths.append(p)
checks=[p for p in paths if pathlib.Path(p).name.startswith(('check_','test_'))]
print('verified, compiled, discovered:',len(inventory),len(paths),len(checks),flush=True)
def run(p):
    path=root/p
    try:
        result=subprocess.run([sys.executable,'-B',path.name],cwd=path.parent,capture_output=True,text=True,timeout=180,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
        return [p,result.returncode,result.stderr if result.returncode else '']
    except subprocess.TimeoutExpired:
        return [p,124,'timeout after 180 seconds']
with open(sys.argv[3],'x') as log, concurrent.futures.ThreadPoolExecutor(6) as pool:
    futures=[pool.submit(run,p) for p in checks]
    for future in concurrent.futures.as_completed(futures):
        print(json.dumps(future.result()),file=log,flush=True)
verify()
print('post-run blobs verified:',len(inventory))
