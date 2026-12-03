from pathlib import Path
from copy import deepcopy
import importlib.util,sys
p=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location("candidate",p);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);report=module.build_report();policy=report.get("cross_field_policy");validator=getattr(module,"validate_component_semantics",None);rows=[]
def check(name,value):ok=bool(value);rows.append(ok);print("PASS" if ok else "FAIL",name,repr(value))
def rejects(component,path,value):
    if not callable(validator):return False
    changed=deepcopy(report);target=changed[component]
    fields=path.split(".")
    for field in fields[:-1]:target=target[field]
    target[fields[-1]]=value
    try:validator(changed)
    except Exception as exc:return isinstance(exc,ValueError) and component in str(exc)
    return False
check("five semantic components",isinstance(policy,dict) and policy.get("components")==["cash_flow","sensitivity","replication","allocation","account"])
check("represented-input oracle basis",isinstance(policy,dict) and policy.get("oracle_basis")=="recompute from recorded represented inputs")
check("current semantics valid",callable(validator) and validator(report) is True)
check("cash-flow mismatch rejected",rejects("cash_flow","value",51.0))
check("analytic sensitivity mismatch rejected",rejects("sensitivity","first_second",[-199.0,400.0]))
check("diagnostic identity mismatch rejected",rejects("sensitivity","finite_difference.signed_error",0.0))
check("replication residual mismatch rejected",rejects("replication","residual",[1.0,0.0]))
check("determinant mismatch rejected",rejects("replication","normalized_determinant",0.5))
check("allocation weight mismatch rejected",rejects("allocation","weights",[0.8,0.3]))
check("allocation objective mismatch rejected",rejects("allocation","objective",0.01))
check("account transition mismatch rejected",rejects("account","ending_balance",1599.0))
check("results unchanged",(report["cash_flow"]["value"],report["account"]["ending_balance"])==(50.0,1600.0))
check("pending unchanged",(report["validation_execution"],report["independent_review"],report["approval"])==("not run","pending","pending"))
failures=sum(not x for x in rows);print("SUMMARY",len(rows)-failures,"pass",failures,"fail");raise SystemExit(bool(failures))
