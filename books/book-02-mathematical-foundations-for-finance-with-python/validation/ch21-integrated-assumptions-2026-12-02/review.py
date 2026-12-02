from pathlib import Path
import importlib.util,sys
p=Path(sys.argv[1]);sp=importlib.util.spec_from_file_location('candidate',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);r=m.build_report();a=r.get('component_assumptions');rows=[]
def c(n,w,g):
 ok=w==g;rows.append(ok);print(('PASS' if ok else 'FAIL'),n,repr(g))
c('five assumption registries',5,len(a) if isinstance(a,dict) else None)
c('two cash assumptions',2,len(a.get('cash_flow',[])) if isinstance(a,dict) else None)
c('cash convention present',True,isinstance(a,dict) and 'continuous annual rate' in a['cash_flow'][1])
c('sensitivity locality',True,isinstance(a,dict) and 'local centered difference' in a['sensitivity'][1])
c('two-state replication',True,isinstance(a,dict) and 'two-state' in a['replication'][0])
c('nonsingular screen',True,isinstance(a,dict) and 'nonsingular' in a['replication'][1])
c('specific allocation objective',True,isinstance(a,dict) and 'specific two-weight' in a['allocation'][0])
c('long-only budget',True,isinstance(a,dict) and 'long-only' in a['allocation'][1])
c('constant account coefficients',True,isinstance(a,dict) and 'constant rate and flow' in a['account'][0])
c('no account jumps',True,isinstance(a,dict) and 'no intervening jumps' in a['account'][1])
c('results unchanged',(50.0,1600.0),(r['cash_flow']['value'],r['account']['ending_balance']))
c('pending unchanged',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
f=sum(not x for x in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
