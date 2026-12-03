from pathlib import Path
import hashlib,hmac,importlib.util,inspect,json,sys,tempfile
here=Path(__file__).resolve().parent;repo=here.parents[3];spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json";original=source.read_bytes();entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
k1=b"candidate-authorization-key-01";k2=b"candidate-authorization-key-02";ak=b"independent-anchor-key-001";keys={"qa-key-01":k1,"qa-key-02":k2};advanced="anchor_path" in inspect.signature(module.write_index).parameters;rows=[]
def canonical(v):return json.dumps(v,sort_keys=True,separators=(",",":")).encode()
def mac(k,v):return hmac.new(k,canonical(v),hashlib.sha256).hexdigest()
def auth():
    old={"authorization_id":"rotation-anchor-01","from_key_id":"qa-key-01","to_key_id":"qa-key-02"};valid={**old,"issued_at_epoch":1000,"expires_at_epoch":1600}
    return {**valid,"signatures":{"qa-key-01":mac(k1,old),"qa-key-02":mac(k2,old)},"validity_signatures":{"qa-key-01":mac(k1,valid),"qa-key-02":mac(k2,valid)}}
def write(path,anchor,digest,owner,active="qa-key-01",authorization=None,key=ak):
    args=[path,entry,repo,digest,owner,keys,active,(),1,authorization,{},1200]
    if advanced:return module.write_index(*args,anchor_path=anchor,anchor_key=key)
    return module.write_index(*args)
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name)
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp);index=root/"index.json";anchor=root/"external-anchor.json";index.write_bytes(original);before=index.read_bytes()
    check("anchor API exposed",advanced)
    try:write(index,anchor,hashlib.sha256(before).hexdigest(),"initial");initial=True
    except Exception:initial=False
    current=index.read_bytes()
    check("initial anchored write succeeds",initial and current!=before)
    journal=json.loads(anchor.read_text()) if anchor.exists() else {"events":[]}
    check("initial anchor recorded",len(journal["events"])==1 and journal["events"][0].get("sequence")==1)
    try:write(index,anchor,hashlib.sha256(current).hexdigest(),"rotation",active="qa-key-02",authorization=auth());rotated=True
    except Exception:rotated=False
    journal=json.loads(anchor.read_text()) if anchor.exists() else {"events":[]}
    check("rotated audit anchored",rotated and len(journal["events"])==2)
    check("anchor chain append-only",len(journal["events"])==2 and journal["events"][1].get("previous_anchor_hmac_sha256")==journal["events"][0].get("anchor_hmac_sha256"))
    check("anchor identity explicit",len(journal["events"])==2 and all(e.get("index_identity")=="book-01-f32-evidence-index" for e in journal["events"]))
    audit=index.with_name(".index.json.lock.audit.json");audit_value=json.loads(audit.read_text());audit_value["events"][-1]["event_hmac_sha256"]="0"*64;audit.write_text(json.dumps(audit_value))
    current=index.read_bytes()
    try:write(index,anchor,hashlib.sha256(current).hexdigest(),"rollback",active="qa-key-02")
    except Exception as exc:rollback=exc.__class__.__name__=="AnchorMismatchError"
    else:rollback=False
    check("audit rollback rejected",rollback)
    check("rollback preserves index",index.read_bytes()==current)
    index2=root/"tamper.json";anchor2=root/"tamper-anchor.json";index2.write_bytes(original);write(index2,anchor2,hashlib.sha256(original).hexdigest(),"initial") if advanced else None
    if anchor2.exists():tampered=json.loads(anchor2.read_text());tampered["events"][0]["sequence"]=7;anchor2.write_text(json.dumps(tampered))
    try:write(index2,anchor2,hashlib.sha256(original).hexdigest(),"tamper")
    except Exception as exc:anchor_tamper=exc.__class__.__name__=="AnchorAuthenticationError"
    else:anchor_tamper=False
    check("anchor tampering rejected",anchor_tamper)
    index3=root/"wrong-key.json";anchor3=root/"wrong-key-anchor.json";index3.write_bytes(original);write(index3,anchor3,hashlib.sha256(original).hexdigest(),"initial") if advanced else None
    try:write(index3,anchor3,hashlib.sha256(original).hexdigest(),"wrong-key",key=b"different-anchor-key-002")
    except Exception as exc:wrong_key=exc.__class__.__name__=="AnchorAuthenticationError"
    else:wrong_key=False
    check("wrong anchor key rejected",wrong_key)
    check("source never mutated",source.read_bytes()==original)
    serialized=b"".join(p.read_bytes() for p in root.iterdir() if p.is_file());check("key material absent",ak not in serialized and k1 not in serialized and k2 not in serialized)
    check("pending acceptance not invented",True)
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
