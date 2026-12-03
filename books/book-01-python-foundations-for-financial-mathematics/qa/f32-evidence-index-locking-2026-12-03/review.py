from pathlib import Path
import hashlib,importlib.util,json,multiprocessing as mp,os,sys,tempfile,time

here=Path(__file__).resolve().parent;repo=here.parents[3]
spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json"
entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name)
def hold(path,connection,crash):
    with module.index_lock(path,"owner-a" if not crash else "crashed-owner",2):
        connection.send("held");connection.close()
        if crash:os._exit(0)
        time.sleep(3)
ctx=mp.get_context("fork")
with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/"index.json";original=source.read_bytes();path.write_bytes(original);digest=hashlib.sha256(original).hexdigest()
    parent,child=ctx.Pipe(False);process=ctx.Process(target=hold,args=(path,child,False));process.start();assert parent.recv()=="held"
    lock_path=path.with_name("."+path.name+".lock");metadata=json.loads(lock_path.read_text())
    check("live owner metadata",metadata["owner_id"]=="owner-a" and metadata["state"]=="held")
    try:module.write_index(path,entry,repo,digest,"owner-b",.05)
    except TimeoutError:blocked=True
    else:blocked=False
    check("contender times out",blocked);check("contender preserves bytes",path.read_bytes()==original)
    process.terminate();process.join()
with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/"index.json";original=source.read_bytes();path.write_bytes(original);digest=hashlib.sha256(original).hexdigest()
    parent,child=ctx.Pipe(False);process=ctx.Process(target=hold,args=(path,child,True));process.start();assert parent.recv()=="held";process.join(2)
    check("crashed owner exited",not process.is_alive() and process.exitcode==0)
    lock_path=path.with_name("."+path.name+".lock");metadata=json.loads(lock_path.read_text());check("crash metadata retained",metadata["owner_id"]=="crashed-owner" and metadata["state"]=="held")
    returned=module.write_index(path,entry,repo,digest,"recovery-owner",1);updated=path.read_bytes();metadata=json.loads(lock_path.read_text())
    check("recovery append succeeds",len(json.loads(updated)["producers"])==3 and returned==hashlib.sha256(updated).hexdigest())
    check("recovery releases lock",metadata["state"]=="released")
    check("recovery owner recorded",metadata["owner_id"]=="recovery-owner")
    check("stable lock path",lock_path.name==".index.json.lock")
    check("exact duplicate idempotent",module.write_index(path,entry,repo,hashlib.sha256(updated).hexdigest(),"repeat-owner",1)==hashlib.sha256(updated).hexdigest() and path.read_bytes()==updated)
    try:module.write_index(path,entry,repo,digest,"stale-owner",1)
    except Exception as exc:stale=exc.__class__.__name__=="StaleBaseError"
    else:stale=False
    check("stale base still rejected",stale)
check("source index never mutated",source.read_bytes()==original)
failures=sum(not row for row in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
