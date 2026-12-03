"""Retained direct writer used to demonstrate stale-base and partial-write failures."""
from pathlib import Path
import hashlib, json

def write_index(index_path, entry, repo_root, expected_sha256, fail_before_replace=False):
    path = Path(index_path)
    data = json.loads(path.read_text())
    data["producers"] = [p for p in data["producers"] if p.get("producer_id") != entry.get("producer_id")]
    data["producers"].append(entry)
    payload = (json.dumps(data, indent=2) + "\n").encode()
    path.write_bytes(payload)
    if fail_before_replace:
        raise RuntimeError("simulated write interruption")
    return hashlib.sha256(payload).hexdigest()
