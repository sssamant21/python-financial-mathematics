from pathlib import Path
from copy import deepcopy
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report, migrate_report
v = build_report()
v["report_schema_version"] = "section-21.9-v0"
v["review_status"] = v.pop("independent_review")
v["release_approval"] = v.pop("approval")
v["migration_provenance"] = {"prior": "retain"}
before = deepcopy(v)
try:
    migrate_report(v)
except ValueError as exc:
    assert "migration_provenance" in str(exc)
else:
    raise AssertionError("existing provenance silently overwritten")
assert v == before
del v["migration_provenance"]
assert migrate_report(v)["account"]["ending_balance"] == 1000 + 3*200
print("collision rejected; input unchanged; ordinary migration reconciles to 1600")
