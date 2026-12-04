"""Generate an actual pre-history dead letter, then retry using the current writer."""
import runpy, subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
root=Path(__file__).resolve().parents[4]
writer=next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))
pin="5213af1513803f239073043bfa159e1013604ae6"
path=writer.relative_to(root)
def source(p):
    return subprocess.check_output(["git","show",f"{pin}:{p.relative_to(root)}"],cwd=root)
with TemporaryDirectory() as tmp:
    stage=Path(tmp)
    # Only these two modules are loaded by the legacy fixture.
    receipt=next(writer.parent.parent.glob("f32-*-remote-receipt-*/receipt_write.py"))
    for p in (writer,receipt):
        copy=stage/p.relative_to(root); copy.parent.mkdir(parents=True); copy.write_bytes(source(p))
    old=runpy.run_path(str(stage/path)); new=runpy.run_path(str(writer))
    journal=stage/"journal"; key=b"legacy-fixture-key"
    class Invalid:
        def publish(self,*args): return {}
    def fail(api):
        try: api["reconcile_outbox"](journal,key,Invalid(),key)
        except ValueError as exc: assert type(exc).__name__=="RemoteReceiptError"
        else: raise AssertionError("expected an invalid-receipt error")
    old["_enqueue"](journal,key,{"anchor_hmac_sha256":"case"})
    for _ in range(3): fail(old)
    def record(): return new["_read_outbox"](journal,key)["records"][0]
    assert (record()["state"],record()["attempts"])==("dead-letter",3)
    assert "failure_history" not in record()
    new["redrive"](journal,key,"case","first current retry")
    assert "failure_history" not in record()
    fail(new)
    observed=[{"reservation":4,"stage":"verify"}]
    assert record()["failure_history"]==observed and record()["state"]=="dead-letter"
    new["redrive"](journal,key,"case","sink restored")
    sink=new["_receipt_module"]().InMemoryReceiptSink(key)
    new["reconcile_outbox"](journal,key,sink,key)
    r=record()
    assert (r["attempts"],r["reservations"],r["state"],r["failure_history"])==(5,5,"accepted",observed)
    print("legacy reservations 1–3 remain unattributed; only failure 4 recorded; retry 5 accepted")
