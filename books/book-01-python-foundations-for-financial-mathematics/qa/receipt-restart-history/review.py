"""Each attempt uses a fresh interpreter; inspect only the authenticated journal."""
import runpy, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory
api=runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
key=b"local-fixture-key"
if len(sys.argv)>1:
    path,stage=Path(sys.argv[1]),sys.argv[2]
    class Sink:
        def publish(self,c,k):
            if stage=="publish": raise OSError("private-fixture-detail")
            if stage=="verify": return {}
            return api["_receipt_module"]().InMemoryReceiptSink(key).publish(c,k)
    try: api["reconcile_outbox"](path,key,Sink(),key)
    except ValueError as e: assert e.failure_stages=={"case":stage}
else:
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/"journal"
        api["_enqueue"](path,key,{"anchor_hmac_sha256":"case"})
        expected=[]
        for n,stage in enumerate(("publish","verify","accept"),1):
            subprocess.run([sys.executable,"-B",__file__,str(path),stage],check=True)
            if stage!="accept": expected.append({"reservation":n,"stage":stage})
            r,=api["_read_outbox"](path,key)["records"]
            assert r.get("failure_history")==expected,(r.get("failure_history"),expected)
            assert r["state"]==("accepted" if n==3 else "pending")
            assert "private-fixture-detail" not in path.read_text()
        print("two stage records survive fresh interpreters and later acceptance")
