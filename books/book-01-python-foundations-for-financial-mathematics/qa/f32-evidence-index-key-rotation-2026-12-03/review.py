from pathlib import Path
import hashlib,hmac,importlib.util,inspect,json,sys,tempfile
here=Path(__file__).resolve().parent;repo=here.parents[3];spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json";entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
k1=b"candidate-rotation-key-01";k2=b"candidate-rotation-key-02";keys={"qa-key-01":k1,"qa-key-02":k2};rotating="keyring" in inspect.signature(module.write_index).parameters;rows=[]
def canonical(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def mac(k,v):return hmac.new(k,canonical(v),hashlib.sha256).hexdigest()
def write(path,digest,owner,keyring=keys,active="qa-key-01",revoked=()):
    if rotating:return module.write_index(path,entry,repo,digest,owner,keyring,active,revoked,1)
    return module.write_index(path,entry,repo,digest,owner,keyring[active],active,1)
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name)
with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/"index.json";original=source.read_bytes();path.write_bytes(original);returned=write(path,hashlib.sha256(original).hexdigest(),"owner-1");updated=path.read_bytes();current=hashlib.sha256(updated).hexdigest()
    try:rotated=write(path,current,"owner-2",active="qa-key-02");rotation_ok=True
    except Exception:rotated=None;rotation_ok=False
    lock=path.with_name(".index.json.lock");audit=path.with_name(".index.json.lock.audit.json");metadata=json.loads(lock.read_text());supplied=metadata.pop("metadata_hmac_sha256",None);metadata_valid=isinstance(supplied,str) and metadata.get("key_id") in keys and hmac.compare_digest(supplied,mac(keys[metadata["key_id"]],metadata));metadata["metadata_hmac_sha256"]=supplied
    journal=json.loads(audit.read_text()) if audit.exists() else {};events=journal.get("events",[]);previous=journal.get("truncated_before_hmac_sha256");chain=True
    for event in events:
        copy=dict(event);seal=copy.pop("event_hmac_sha256",None);kid=copy.get("key_id");chain=chain and kid in keys and copy.get("previous_event_hmac_sha256")==previous and isinstance(seal,str) and hmac.compare_digest(seal,mac(keys[kid],copy));previous=seal
    serialized=lock.read_bytes()+(audit.read_bytes() if audit.exists() else b"")
    check("initial append",returned==current);check("rotation succeeds",rotation_ok and rotated==current);check("rotation preserves index",path.read_bytes()==updated);check("v4 metadata schema",metadata.get("lock_schema")=="book-01-evidence-lock-v4");check("active key rotated",metadata.get("key_id")=="qa-key-02");check("rotated metadata authenticates",metadata_valid);check("fencing token advances",metadata.get("fencing_token")==2);check("v3 audit schema",journal.get("audit_schema")=="book-01-evidence-lock-audit-v3");check("mixed-key audit",[e.get("key_id") for e in events]==["qa-key-01","qa-key-02"]);check("audit authenticates across rotation",chain);check("key bytes absent",k1 not in serialized and k2 not in serialized)
    before=path.read_bytes()
    try:write(path,current,"revoked-active",active="qa-key-01",revoked={"qa-key-01"})
    except Exception as exc:active_revoked=exc.__class__.__name__=="KeyRevokedError"
    else:active_revoked=False
    check("revoked active key rejected",active_revoked)
    path2=Path(temp)/"second.json";path2.write_bytes(original);write(path2,hashlib.sha256(original).hexdigest(),"legacy-owner")
    try:write(path2,hashlib.sha256(path2.read_bytes()).hexdigest(),"post-revoke",active="qa-key-02",revoked={"qa-key-01"})
    except Exception as exc:current_revoked=exc.__class__.__name__=="KeyRevokedError"
    else:current_revoked=False
    check("current revoked metadata rejected",current_revoked)
    path3=Path(temp)/"third.json";path3.write_bytes(original);write(path3,hashlib.sha256(original).hexdigest(),"known-owner")
    try:write(path3,hashlib.sha256(path3.read_bytes()).hexdigest(),"missing-old",keyring={"qa-key-02":k2},active="qa-key-02")
    except Exception as exc:unknown=exc.__class__.__name__=="UnknownKeyError"
    else:unknown=False
    check("unknown historical key rejected",unknown);check("rejections preserve indexes",path.read_bytes()==before and len(json.loads(path2.read_text())["producers"])==3 and len(json.loads(path3.read_text())["producers"])==3);check("source never mutated",source.read_bytes()==original)
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
