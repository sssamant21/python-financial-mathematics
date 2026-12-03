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
    rec, = api["_read_outbox"](journal,key)["records"]
    assert (rec["state"],rec["attempts"]) == ("pending",0)
    print("interrupted",rec.get("in_flight"),rec.get("reservations"),flush=True)
    assert rec.get("in_flight") is True and rec.get("reservations") == 1
    first = json.loads(store.read_text())
    for _ in range(2): api["reconcile_outbox"](journal,key,Sink(),key)
    rec, = api["_read_outbox"](journal,key)["records"]
    assert (rec["state"],rec["attempts"],rec["receipt"]) == ("accepted",1,first["case"])
    assert rec["reservations"] == 2 and not rec["in_flight"]
    assert json.loads(store.read_text()) == first and len(first)==1
    assert calls.read_text().splitlines() == ["case","case"]
    print("two sink calls; one stable receipt; one locally committed attempt")
