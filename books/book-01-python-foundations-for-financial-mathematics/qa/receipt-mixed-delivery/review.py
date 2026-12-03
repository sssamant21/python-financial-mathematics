from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
api=runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
key=b"local-fixture-key"
with TemporaryDirectory() as tmp:
    path=Path(tmp)/"outbox"
    real=api["_receipt_module"]().InMemoryReceiptSink(key)
    calls=[]
    class Sink:
        def publish(self,checkpoint,identity):
            calls.append(identity)
            if identity=="offline": raise OSError("fixture unavailable")
            return real.publish(checkpoint,identity)
    for identity in ("offline","healthy"):
        api["_enqueue"](path,key,{"anchor_hmac_sha256":identity})
    for attempt in range(1,4):
        try: api["reconcile_outbox"](path,key,Sink(),key)
        except ValueError as e: assert type(e).__name__=="RemoteReceiptError"
        else: raise AssertionError("delivery failure suppressed")
        bad,good=api["_read_outbox"](path,key)["records"]
        assert (bad["attempts"],bad["state"])==(attempt,"pending" if attempt<3 else "dead-letter")
        assert (good["attempts"],good["state"])==(1,"accepted"), (calls,good["state"])
        assert good["receipt"]==real.receipts["healthy"]
    api["reconcile_outbox"](path,key,Sink(),key)
    assert calls==["offline","healthy","offline","offline"]
    print("healthy accepted on first pass; offline failed explicitly three times; no duplicate delivery")
