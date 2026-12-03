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
        journal=api["_enqueue"](path,key,checkpoint)
        record=journal["records"][0]
        record.update(state="dead-letter",reservations=3)
        journal["records"][0]=api["_seal"](record,key)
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
            try:
                if action=="recover": api["recover_receipt"](path,key,"case",receipt,key)
                else: api["redrive"](path,key,"case","operator retry")
            except ValueError:
                assert not leader
            else: assert leader
        a=ctx.Process(target=worker,args=(first,True))
        z=ctx.Process(target=worker,args=("redrive" if first=="recover" else "recover",False))
        a.start(); assert held.wait(5); z.start(); assert started.wait(5)
        try:
            z.join(.2); assert z.is_alive()
        finally: release.set()
        for p in (a,z): p.join(6); assert p.exitcode==0
        r,=api["_read_outbox"](path,key)["records"]
        recovered=first=="recover"
        assert r["state"]==("accepted" if recovered else "pending")
        assert r["receipt"]==(receipt if recovered else None)
        assert len(r.get("redrives",[]))==int(not recovered)
        assert (r["reservations"],r["attempts"])==(3,0)
        print(first,"won;",r["state"],"with unchanged counters")
