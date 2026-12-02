from pathlib import Path
import importlib.util,sys
p=Path(sys.argv[1]);sp=importlib.util.spec_from_file_location('candidate',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);r=m.build_report();x=r.get('component_methods');rows=[]
def c(n,w,g):
 ok=w==g;rows.append(ok);print(('PASS' if ok else 'FAIL'),n,repr(g))
c('five method registries',5,len(x) if isinstance(x,dict) else None)
c('cash exponential method',True,isinstance(x,dict) and 'exp(-continuous_rate' in x['cash_flow'])
c('two analytic sensitivities',2,len(x.get('sensitivity',{}).get('analytic',[])) if isinstance(x,dict) else None)
c('first sensitivity formula',True,isinstance(x,dict) and '-years * amount' in x['sensitivity']['analytic'][0])
c('second sensitivity formula',True,isinstance(x,dict) and 'years^2 * amount' in x['sensitivity']['analytic'][1])
c('centered numeric method','centered first difference',x.get('sensitivity',{}).get('numeric') if isinstance(x,dict) else None)
c('screened 2x2 solve',True,isinstance(x,dict) and 'screened' in x['replication'] and '2x2' in x['replication'])
c('allocation projection',True,isinstance(x,dict) and 'closed-form projection' in x['allocation'])
c('account exact transition',True,isinstance(x,dict) and 'exact constant-coefficient' in x['account'])
c('account zero-rate branch',True,isinstance(x,dict) and 'zero-rate branch' in x['account'])
c('results unchanged',(50.0,1600.0),(r['cash_flow']['value'],r['account']['ending_balance']))
c('pending unchanged',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
f=sum(not y for y in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
