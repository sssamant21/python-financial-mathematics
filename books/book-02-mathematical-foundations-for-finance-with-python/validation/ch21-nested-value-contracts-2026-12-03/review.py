from pathlib import Path
from copy import deepcopy
import importlib.util,math,sys
p=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location("candidate",p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);report=module.build_report();policy=report.get("nested_value_policy");validator=getattr(module,"validate_component_values",None);rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name,repr(value))
def rejects(value,match):
    if not callable(validator):return False
    try:validator(value)
    except Exception as exc:return isinstance(exc,ValueError) and match in str(exc)
    return False
check("five value-contract components",isinstance(policy,dict) and policy.get("components")==["cash_flow","sensitivity","replication","allocation","account"])
check("finite binary64 policy",isinstance(policy,dict) and policy.get("number_policy")=="finite real; booleans excluded")
check("current values valid",callable(validator) and validator(report) is True)
boolean=deepcopy(report);boolean["cash_flow"]["inputs"]["amount"]=True
check("boolean numeric rejected",rejects(boolean,"cash_flow.inputs.amount"))
nonfinite=deepcopy(report);nonfinite["sensitivity"]["finite_difference"]["estimate"]=math.inf
check("nonfinite value rejected",rejects(nonfinite,"sensitivity.finite_difference.estimate"))
shape=deepcopy(report);shape["replication"]["inputs"]["matrix"]=[[1,1,0],[1,2,0]]
check("matrix shape rejected",rejects(shape,"replication.inputs.matrix"))
negative=deepcopy(report);negative["account"]["inputs"]["years"]=-1
check("negative horizon rejected",rejects(negative,"account.inputs.years"))
empty=deepcopy(report);empty["allocation"]["method"]=" "
check("empty method rejected",rejects(empty,"allocation.method"))
mapping=deepcopy(report);mapping["allocation"]["diagnostics"]=[]
check("diagnostic mapping rejected",rejects(mapping,"allocation.diagnostics"))
pair=deepcopy(report);pair["replication"]["solution"]=[1]
check("pair shape rejected",rejects(pair,"replication.solution"))
additive=deepcopy(report);additive["cash_flow"]["optional_note"]="allowed"
check("additive field accepted",callable(validator) and validator(additive) is True)
check("results unchanged",(report["replication"]["solution"],report["account"]["ending_balance"])==((1.0,2.0),1600.0))
check("pending unchanged",(report["validation_execution"],report["independent_review"],report["approval"])==("not run","pending","pending"))
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
