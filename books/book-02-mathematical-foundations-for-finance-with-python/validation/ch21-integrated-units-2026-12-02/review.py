from pathlib import Path
import importlib.util,sys
p=Path(sys.argv[1]);sp=importlib.util.spec_from_file_location('candidate',p);m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);r=m.build_report();u=r.get('component_units');rows=[]
def c(n,w,g):
 ok=w==g;rows.append(ok);print(('PASS' if ok else 'FAIL'),n,repr(g))
c('five unit registries',5,len(u) if isinstance(u,dict) else None)
c('cash output','currency',u.get('cash_flow',{}).get('value') if isinstance(u,dict) else None)
c('cash rate','per year',u.get('cash_flow',{}).get('rate') if isinstance(u,dict) else None)
c('second sensitivity','currency per squared decimal-rate unit',u.get('sensitivity',{}).get('second') if isinstance(u,dict) else None)
c('replication matrix','state payoff units per position unit',u.get('replication',{}).get('matrix') if isinstance(u,dict) else None)
c('replication solution','position units',u.get('replication',{}).get('solution') if isinstance(u,dict) else None)
c('replication residual','state payoff units',u.get('replication',{}).get('residual') if isinstance(u,dict) else None)
c('allocation weights','dimensionless',u.get('allocation',{}).get('weights') if isinstance(u,dict) else None)
c('allocation objective','squared dimensionless target distance',u.get('allocation',{}).get('objective') if isinstance(u,dict) else None)
c('account flow','currency per year',u.get('account',{}).get('flow') if isinstance(u,dict) else None)
c('results unchanged',(50.0,1600.0),(r['cash_flow']['value'],r['account']['ending_balance']))
c('pending unchanged',('not run','pending','pending'),(r['validation_execution'],r['independent_review'],r['approval']))
f=sum(not x for x in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
