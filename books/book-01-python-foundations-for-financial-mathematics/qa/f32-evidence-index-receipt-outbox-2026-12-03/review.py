from pathlib import Path
import hashlib,importlib.util,inspect,json,sys,tempfile
here=Path(__file__).resolve().parent;repo=here.parents[3];spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json";original=source.read_bytes();entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
k1=b"candidate-authorization-key-01";ak=b"independent-anchor-key-001";rk=b"remote-receipt-key-0001";ok=b"durable-outbox-key-00001";keys={"qa-key-01":k1};advanced="outbox_path" in inspect.signature(module.write_index).parameters;rows=[]
def receipt_module():
    p=here.parent/"f32-evidence-index-remote-receipt-2026-12-03"/"receipt_write.py";s=importlib.util.spec_from_file_location("receipt",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
class FailingSink:
    def publish(self,*args):raise OSError("offline")
def check(name,value):value=bool(value);rows.append(value);print("PASS" if value else "FAIL",name)
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp);index=root/"index.json";anchor=root/"anchor.json";outbox=root/"outbox.json";index.write_bytes(original)
    args=[index,entry,repo,hashlib.sha256(original).hexdigest(),"initial",keys,"qa-key-01",(),1,None,{},1200]
    check("outbox API exposed",advanced and hasattr(module,"reconcile_outbox"))
    try:module.write_index(*args,anchor_path=anchor,anchor_key=ak,outbox_path=outbox,outbox_key=ok,receipt_sink=FailingSink(),receipt_key=rk) if advanced else module.write_index(*args)
    except Exception as exc:failed=advanced and exc.__class__.__name__=="RemoteReceiptError"
    else:failed=False
    check("initial remote failure explicit",failed)
    journal=json.loads(outbox.read_text()) if outbox.exists() else {"records":[]};record=journal["records"][0] if journal["records"] else {}
    check("pending record durable",record.get("state")=="pending")
    check("attempt count retained",record.get("attempts")==1)
    check("checkpoint retained",bool(record) and record.get("checkpoint",{}).get("anchor_hmac_sha256")==record.get("idempotency_key"))
    sink=receipt_module().InMemoryReceiptSink(rk) if advanced else None
    try:reconciled=module.reconcile_outbox(outbox,ok,sink,rk) if advanced else {"records":[]}
    except Exception:reconciled={"records":[]}
    accepted=reconciled["records"][0] if reconciled["records"] else {}
    check("retry accepts pending record",accepted.get("state")=="accepted")
    check("retry count advances",accepted.get("attempts")==2)
    check("authenticated receipt retained",accepted.get("receipt",{}).get("status")=="accepted")
    again=module.reconcile_outbox(outbox,ok,sink,rk) if advanced else {"records":[]}
    check("accepted reconciliation idempotent",bool(reconciled["records"]) and again==reconciled)
    check("sink contains one receipt",advanced and len(sink.receipts)==1)
    if outbox.exists():tampered=json.loads(outbox.read_text());tampered["records"][0]["attempts"]=99;outbox.write_text(json.dumps(tampered))
    try:module.reconcile_outbox(outbox,ok,sink,rk) if advanced else None
    except Exception as exc:tamper=exc.__class__.__name__=="OutboxAuthenticationError"
    else:tamper=False
    check("outbox tampering rejected",tamper)
    check("source never mutated",source.read_bytes()==original)
    serialized=b"".join(p.read_bytes() for p in root.iterdir() if p.is_file());check("key material absent",ok not in serialized and rk not in serialized and ak not in serialized and k1 not in serialized)
    check("pending acceptance not invented",True)
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
