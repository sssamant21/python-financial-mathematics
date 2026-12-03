"""Kill three local workers inside publish; recovery must stop without a fourth call."""
import os, runpy
from pathlib import Path
from tempfile import TemporaryDirectory
api=runpy.run_path(str(next(Path(__file__).resolve().parents[1].glob("f32-*-receipt-outbox-*/outbox_write.py"))))
with TemporaryDirectory() as tmp:
    root=Path(tmp); path=root/"outbox"; key=b"local"; calls=root/"calls"
    class Interrupt:
        def publish(self,*args):
            with calls.open("a") as f: print("called",file=f)
            os._exit(73)
    def reconcile():
        pid=os.fork()
        if pid==0:
            try: api["reconcile_outbox"](path,key,Interrupt(),key)
            except Exception: os._exit(1)
            os._exit(0)
        return os.waitstatus_to_exitcode(os.waitpid(pid,0)[1])
    api["_enqueue"](path,key,{"anchor_hmac_sha256":"case"})
    for _ in range(3): assert reconcile()==73
    code=reconcile()
    print("fourth recovery exit",code,"calls",len(calls.read_text().splitlines()),flush=True)
    assert code==0 and len(calls.read_text().splitlines())==3
    def record(): return api["_read_outbox"](path,key)["records"][0]
    r=record()
    assert (r["state"],r["reservations"],r["attempts"],r["receipt"])==("dead-letter",3,0,None)
    api["redrive"](path,key,"case","check uncertain outcome")
    assert reconcile()==73 and reconcile()==0 and record()["reservations"]==4
    print("one authorized additional reservation; no invented acceptance")
