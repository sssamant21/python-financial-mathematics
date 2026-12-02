from pathlib import Path
import importlib.util,json,math,sys
source=Path(sys.argv[1])
spec=importlib.util.spec_from_file_location('candidate',source); m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
rows=[]
def check(name,want,got):
    ok=want==got; rows.append((name,ok,want,got)); print(('PASS' if ok else 'FAIL'),name,repr(got)); return ok
r=m.scenario_report(100,0,-60,2)
check('independent zero-rate ending balance',-20.0,r['ending_balance'])
check('converted inputs',{'initial':100.0,'rate':0.0,'flow':-60.0,'years':2.0},r['inputs'])
check('model version','section-21.7-v1',r.get('model_version'))
limits=r.get('numerical_limitations')
check('three numerical limitations',3,len(limits) if isinstance(limits,list) else None)
check('binary64 representation disclosed',True,isinstance(limits,list) and 'binary64' in limits[0])
check('signed-zero/nonfinite policy disclosed',True,isinstance(limits,list) and 'signed zero' in limits[1] and 'nonfinite' in limits[1])
check('constant-coefficient scope disclosed',True,isinstance(limits,list) and 'constant coefficients only' in limits[2])
check('JSON serializable',True,json.loads(json.dumps(r))==r)
check('pending evidence retained',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
failed=sum(not x[1] for x in rows);print('SUMMARY',len(rows)-failed,'pass',failed,'fail');sys.exit(bool(failed))
