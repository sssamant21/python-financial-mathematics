from pathlib import Path
import importlib.util,sys
p=Path(sys.argv[1]);sp=importlib.util.spec_from_file_location('candidate',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);r=m.build_report();q=r.get('diagnostic_policy');rows=[]
def c(n,w,g):
 ok=w==g;rows.append(ok);print(('PASS' if ok else 'FAIL'),n,repr(g))
c('four component policies',4,len(q) if isinstance(q,dict) else None)
c('sensitivity method','centered first derivative',q.get('sensitivity',{}).get('method') if isinstance(q,dict) else None)
c('sensitivity step',1e-5,q.get('sensitivity',{}).get('step') if isinstance(q,dict) else None)
c('sensitivity has no acceptance gate',None,q.get('sensitivity',{}).get('acceptance_gate') if isinstance(q,dict) else 'missing')
c('replication threshold',1e-12,q.get('replication',{}).get('screening_threshold') if isinstance(q,dict) else None)
c('allocation tolerance',1e-12,q.get('allocation',{}).get('feasibility_tolerance') if isinstance(q,dict) else None)
c('allocation residual identities',['equality_residual','long_only_violation'],q.get('allocation',{}).get('residuals') if isinstance(q,dict) else None)
c('account has no acceptance gate',None,q.get('account',{}).get('acceptance_gate') if isinstance(q,dict) else 'missing')
c('numeric result unchanged',(50.0,1600.0),(r['cash_flow']['value'],r['account']['ending_balance']))
c('pending unchanged',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
f=sum(not x for x in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
