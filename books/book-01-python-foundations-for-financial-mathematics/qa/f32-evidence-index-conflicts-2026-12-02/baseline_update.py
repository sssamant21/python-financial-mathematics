"""Retained permissive updater used to demonstrate conflict failures."""
from copy import deepcopy

def append_producer(index, entry, repo_root):
    result = deepcopy(index)
    result["producers"] = [item for item in result["producers"]
                           if item.get("producer_id") != entry.get("producer_id")]
    result["producers"].append(deepcopy(entry))
    return result
