from pathlib import Path
import importlib.util,sys
p=Path(sys.argv[1]);sp=importlib.util.spec_from_file_location('candidate',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);r=m.build_report();x=r.get('component_exclusions');rows=[]
def c(n,w,g):
 ok=w==g;rows.append(ok);print(('PASS' if ok else 'FAIL'),n,repr(g))
c('five exclusion registries',5,len(x) if isinstance(x,dict) else None)
c('cash currency conversion',True,isinstance(x,dict) and 'currency conversion' in x['cash_flow'])
c('cash dated convention',True,isinstance(x,dict) and any('day-count' in z for z in x['cash_flow']))
c('sensitivity second diagnostic',True,isinstance(x,dict) and any('second-derivative' in z for z in x['sensitivity']))
c('sensitivity no global guarantee',True,isinstance(x,dict) and any('global' in z for z in x['sensitivity']))
c('replication no general rank',True,isinstance(x,dict) and 'general-rank solver' in x['replication'])
c('replication no condition number',True,isinstance(x,dict) and any('condition-number' in z for z in x['replication']))
c('allocation no generic objective',True,isinstance(x,dict) and 'generic objective callback' in x['allocation'])
c('allocation no suitability',True,isinstance(x,dict) and any('suitability' in z for z in x['allocation']))
c('account no events',True,isinstance(x,dict) and any('jumps' in z for z in x['account']))
c('results unchanged',(50.0,1600.0),(r['cash_flow']['value'],r['account']['ending_balance']))
c('pending unchanged',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
f=sum(not y for y in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
