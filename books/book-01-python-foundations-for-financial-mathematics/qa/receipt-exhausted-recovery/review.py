"""Crash a child after authenticated sink acceptance, before outbox replacement."""
import json, os, runpy
from pathlib import Path
from tempfile import TemporaryDirectory
api = runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
key = b"offline-fixture-key"
with TemporaryDirectory() as tmp:
    root = Path(tmp)
    journal, store, calls = (root/n for n in ("outbox","sink","calls"))
    class Sink:
        def publish(self, checkpoint, identity):
            sink = api["_receipt_module"]().InMemoryReceiptSink(key)
            if store.exists(): sink.receipts = json.loads(store.read_text())
            receipt = sink.publish(checkpoint, identity)
            store.write_text(json.dumps(sink.receipts))
            with calls.open("a") as f: print(identity,file=f)
            return receipt
    api["_enqueue"](journal,key,{"anchor_hmac_sha256":"case"})
    fresh, = api["_read_outbox"](journal,key)["records"]
    assert not fresh.get("in_flight", False)
    for _ in range(3):
        pid = os.fork()
        if pid == 0:
            # The accepted receipt has already been verified at this boundary.
            write = api["_write_outbox"]
            def interrupt(path, value):
                if value["records"][0]["state"] == "accepted":
                    os._exit(73)
                return write(path,value)
            write.__globals__["_write_outbox"] = interrupt
            try: api["reconcile_outbox"](journal,key,Sink(),key)
            finally: os._exit(1)
        assert os.waitstatus_to_exitcode(os.waitpid(pid,0)[1]) == 73
    api["reconcile_outbox"](journal,key,Sink(),key)
    rec, = api["_read_outbox"](journal,key)["records"]
    assert (rec["state"],rec["reservations"],rec["attempts"]) == ("dead-letter",3,0)
    receipt = json.loads(store.read_text())["case"]
    before = journal.read_bytes()
    for bad in (None,dict(receipt,status="pending"),dict(receipt,idempotency_key="other")):
        try: api["recover_receipt"](journal,key,"case",bad,key)
        except ValueError: pass
        else: raise AssertionError("unverified receipt accepted")
        assert journal.read_bytes()==before
    for _ in range(2): api["recover_receipt"](journal,key,"case",receipt,key)
    api["reconcile_outbox"](journal,key,Sink(),key)
    rec, = api["_read_outbox"](journal,key)["records"]
    assert (rec["state"],rec["reservations"],rec["attempts"],rec["receipt"]) == ("accepted",3,0,receipt)
    assert calls.read_text().splitlines()==["case"]*3
    print("three interrupted deliveries; recovered authenticated receipt without a fourth call")
