"""Expected-digest, atomic writer for the supplemental Book 1 evidence index."""
from copy import deepcopy
from pathlib import Path, PurePosixPath
import hashlib, json, os, tempfile

class StaleBaseError(ValueError):
    pass

def _manifest(repo_root, entry):
    value = entry.get("manifest_path")
    if not isinstance(value, str) or PurePosixPath(value).is_absolute() or ".." in PurePosixPath(value).parts:
        raise ValueError("manifest path must be safe and repository-relative")
    path = Path(repo_root) / value
    if not path.is_file():
        raise ValueError("manifest does not exist")
    return json.loads(path.read_text())

def _append(index, entry, repo_root):
    if index.get("index_schema") != "book-01-evidence-index-v1" or not isinstance(index.get("producers"), list):
        raise ValueError("unsupported evidence index")
    candidate = deepcopy(entry)
    for existing in index["producers"]:
        if existing.get("producer_id") == candidate.get("producer_id"):
            if existing == candidate:
                return deepcopy(index)
            raise ValueError("producer id conflict")
    revision = _manifest(repo_root, candidate).get("source_revision")
    if not revision:
        raise ValueError("candidate source revision is required")
    if any(_manifest(repo_root, existing).get("source_revision") == revision for existing in index["producers"]):
        raise ValueError("source revision already indexed")
    result = deepcopy(index); result["producers"].append(candidate); return result

def write_index(index_path, entry, repo_root, expected_sha256, fail_before_replace=False):
    path = Path(index_path)
    original = path.read_bytes()
    if hashlib.sha256(original).hexdigest() != expected_sha256:
        raise StaleBaseError("evidence index changed since it was read")
    current = json.loads(original)
    updated = _append(current, entry, repo_root)
    if updated == current:
        return hashlib.sha256(original).hexdigest()
    payload = (json.dumps(updated, indent=2) + "\n").encode()
    fd, temporary = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(payload); handle.flush(); os.fsync(handle.fileno())
        if fail_before_replace:
            raise RuntimeError("simulated failure before atomic replace")
        os.replace(temporary, path)
        directory = os.open(path.parent, os.O_RDONLY)
        try: os.fsync(directory)
        finally: os.close(directory)
    finally:
        try: Path(temporary).unlink()
        except FileNotFoundError: pass
    return hashlib.sha256(payload).hexdigest()
