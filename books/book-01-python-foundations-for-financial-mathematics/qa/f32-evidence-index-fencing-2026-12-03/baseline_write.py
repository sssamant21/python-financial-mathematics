"""Process-serialized wrapper for the supplemental atomic evidence-index writer."""
from contextlib import contextmanager
from pathlib import Path
import fcntl, importlib.util, json, os, time

def _writer(repo_root):
    p=Path(repo_root)/"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-atomic-write-2026-12-03/atomic_write.py"
    spec=importlib.util.spec_from_file_location("atomic_writer",p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

@contextmanager
def index_lock(index_path,owner_id,timeout_seconds=1):
    lock=Path(index_path).with_name("."+Path(index_path).name+".lock")
    handle=lock.open("a+b");deadline=time.monotonic()+timeout_seconds
    try:
        while True:
            try: fcntl.flock(handle.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB);break
            except BlockingIOError:
                if time.monotonic()>=deadline: raise TimeoutError("evidence index lock is held")
                time.sleep(.01)
        handle.seek(0);handle.truncate();handle.write((json.dumps({"owner_id":owner_id,"pid":os.getpid(),"state":"held"})+"\n").encode());handle.flush();os.fsync(handle.fileno())
        yield lock
        handle.seek(0);handle.truncate();handle.write((json.dumps({"owner_id":owner_id,"pid":os.getpid(),"state":"released"})+"\n").encode());handle.flush();os.fsync(handle.fileno())
    finally:
        try: fcntl.flock(handle.fileno(),fcntl.LOCK_UN)
        finally: handle.close()

def write_index(index_path,entry,repo_root,expected_sha256,owner_id,timeout_seconds=1):
    with index_lock(index_path,owner_id,timeout_seconds):
        return _writer(repo_root).write_index(index_path,entry,repo_root,expected_sha256)
