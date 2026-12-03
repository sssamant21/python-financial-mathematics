from pathlib import Path
from copy import deepcopy
import importlib.util,sys
p=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location("candidate",p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);report=module.build_report();policy=report.get("nested_contract_policy");validator=getattr(module,"validate_component_contracts",None);rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name,repr(value))
def rejects(value,match):
    if not callable(validator):return False
    try:validator(value)
    except Exception as exc:return isinstance(exc,ValueError) and match in str(exc)
    return False
check("five nested components",isinstance(policy,dict) and policy.get("components")==["cash_flow","sensitivity","replication","allocation","account"])
check("required input source",isinstance(policy,dict) and policy.get("required_input_source")=="component_io_contracts.required_inputs")
check("required output source",isinstance(policy,dict) and policy.get("required_output_source")=="component_io_contracts.required_outputs")
check("additional fields allowed",isinstance(policy,dict) and policy.get("additional_component_fields")=="allowed")
check("current components valid",callable(validator) and validator(report) is True)
missing_output=deepcopy(report);missing_output["cash_flow"].pop("value")
check("missing output rejected",rejects(missing_output,"cash_flow missing required outputs"))
missing_input=deepcopy(report);missing_input["account"]["inputs"].pop("flow")
check("missing input rejected",rejects(missing_input,"account missing required inputs"))
missing_payload=deepcopy(report);missing_payload.pop("replication")
check("missing payload rejected",rejects(missing_payload,"missing required report fields"))
registry=deepcopy(report);registry["component_io_contracts"].pop("allocation")
check("registry mismatch rejected",rejects(registry,"registry mismatch"))
additive=deepcopy(report);additive["allocation"]["optional_diagnostic"]=True
check("nested additive field accepted",callable(validator) and validator(additive) is True)
check("results unchanged",(report["replication"]["solution"],report["account"]["ending_balance"])==((1.0,2.0),1600.0))
check("pending unchanged",(report["validation_execution"],report["independent_review"],report["approval"])==("not run","pending","pending"))
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
