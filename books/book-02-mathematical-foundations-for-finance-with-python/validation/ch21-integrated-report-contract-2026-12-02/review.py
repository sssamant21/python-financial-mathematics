from pathlib import Path
import importlib.util,json,sys
source=Path(sys.argv[1]);spec=importlib.util.spec_from_file_location('candidate21_09',source);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);r=m.build_report();rows=[]
def check(n,w,g):
 ok=w==g;rows.append(ok);print(('PASS' if ok else 'FAIL'),n,repr(g))
check('schema version','section-21.9-v1',r.get('report_schema_version'))
conv=r.get('component_conventions')
check('five component conventions',5,len(conv) if isinstance(conv,dict) else None)
check('continuous cash convention','continuous annual rate',conv.get('cash_flow_rate') if isinstance(conv,dict) else None)
check('external evidence policy',True,'external revision-linked' in r.get('evidence_provenance','') and 'not embedded self-attestation' in r.get('evidence_provenance',''))
check('six report limitations',6,len(r['limitations']))
check('binary64 limitation',True,any('binary64' in x for x in r['limitations']))
check('one-step finite difference limitation',True,any('one step only' in x for x in r['limitations']))
check('independent cash result',50.0,r['cash_flow']['value'])
check('independent account result',1600.0,r['account']['ending_balance'])
check('pending states',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
check('finite JSON serialization',True,isinstance(json.loads(json.dumps(r,allow_nan=False)),dict))
f=sum(not x for x in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
