from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
api=runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
key=b"local-fixture-key"
with TemporaryDirectory() as tmp:
    path=Path(tmp)/"journal"; calls=[]
    real=api["_receipt_module"]().InMemoryReceiptSink(key)
    class Sink:
        def publish(self,c,k):
            calls.append(k)
            if k=="offline": raise OSError("unavailable")
            if k=="invalid": return {}
            return real.publish(c,k)
    for k in ("offline","ok","invalid"): api["_enqueue"](path,key,{"anchor_hmac_sha256":k})
    for n in range(1,4):
        state="pending" if n<3 else "dead-letter"
        expected={"offline":state,"invalid":state}
        if n==1: expected["ok"]="accepted"
        try: api["reconcile_outbox"](path,key,Sink(),key)
        except ValueError as e:
            assert type(e).__name__=="RemoteReceiptError"
            assert getattr(e,"outcomes",None)==expected,(n,getattr(e,"outcomes",None))
            assert getattr(e,"failure_stages",None)=={"offline":"publish","invalid":"verify"}, vars(e)
        else: raise AssertionError("missing batch error")
        for rec in api["_read_outbox"](path,key)["records"]:
            assert rec["state"]==expected.get(rec["idempotency_key"],"accepted")
    assert calls==["offline","ok","invalid","offline","invalid","offline","invalid"]
    print("three passes: complete per-identity outcomes, no repeated healthy delivery")
