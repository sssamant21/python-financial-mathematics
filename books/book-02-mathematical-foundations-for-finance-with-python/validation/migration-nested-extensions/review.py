from pathlib import Path
from copy import deepcopy
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-21/code"))
from section_21_09 import build_report, migrate_report
v = build_report()
v["report_schema_version"] = "section-21.9-v0"
v["review_status"] = v.pop("independent_review")
v["release_approval"] = v.pop("approval")
v["account"]["extra"] = [{"path":[False,None,3]}]
before = deepcopy(v)
result = migrate_report(v)
expected = deepcopy(before)
expected["report_schema_version"] = "section-21.9-v1"
expected["independent_review"] = expected.pop("review_status")
expected["approval"] = expected.pop("release_approval")
del result["migration_provenance"]
assert result == expected and result["account"]["ending_balance"] == 1000+3*200
result["account"]["extra"][0]["path"].append(7)
assert v == before
print("nested extension retained and detached; balance 1600")
