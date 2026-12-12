"""Supplemental replay gate: bind exact bytes and decision time before linking."""
import hashlib,json,runpy
from pathlib import Path
ctx=runpy.run_path(str(Path(__file__).with_name('interval_link.py')))
run=ctx['ctx']['project']['run_pipeline']
cutoff='2026-01-10T22:00:00Z'
def chain(bundles):
    pairs=[]
    for raw,out,m in bundles:
        for key,payload in [('input',raw),('output',out)]:
            if hashlib.sha256(payload).hexdigest()!=m[key+'_sha256']:
                raise ValueError(key+' digest mismatch')
        if run(raw,cutoff)!=(out,m):
            raise ValueError('replay mismatch')
        pairs.append(json.loads(raw))
    return ctx['link'](pairs)
bundles=[]
for pair in (ctx['first'],ctx['second']):
    raw=json.dumps(pair,indent=2).encode()
    bundles.append((raw,*run(raw,cutoff)))
assert chain(bundles)==ctx['ctx']['linked']
raw,out,m=bundles[1]
for bad,reason in [((raw+b' ',out,m),'input digest mismatch'),
                   ((raw,out+b' ',m),'output digest mismatch'),
                   ((raw,out,bundles[0][2]),'input digest mismatch'),
                   ((raw,*run(raw,'2026-01-09T22:00:00Z')),'replay mismatch')]:
    try: chain([bundles[0],bad])
    except ValueError as exc: assert str(exc)==reason
    else: raise AssertionError(reason)
print('Two original intervals replayed; four mismatched bundles rejected')
