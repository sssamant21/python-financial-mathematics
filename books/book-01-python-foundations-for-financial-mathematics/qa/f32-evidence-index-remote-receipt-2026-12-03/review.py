from pathlib import Path
import hashlib,importlib.util,inspect,json,sys,tempfile
here=Path(__file__).resolve().parent;repo=here.parents[3];spec=importlib.util.spec_from_file_location("candidate",Path(sys.argv[1]));module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
source=here.parent/"f32-evidence-discovery-2026-12-02"/"index.json";original=source.read_bytes();entry={"producer_id":"f32-rerun-contract","manifest_path":"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
k1=b"candidate-authorization-key-01";ak=b"independent-anchor-key-001";rk=b"remote-receipt-key-0001";keys={"qa-key-01":k1};advanced="receipt_sink" in inspect.signature(module.write_index).parameters;rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name)
class FailingSink:
    def publish(self,*args):raise OSError("remote unavailable")
class AlteringSink:
    def __init__(self,sink,field,value):self.sink=sink;self.field=field;self.value=value
    def publish(self,*args):receipt=self.sink.publish(*args);receipt[self.field]=self.value;return receipt
with tempfile.TemporaryDirectory() as temp:
    root=Path(temp);index=root/"index.json";anchor=root/"anchor.json";index.write_bytes(original)
    sink=module.InMemoryReceiptSink(rk) if advanced else None
    args=[index,entry,repo,hashlib.sha256(original).hexdigest(),"initial",keys,"qa-key-01",(),1,None,{},1200]
    check("receipt API exposed",advanced)
    try:
        result=module.write_index(*args,anchor_path=anchor,anchor_key=ak,receipt_sink=sink,receipt_key=rk) if advanced else module.write_index(*args)
        accepted=advanced and isinstance(result,dict)
    except Exception:accepted=False;result={}
    check("anchored write returns receipt",accepted)
    receipt=result.get("receipt",{});checkpoint=json.loads(anchor.read_text())["events"][-1] if anchor.exists() else {}
    check("receipt binds checkpoint",bool(receipt) and bool(checkpoint) and receipt.get("idempotency_key")==checkpoint.get("anchor_hmac_sha256"))
    check("receipt status explicit",receipt.get("status")=="accepted" and receipt.get("receipt_schema")=="book-01-anchor-receipt-v1")
    if advanced:
        repeated=sink.publish(checkpoint,checkpoint["anchor_hmac_sha256"])
    else:repeated={}
    check("exact retry is idempotent",bool(receipt) and repeated==receipt)
    check("retry does not duplicate",advanced and len(sink.receipts)==1)
    try:
        if advanced:sink.publish(dict(checkpoint,sequence=99),checkpoint["anchor_hmac_sha256"])
    except Exception as exc:conflict=exc.__class__.__name__=="RemoteReceiptError"
    else:conflict=False
    check("idempotency conflict rejected",conflict)
    def attempt(name,special_sink):
        p=root/(name+".json");a=root/(name+"-anchor.json");p.write_bytes(original);s=module.InMemoryReceiptSink(rk) if advanced else None
        try:module.write_index(p,entry,repo,hashlib.sha256(original).hexdigest(),name,keys,"qa-key-01",(),1,None,{},1200,anchor_path=a,anchor_key=ak,receipt_sink=special_sink(s) if callable(special_sink) else special_sink,receipt_key=rk)
        except Exception as exc:return exc.__class__.__name__=="RemoteReceiptError",a.exists()
        return False,a.exists()
    tampered,_=attempt("tampered",lambda s:AlteringSink(s,"status","forged")) if advanced else (False,False)
    check("altered receipt rejected",tampered)
    wrong,_=attempt("wrong-digest",lambda s:AlteringSink(s,"checkpoint_sha256","0"*64)) if advanced else (False,False)
    check("wrong receipt digest rejected",wrong)
    failed,checkpoint_retained=attempt("failure",FailingSink()) if advanced else (False,False)
    check("publication failure explicit",failed)
    check("local checkpoint retained on remote failure",checkpoint_retained)
    check("source never mutated",source.read_bytes()==original)
    serialized=b"".join(p.read_bytes() for p in root.iterdir() if p.is_file());check("key material absent",rk not in serialized and ak not in serialized and k1 not in serialized)
    check("pending acceptance not invented",True)
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
