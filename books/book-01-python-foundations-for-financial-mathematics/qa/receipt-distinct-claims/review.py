"""Exercise both lock orders with independent POSIX processes, no delivery."""
from pathlib import Path
from tempfile import TemporaryDirectory
from multiprocessing import get_context
import runpy
api=runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
ctx=get_context("fork")
key=b"local-fixture-key"
for first in ("recover","redrive"):
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/"outbox"
        checkpoint={"anchor_hmac_sha256":"case"}
        receipt=api["_receipt_module"]().InMemoryReceiptSink(key).publish(checkpoint,"case")
        # Seed the authenticated exhausted state; this probe tests claims, not exhaustion.
        api["_enqueue"](path,key,checkpoint)
        journal=api["_enqueue"](path,key,{"anchor_hmac_sha256":"other"})
        for i, record in enumerate(journal["records"]):
            record.update(state="dead-letter",reservations=3)
            journal["records"][i]=api["_seal"](record,key)
        api["_write_outbox"](path,journal)
        held, release, started = (ctx.Event() for _ in range(3))
        def worker(action,leader):
            if leader:
                write=api["_write_outbox"]
                def delayed(*args):
                    held.set(); assert release.wait(5)
                    return write(*args)
                write.__globals__["_write_outbox"]=delayed
            else: started.set()
            if action=="recover": api["recover_receipt"](path,key,"case",receipt,key)
            else: api["redrive"](path,key,"other","operator retry")
        a=ctx.Process(target=worker,args=(first,True))
        z=ctx.Process(target=worker,args=("redrive" if first=="recover" else "recover",False))
        a.start(); assert held.wait(5); z.start(); assert started.wait(5)
        try:
            z.join(.2); assert z.is_alive()
        finally: release.set()
        for p in (a,z): p.join(6); assert p.exitcode==0
        left,right=api["_read_outbox"](path,key)["records"]
        assert (left["idempotency_key"],left["state"],left["receipt"])==("case","accepted",receipt)
        assert not left.get("redrives")
        assert (right["idempotency_key"],right["state"],right["receipt"])==("other","pending",None)
        assert right["redrives"]==[{"after_attempt":0,"reason":"operator retry"}]
        assert all((r["reservations"],r["attempts"])==(3,0) for r in (left,right))
        print(first,"first: authenticated recovery and distinct pending retry both retained")
