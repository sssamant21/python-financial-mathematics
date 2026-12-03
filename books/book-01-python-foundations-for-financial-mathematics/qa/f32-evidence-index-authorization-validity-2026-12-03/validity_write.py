"""Replay- and validity-bounded authorization layered on the F32 rotation wrapper."""
from pathlib import Path
import hashlib, hmac, importlib.util, json, time


class AuthorizationReplayError(ValueError):
    pass


class AuthorizationValidityError(ValueError):
    pass


def _base():
    path = Path(__file__).parent.parent / "f32-evidence-index-rotation-authorization-2026-12-03" / "authorized_write.py"
    spec = importlib.util.spec_from_file_location("authorized_rotation", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def _mac(key, value):
    return hmac.new(key, _canonical(value), hashlib.sha256).hexdigest()


def _used_authorization_ids(index_path):
    path = Path(index_path)
    audit = path.with_name("." + path.name + ".lock.audit.json")
    if not audit.exists():
        return set()
    journal = json.loads(audit.read_text())
    return {event.get("transition_authorization_id") for event in journal.get("events", [])
            if event.get("transition_authorization_id")}


def _validate_validity(index_path, authorization, now, keyring, recovery_keys, maximum_lifetime=3600):
    if not isinstance(authorization, dict):
        return
    authorization_id = authorization.get("authorization_id")
    issued = authorization.get("issued_at_epoch")
    expires = authorization.get("expires_at_epoch")
    if not isinstance(authorization_id, str) or not authorization_id:
        raise AuthorizationValidityError("authorization identity required")
    if authorization_id in _used_authorization_ids(index_path):
        raise AuthorizationReplayError("transition authorization already used")
    if (not isinstance(issued, int) or isinstance(issued, bool) or
            not isinstance(expires, int) or isinstance(expires, bool)):
        raise AuthorizationValidityError("integer authorization validity bounds required")
    if issued > now or expires <= now or expires <= issued or expires - issued > maximum_lifetime:
        raise AuthorizationValidityError("authorization outside bounded validity interval")
    names = ["authorization_id", "from_key_id", "to_key_id", "issued_at_epoch", "expires_at_epoch"]
    if authorization.get("reason") == "compromise":
        names += ["reason", "recovery_key_id"]
    core = {name: authorization.get(name) for name in names}
    signatures = authorization.get("validity_signatures", {})
    required = [core["to_key_id"]]
    if core.get("reason") == "compromise":
        required.append(core.get("recovery_key_id"))
    else:
        required.append(core.get("from_key_id"))
    for key_id in required:
        key = recovery_keys.get(key_id) if key_id in recovery_keys else keyring.get(key_id)
        supplied = signatures.get(key_id, "") if isinstance(signatures, dict) else ""
        if not isinstance(key, bytes) or not hmac.compare_digest(supplied, _mac(key, core)):
            raise AuthorizationValidityError("authorization validity signature invalid")


def write_index(index_path, entry, repo_root, expected_sha256, owner_id, keyring,
                active_key_id, revoked_key_ids=(), timeout_seconds=1,
                transition_authorization=None, recovery_keys=None,
                authorization_time=None):
    base = _base()
    path = Path(index_path)
    lock = path.with_name("." + path.name + ".lock")
    current_key_id = None
    if lock.exists() and lock.stat().st_size:
        current_key_id = json.loads(lock.read_text()).get("key_id")
    if current_key_id and current_key_id != active_key_id:
        now = int(time.time()) if authorization_time is None else authorization_time
        if not isinstance(now, int) or isinstance(now, bool):
            raise AuthorizationValidityError("integer authorization time required")
        _validate_validity(path, transition_authorization, now, keyring, recovery_keys or {})
    return base.write_index(index_path, entry, repo_root, expected_sha256, owner_id,
                            keyring, active_key_id, revoked_key_ids, timeout_seconds,
                            transition_authorization, recovery_keys or {})
