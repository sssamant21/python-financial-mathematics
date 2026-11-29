from pathlib import Path
import hashlib,json,re,subprocess
qa=Path(__file__).resolve().parents[1];book=qa.parent;root=book.parents[1]
prior=json.loads((qa/'v10-remaining-scope-2026-11-28/results.json').read_text())
mapping={
'6.13':'ch06-rng','6.17':'ch06-companion','13.08':'ch13-mean-assumptions','13.11':'ch13-volatility-assumptions','13.13':'ch13-risk-adjusted-assumptions','13.14':'ch13-analyzer-assumptions','13.15':'ch13-applied-assumptions',
'16.04':'ch16-expectation-assumptions','16.05':'ch16-covariance-assumptions','16.06':'ch16-variance-assumptions','16.07':'ch16-volatility-assumptions','16.08':'ch16-diversification-assumptions','16.09':'ch16-two-asset-assumptions','16.10':'ch16-multi-asset-assumptions','16.11':'ch16-correlation-assumptions','16.12':'ch16-efficiency-assumptions','16.15':'ch16-engine-assumptions','16.16':'ch16-applied-assumptions',
'17.06':'ch17-constrained-assumptions','17.07':'ch17-portfolio-assumptions','17.08':'ch17-integration-assumptions','21.14':'ch21-visualization-assumptions','21.18':'ch21-transition-assumptions'}
for k in ['21.11','21.12','21.13']:mapping[k]='ch21-visualization-assumptions'
rows=[]
for x in prior['manual_queue']:
 p=root/x['path'];section=p.name.split('-')[0]
 current=hashlib.sha256(p.read_bytes()).hexdigest()
 assert current==x['sha256'],(section,current,x['sha256'])
 evidence=qa/('v10-'+mapping[section]+'-2026-11-28')/'README.md'
 assert evidence.is_file() and evidence.stat().st_size>0
 rows.append({'section':section,'source':x['path'],'source_sha256':current,'evidence':str(evidence.relative_to(qa)),'evidence_sha256':hashlib.sha256(evidence.read_bytes()).hexdigest(),'disposition':'prior installed evidence reconciled' if section in ['21.11','21.12','21.13'] else 'selected scoped assumption evidence recorded'})
assert len(rows)==26 and len(set(x['section'] for x in rows))==26 and set(mapping)=={x['section'] for x in rows}
# Compare all original 330 source identities, not merely the heuristic subset.
source=prior['sections'];assert len(source)==330
pin='232e9027701a13e537da671e16f44ea8edc76a73'
paths=subprocess.check_output(['git','-C',str(root),'ls-tree','-r','--name-only',pin,str(book.relative_to(root))],text=True).splitlines()
sections=[x for x in paths if re.search(r'/chapter-\d\d/\d{1,2}\.\d\d-[^/]+\.md$',x) and not x.endswith('-solutions-and-reference-implementations.md')]
companions=[x for x in paths if x.endswith('-solutions-and-reference-implementations.md') and '/chapter-' in x]
assert len(sections)==322 and len(companions)==8
assert set(sections+companions)=={x['path'] for x in source}
for x in source:
 p=root/x['path'];assert hashlib.sha256(p.read_bytes()).hexdigest()==x['sha256'],x['path']
result={'current_source_pin':pin,'prior_pin':prior['pin'],'manual_candidates':rows,'source_identities_verified':len(source),'selected_candidates_dispositioned':len(rows),'limits':'Static identity and evidence disposition only; not executable passes, no completeness inference from marker absence. Broader V10/F28/F32/F209/F165/F185 open.'}
(Path(__file__).parent/'disposition.json').write_text(json.dumps(result,indent=2)+'\n')
print('330 source identities verified, 26 selected candidate dispositions recorded')
