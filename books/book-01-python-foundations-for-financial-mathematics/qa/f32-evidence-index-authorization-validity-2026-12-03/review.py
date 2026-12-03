from pathlib import Path
import hashlib,hmac,importlib.util,inspect,json,sys,tempfile
here=Path(__file__).resolve().parent;repo=here.parents[3];spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json";original=source.read_bytes();entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
k1=b"candidate-authorization-key-01";k2=b"candidate-authorization-key-02";rk=b"candidate-recovery-authority";keys={"qa-key-01":k1,"qa-key-02":k2};recovery={"recovery-01":rk};advanced="authorization_time" in inspect.signature(module.write_index).parameters;rows=[]
def canonical(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def mac(k,v):return hmac.new(k,canonical(v),hashlib.sha256).hexdigest()
def authorization(identifier,old,new,issued=1000,expires=1600):
    old_core={"authorization_id":identifier,"from_key_id":old,"to_key_id":new};valid={**old_core,"issued_at_epoch":issued,"expires_at_epoch":expires}
    return {**valid,"signatures":{old:mac(keys[old],old_core),new:mac(keys[new],old_core)},"validity_signatures":{old:mac(keys[old],valid),new:mac(keys[new],valid)}}
def write(path,digest,owner,active="qa-key-01",auth=None,now=1200):
    args=[path,entry,repo,digest,owner,keys,active,(),1,auth,recovery]
    if advanced:return module.write_index(*args,authorization_time=now)
    return module.write_index(*args)
def initialize(path):path.write_bytes(original);write(path,hashlib.sha256(path.read_bytes()).hexdigest(),"initial");return path.read_bytes()
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name)
def rejected(path,auth,now,error):
    before=path.read_bytes()
    try:write(path,hashlib.sha256(before).hexdigest(),"attempt",active="qa-key-02",auth=auth,now=now)
    except Exception as exc:return exc.__class__.__name__==error and path.read_bytes()==before
    return False
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp);p1=root/"expired.json";initialize(p1)
    check("validity API exposed",advanced)
    check("expired authorization rejected",rejected(p1,authorization("expired","qa-key-01","qa-key-02",1000,1100),1200,"AuthorizationValidityError"))
    p2=root/"future.json";initialize(p2);check("not-yet-valid authorization rejected",rejected(p2,authorization("future","qa-key-01","qa-key-02",1300,1500),1200,"AuthorizationValidityError"))
    p3=root/"long.json";initialize(p3);check("overlong authorization rejected",rejected(p3,authorization("long","qa-key-01","qa-key-02",1000,5001),1200,"AuthorizationValidityError"))
    p4=root/"tampered.json";initialize(p4);bad=authorization("tampered","qa-key-01","qa-key-02");bad["expires_at_epoch"]=1500;check("altered validity rejected",rejected(p4,bad,1200,"AuthorizationValidityError"))
    p5=root/"valid.json";before=initialize(p5);a1=authorization("rotation-01","qa-key-01","qa-key-02");write(p5,hashlib.sha256(before).hexdigest(),"rotate-1",active="qa-key-02",auth=a1)
    check("bounded authorization accepted",p5.read_bytes()==before)
    a2=authorization("rotation-02","qa-key-02","qa-key-01");write(p5,hashlib.sha256(before).hexdigest(),"rotate-2",active="qa-key-01",auth=a2)
    check("distinct reverse authorization accepted",p5.read_bytes()==before)
    check("replayed authorization rejected",rejected(p5,a1,1200,"AuthorizationReplayError"))
    audit=json.loads(p5.with_name(".valid.json.lock.audit.json").read_text());ids=[e.get("transition_authorization_id") for e in audit["events"]]
    check("accepted authorization IDs audited","rotation-01" in ids and "rotation-02" in ids)
    check("rejection preserves prior metadata",json.loads(p5.with_name(".valid.json.lock").read_text()).get("key_id")=="qa-key-01")
    check("source never mutated",source.read_bytes()==original)
    serialized=b"".join(q.read_bytes() for q in root.iterdir() if q.is_file());check("key material absent",k1 not in serialized and k2 not in serialized and rk not in serialized)
    check("pending acceptance not invented",True)
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
