from pathlib import Path
import hashlib,hmac,importlib.util,inspect,json,sys,tempfile
here=Path(__file__).resolve().parent;repo=here.parents[3];spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json";source_original=source.read_bytes();entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
k1=b"candidate-authorization-key-01";k2=b"candidate-authorization-key-02";rk=b"candidate-recovery-authority";keys={"qa-key-01":k1,"qa-key-02":k2};recovery={"recovery-01":rk};advanced="transition_authorization" in inspect.signature(module.write_index).parameters;rows=[]
def canonical(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def mac(k,v):return hmac.new(k,canonical(v),hashlib.sha256).hexdigest()
rotation_core={"authorization_id":"rotation-01","from_key_id":"qa-key-01","to_key_id":"qa-key-02"};rotation={**rotation_core,"signatures":{"qa-key-01":mac(k1,rotation_core),"qa-key-02":mac(k2,rotation_core)}};one_sided={**rotation_core,"signatures":{"qa-key-01":mac(k1,rotation_core)}}
recovery_core={"authorization_id":"recovery-01","from_key_id":"qa-key-01","to_key_id":"qa-key-02","reason":"compromise","recovery_key_id":"recovery-01"};recovery_auth={**recovery_core,"signatures":{"qa-key-02":mac(k2,recovery_core),"recovery-01":mac(rk,recovery_core)}};bad_recovery={**recovery_core,"signatures":{"qa-key-02":mac(k2,recovery_core)}}
def write(path,digest,owner,active="qa-key-01",revoked=(),authorization=None):
    if advanced:return module.write_index(path,entry,repo,digest,owner,keys,active,revoked,1,authorization,recovery)
    return module.write_index(path,entry,repo,digest,owner,keys,active,revoked,1)
def initialize(path):path.write_bytes(source_original);write(path,hashlib.sha256(path.read_bytes()).hexdigest(),"initial-owner");return path.read_bytes()
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name)
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp)
    p1=root/"unauthorized.json";u1=initialize(p1)
    try:write(p1,hashlib.sha256(u1).hexdigest(),"unauthorized",active="qa-key-02")
    except Exception as exc:unauthorized=exc.__class__.__name__=="RotationAuthorizationError"
    else:unauthorized=False
    check("initial write succeeds",len(json.loads(u1)["producers"])==3);check("unauthorized rotation rejected",unauthorized);check("unauthorized rotation preserves index",p1.read_bytes()==u1)
    p2=root/"authorized.json";u2=initialize(p2)
    try:returned=write(p2,hashlib.sha256(u2).hexdigest(),"authorized",active="qa-key-02",authorization=rotation);rotation_ok=returned==hashlib.sha256(u2).hexdigest()
    except Exception:rotation_ok=False
    metadata=json.loads(p2.with_name(".authorized.json.lock").read_text());audit=json.loads(p2.with_name(".authorized.json.lock.audit.json").read_text());latest=audit["events"][-1]
    check("dual authorization rotation succeeds",rotation_ok);check("authorized rotation preserves index",p2.read_bytes()==u2);check("v5 metadata schema",metadata.get("lock_schema")=="book-01-evidence-lock-v5");check("new key active",metadata.get("key_id")=="qa-key-02");check("rotation authorization recorded",metadata.get("key_transition")=="authorized-rotation" and metadata.get("transition_authorization_id")=="rotation-01");check("audit records authorization",latest.get("key_transition")=="authorized-rotation" and latest.get("transition_authorization_id")=="rotation-01")
    p3=root/"one-sided.json";u3=initialize(p3)
    try:write(p3,hashlib.sha256(u3).hexdigest(),"one-sided",active="qa-key-02",authorization=one_sided)
    except Exception as exc:one_side_rejected=exc.__class__.__name__=="RotationAuthorizationError"
    else:one_side_rejected=False
    check("one-sided rotation rejected",one_side_rejected)
    p4=root/"recovery.json";u4=initialize(p4)
    try:write(p4,hashlib.sha256(u4).hexdigest(),"recovery",active="qa-key-02",revoked={"qa-key-01"},authorization=recovery_auth);recovery_ok=True
    except Exception:recovery_ok=False
    recovered=json.loads(p4.with_name(".recovery.json.lock").read_text())
    check("compromise recovery succeeds",recovery_ok);check("compromise recovery preserves index",p4.read_bytes()==u4);check("recovery authorization recorded",recovered.get("key_transition")=="compromise-recovery" and recovered.get("transition_authorization_id")=="recovery-01")
    p5=root/"bad-recovery.json";u5=initialize(p5)
    try:write(p5,hashlib.sha256(u5).hexdigest(),"bad-recovery",active="qa-key-02",revoked={"qa-key-01"},authorization=bad_recovery)
    except Exception as exc:bad_rejected=exc.__class__.__name__=="CompromiseRecoveryError"
    else:bad_rejected=False
    check("incomplete recovery rejected",bad_rejected);serialized=b"".join(path.read_bytes() for path in root.iterdir() if path.is_file());check("key material absent",k1 not in serialized and k2 not in serialized and rk not in serialized);check("source never mutated",source.read_bytes()==source_original)
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
