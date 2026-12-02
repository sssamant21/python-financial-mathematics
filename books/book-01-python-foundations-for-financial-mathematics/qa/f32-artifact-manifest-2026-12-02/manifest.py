from pathlib import Path
import hashlib,json,sys
here=Path(__file__).resolve().parent
roles={'baseline.log':'initial_failure','corrected.log':'corrected_rerun','repeat.log':'repeat_rerun','review.py':'runnable_checker'}
items=[]
for name,role in roles.items():
 data=(here/name).read_bytes();items.append({'path':name,'role':role,'sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data)})
manifest={'source_revision':'836da75b94d3a1ec710fef4ea8d3076ab4c4e1c3','correction_link':{'initial':'f32-linkage-baseline-2026-12-02','corrected':'f32-linkage-corrected-2026-12-02'},'artifacts':items,'independent_review':'pending','approval':'pending'}
if '--write' in sys.argv:(here/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
recorded=json.loads((here/'manifest.json').read_text()) if (here/'manifest.json').exists() else manifest
rows=[]
def c(n,v):rows.append(v);print(('PASS' if v else 'FAIL'),n)
c('full revision',len(recorded['source_revision'])==40);c('four artifacts',len(recorded['artifacts'])==4);c('roles complete',{x['role'] for x in recorded['artifacts']}==set(roles.values()));c('paths complete',{x['path'] for x in recorded['artifacts']}==set(roles));c('hashes full',all(len(x['sha256'])==64 for x in recorded['artifacts']));c('hashes match',all(hashlib.sha256((here/x['path']).read_bytes()).hexdigest()==x['sha256'] for x in recorded['artifacts']));c('sizes match',all((here/x['path']).stat().st_size==x['bytes'] for x in recorded['artifacts']));c('run ids distinct',recorded['correction_link']['initial']!=recorded['correction_link']['corrected']);c('review pending',recorded['independent_review']=='pending');c('approval pending',recorded['approval']=='pending');f=sum(not x for x in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
