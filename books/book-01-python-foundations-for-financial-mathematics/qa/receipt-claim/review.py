"""Two independent writers; first delivery is held while the second starts."""
from pathlib import Path
from multiprocessing import get_context
from tempfile import TemporaryDirectory
import runpy
api = runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
ctx = get_context("fork")
calls = ctx.Value("i",0)
entered, release, started = (ctx.Event() for _ in range(3))
class Offline:
    def publish(self,*args):
        with calls.get_lock(): calls.value += 1
        entered.set()
        assert release.wait(5)
        raise OSError("offline")

def worker(path, second):
    if second: started.set()
    try: api["reconcile_outbox"](path,b"k",Offline(),b"k")
    except ValueError as exc: assert type(exc).__name__ == "RemoteReceiptError"

with TemporaryDirectory() as tmp:
    path = Path(tmp)/"outbox"
    api["_enqueue"](path,b"k",{"anchor_hmac_sha256":"fixture"})
    a,b = (ctx.Process(target=worker,args=(path,i)) for i in (False,True))
    a.start(); assert entered.wait(5)
    b.start(); assert started.wait(5)
    b.join(.4)
    release.set()
    for p in (a,b): p.join(6); assert p.exitcode == 0
    rec, = api["_read_outbox"](path,b"k")["records"]
    print("deliveries, journaled attempts:", calls.value, rec["attempts"])
    assert calls.value == rec["attempts"] == 2
