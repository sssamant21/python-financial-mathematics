from pathlib import Path
import importlib.util,sys
p=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location("candidate",p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);report=module.build_report();policy=report.get("schema_compatibility_policy");validator=getattr(module,"validate_report_envelope",None);rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name,repr(value))
def rejects(value,match):
    if not callable(validator):return False
    try:validator(value)
    except Exception as exc:return isinstance(exc,ValueError) and match in str(exc)
    return False
check("exact version consumer rule",isinstance(policy,dict) and policy.get("consumer_rule")=="exact report_schema_version match")
required=policy.get("required_top_level_fields",[]) if isinstance(policy,dict) else []
check("required envelope fields",set(required)=={"purpose","report_schema_version","component_model_identity","serialization_contract","cash_flow","sensitivity","replication","allocation","account","limitations","validation_execution","independent_review","approval"})
check("additional fields allowed",isinstance(policy,dict) and policy.get("additional_fields")=="allowed")
statuses=policy.get("status_values",{}) if isinstance(policy,dict) else {}
check("status values explicit",statuses.get("validation_execution")==["not run","passed","failed"] and statuses.get("independent_review")==["pending","approved","changes requested"] and statuses.get("approval")==["pending","approved","rejected"])
check("current report valid",callable(validator) and validator(report) is True)
missing=dict(report);missing.pop("cash_flow")
check("missing field rejected",rejects(missing,"missing required"))
wrong=dict(report,report_schema_version="section-21.9-v2")
check("version mismatch rejected",rejects(wrong,"version mismatch"))
invalid_execution=dict(report,validation_execution="assumed")
check("execution state rejected",rejects(invalid_execution,"unsupported validation_execution"))
invalid_review=dict(report,independent_review="self-reviewed")
check("review state rejected",rejects(invalid_review,"unsupported independent_review"))
additive=dict(report,new_optional_field=True)
check("additive field accepted",callable(validator) and validator(additive) is True)
check("results unchanged",(report["cash_flow"]["value"],report["account"]["ending_balance"])==(50.0,1600.0))
check("pending unchanged",(report["validation_execution"],report["independent_review"],report["approval"])==("not run","pending","pending"))
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
