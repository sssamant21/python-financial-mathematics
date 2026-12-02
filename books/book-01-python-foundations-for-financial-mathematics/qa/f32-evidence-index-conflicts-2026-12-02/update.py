"""Append-only updater for the supplemental Book 1 evidence index."""
from copy import deepcopy
from pathlib import Path, PurePosixPath
import json

def _manifest(repo_root, entry):
    path = entry.get("manifest_path")
    if not isinstance(path, str) or PurePosixPath(path).is_absolute() or ".." in PurePosixPath(path).parts:
        raise ValueError("manifest path must be repository-relative and traversal-free")
    full = Path(repo_root) / path
    if not full.is_file():
        raise ValueError("manifest does not exist")
    return json.loads(full.read_text())

def append_producer(index, entry, repo_root):
    if index.get("index_schema") != "book-01-evidence-index-v1":
        raise ValueError("unsupported index schema")
    producers = index.get("producers")
    if not isinstance(producers, list):
        raise ValueError("producers must be a list")
    candidate = deepcopy(entry)
    if not isinstance(candidate.get("producer_id"), str) or not candidate["producer_id"]:
        raise ValueError("producer id is required")
    for existing in producers:
        if existing.get("producer_id") == candidate["producer_id"]:
            if existing == candidate:
                return deepcopy(index)
            raise ValueError("producer id conflict")
    candidate_revision = _manifest(repo_root, candidate).get("source_revision")
    if not candidate_revision:
        raise ValueError("candidate source revision is required")
    for existing in producers:
        if _manifest(repo_root, existing).get("source_revision") == candidate_revision:
            raise ValueError("source revision already indexed by another producer")
    result = deepcopy(index)
    result["producers"].append(candidate)
    return result
