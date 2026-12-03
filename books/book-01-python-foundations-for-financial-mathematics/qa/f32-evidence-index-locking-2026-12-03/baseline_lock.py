"""Retained metadata-only lock used to demonstrate missing serialization."""
from contextlib import contextmanager
from pathlib import Path
import importlib.util, json

def _writer(repo_root):
    p=Path(repo_root)/"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-atomic-write-2026-12-03/atomic_write.py"
    spec=importlib.util.spec_from_file_location("atomic_writer",p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m

@contextmanager
def index_lock(index_path,owner_id,timeout_seconds=1):
    lock=Path(index_path).with_name("."+Path(index_path).name+".lock")
    lock.write_text(json.dumps({"owner_id":owner_id,"state":"held"})+"\n")
    try: yield lock
    finally: lock.write_text(json.dumps({"owner_id":owner_id,"state":"released"})+"\n")

def write_index(index_path,entry,repo_root,expected_sha256,owner_id,timeout_seconds=1):
    with index_lock(index_path,owner_id,timeout_seconds):
        return _writer(repo_root).write_index(index_path,entry,repo_root,expected_sha256)
