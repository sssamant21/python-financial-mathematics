from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
api = runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
class Offline:
    calls = 0
    def publish(self, checkpoint, key):
        self.calls += 1
        raise OSError("offline")
with TemporaryDirectory() as tmp:
    path = Path(tmp)/"outbox.json"
    key = b"local-only-retry-fixture"
    api["_enqueue"](path, key, {"anchor_hmac_sha256": "fixture"})
    sink = Offline()
    for _ in range(5):
        try:
            api["reconcile_outbox"](path, key, sink, key)
        except ValueError as exc:
            assert type(exc).__name__ == "RemoteReceiptError"
    record, = api["_read_outbox"](path, key)["records"]
    print(sink.calls, record["attempts"], record["state"])
    assert (sink.calls, record["attempts"], record["state"]) == (3, 3, "dead-letter")
