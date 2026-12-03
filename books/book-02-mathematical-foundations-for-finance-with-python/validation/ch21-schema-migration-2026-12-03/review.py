from pathlib import Path
from copy import deepcopy
import importlib.util,sys
p=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location("candidate",p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);current=module.build_report();policy=current.get("schema_migration_policy");migrate=getattr(module,"migrate_report",None);rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name,repr(value))
def rejects(value,match):
    if not callable(migrate):return False
    try:migrate(value)
    except Exception as exc:return isinstance(exc,ValueError) and match in str(exc)
    return False
legacy=deepcopy(current);legacy["report_schema_version"]="section-21.9-v0";legacy["review_status"]=legacy.pop("independent_review");legacy["release_approval"]=legacy.pop("approval");original=deepcopy(legacy)
check("migration path declared",isinstance(policy,dict) and policy.get("supported_paths")==["section-21.9-v0 -> section-21.9-v1"])
check("field renames declared",isinstance(policy,dict) and policy.get("v0_field_renames")=={"review_status":"independent_review","release_approval":"approval"})
try:migrated=migrate(legacy) if callable(migrate) else {}
except Exception:migrated={}
check("legacy migrates",migrated.get("report_schema_version")=="section-21.9-v1")
check("review status preserved",migrated.get("independent_review")=="pending")
check("approval status preserved",migrated.get("approval")=="pending")
check("provenance recorded",migrated.get("migration_provenance",{}).get("source_version")=="section-21.9-v0")
check("legacy input unchanged",legacy==original)
check("additive field preserved",(lambda x:x.get("legacy_optional"))(migrate(dict(legacy,legacy_optional=7)) if callable(migrate) else {})==7)
ambiguous=deepcopy(legacy);ambiguous["independent_review"]="pending"
check("ambiguous fields rejected",rejects(ambiguous,"ambiguous"))
unsupported=deepcopy(legacy);unsupported["report_schema_version"]="section-21.9-v-unknown"
check("unsupported version rejected",rejects(unsupported,"unsupported migration"))
try:copy=migrate(current) if callable(migrate) else {}
except Exception:copy={}
check("current version copied",copy==current and copy is not current)
check("results unchanged",migrated.get("account",{}).get("ending_balance")==1600.0)
check("pending acceptance unchanged",(migrated.get("validation_execution"),migrated.get("independent_review"),migrated.get("approval"))==("not run","pending","pending"))
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
