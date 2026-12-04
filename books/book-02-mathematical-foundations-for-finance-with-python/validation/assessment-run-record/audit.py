"""Q52–53: audit retained evidence, without rerunning V-402."""
import gzip
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1] / "full-runtime-v402"
with gzip.open(root / "runtime.json.gz") as stream:
    record = json.load(stream)
manifest = {row["path"]:row["sha"] for row in record["manifest"]}
assert len(manifest) == len(record["manifest"]) == 698
assert record["executable_source_revision"] == "bec334a592ad6dfc73a85df4a9bf6356c8cd3041"
assert record["hashes_verified_before"] and record["hashes_verified_after"]
scripts = record["scripts"]
assert len({s["path"] for s in scripts}) == len(scripts) == 429
assert all(s["path"] in manifest and s["passed"] and s["exit_code"] == 0
           and isinstance(s["stdout"],str) and isinstance(s["stderr"],str) for s in scripts)
assert record["python"] and record["platform"] and record["assertions_enabled"]
print("429 retained execution records, 698 manifest entries; no new full run")
