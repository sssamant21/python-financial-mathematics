"""Key-rotation and revocation policy for the supplemental evidence-index lock."""
from contextlib import contextmanager
from pathlib import Path
import fcntl, hashlib, hmac, importlib.util, json, os, time

class UnknownKeyError(ValueError): pass
class KeyRevokedError(ValueError): pass
class LockAuthenticationError(ValueError): pass

def _writer(repo_root):
    path=Path(repo_root)/"books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-atomic-write-2026-12-03/atomic_write.py"
    spec=importlib.util.spec_from_file_location("atomic_writer",path);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);return module

def _canonical(value): return json.dumps(value,sort_keys=True,separators=(",",":")).encode()
def _mac(key,value): return hmac.new(key,_canonical(value),hashlib.sha256).hexdigest()

def _key(keyring,key_id):
    try: value=keyring[key_id]
    except KeyError as exc: raise UnknownKeyError("unknown key identity") from exc
    if not isinstance(value,bytes) or len(value)<16: raise ValueError("key must contain at least 16 bytes")
    return value

def _metadata(handle,keyring,revoked):
    handle.seek(0);raw=handle.read()
    if not raw:return {}
    try:value=json.loads(raw.decode())
    except (UnicodeDecodeError,json.JSONDecodeError) as exc:raise LockAuthenticationError("invalid lock metadata") from exc
    key_id=value.get("key_id")
    if key_id in revoked:raise KeyRevokedError("current metadata key is revoked; rotate before revocation")
    key=_key(keyring,key_id);supplied=value.pop("metadata_hmac_sha256",None)
    if not isinstance(supplied,str) or not hmac.compare_digest(supplied,_mac(key,value)):raise LockAuthenticationError("metadata authentication failed")
    value["metadata_hmac_sha256"]=supplied;return value

def _record(handle,owner,token,state,key,key_id):
    value={"lock_schema":"book-01-evidence-lock-v4","auth_algorithm":"HMAC-SHA256","key_id":key_id,"owner_id":owner,"pid":os.getpid(),"fencing_token":token,"state":state}
    value["metadata_hmac_sha256"]=_mac(key,value);handle.seek(0);handle.truncate();handle.write((json.dumps(value,sort_keys=True)+"\n").encode());handle.flush();os.fsync(handle.fileno())

def _audit_path(index_path):
    path=Path(index_path);return path.with_name("."+path.name+".lock.audit.json")

def _verify_events(journal,keyring):
    previous=journal.get("truncated_before_hmac_sha256")
    for event in journal.get("events",[]):
        copy=dict(event);supplied=copy.pop("event_hmac_sha256",None);key=_key(keyring,copy.get("key_id"))
        if copy.get("previous_event_hmac_sha256")!=previous or not isinstance(supplied,str) or not hmac.compare_digest(supplied,_mac(key,copy)):raise LockAuthenticationError("audit authentication failed")
        previous=supplied

def _append_audit(index_path,token,owner,outcome,keyring,active_key_id,maximum=4):
    path=_audit_path(index_path)
    journal=json.loads(path.read_text()) if path.exists() else {"audit_schema":"book-01-evidence-lock-audit-v3","auth_algorithm":"HMAC-SHA256","truncated_before_hmac_sha256":None,"events":[]}
    _verify_events(journal,keyring);previous=journal["events"][-1]["event_hmac_sha256"] if journal["events"] else journal["truncated_before_hmac_sha256"]
    event={"fencing_token":token,"owner_id":owner,"outcome":outcome,"previous_event_hmac_sha256":previous,"key_id":active_key_id};event["event_hmac_sha256"]=_mac(_key(keyring,active_key_id),event);journal["events"].append(event)
    if len(journal["events"])>maximum:
        dropped=journal["events"][:-maximum];journal["truncated_before_hmac_sha256"]=dropped[-1]["event_hmac_sha256"];journal["events"]=journal["events"][-maximum:]
    temporary=path.with_suffix(path.suffix+".tmp");temporary.write_text(json.dumps(journal,indent=2,sort_keys=True)+"\n");os.replace(temporary,path)

@contextmanager
def index_lock(index_path,owner,keyring,active_key_id,revoked_key_ids=(),timeout_seconds=1):
    revoked=set(revoked_key_ids)
    if active_key_id in revoked:raise KeyRevokedError("active key is revoked")
    active_key=_key(keyring,active_key_id);path=Path(index_path);lock=path.with_name("."+path.name+".lock");handle=lock.open("a+b");deadline=time.monotonic()+timeout_seconds;outcome="released"
    try:
        while True:
            try:fcntl.flock(handle.fileno(),fcntl.LOCK_EX|fcntl.LOCK_NB);break
            except BlockingIOError:
                if time.monotonic()>=deadline:raise TimeoutError("evidence index lock is held")
                time.sleep(.01)
        previous=_metadata(handle,keyring,revoked).get("fencing_token",0);token=previous+1 if isinstance(previous,int) and previous>=0 else 1;_record(handle,owner,token,"held",active_key,active_key_id)
        try:yield lock,token
        except BaseException as exc:outcome="error:"+exc.__class__.__name__;raise
        finally:_record(handle,owner,token,"released",active_key,active_key_id);_append_audit(path,token,owner,outcome,keyring,active_key_id)
    finally:
        try:fcntl.flock(handle.fileno(),fcntl.LOCK_UN)
        finally:handle.close()

def write_index(index_path,entry,repo_root,expected_sha256,owner_id,keyring,active_key_id,revoked_key_ids=(),timeout_seconds=1):
    with index_lock(index_path,owner_id,keyring,active_key_id,revoked_key_ids,timeout_seconds):
        path=Path(index_path)
        for candidate in path.parent.glob(f".{path.name}.*.tmp"):
            if candidate.is_file() or candidate.is_symlink():candidate.unlink()
        return _writer(repo_root).write_index(index_path,entry,repo_root,expected_sha256)
