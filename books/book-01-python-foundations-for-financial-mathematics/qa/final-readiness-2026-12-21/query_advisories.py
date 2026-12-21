"""Read public GitHub advisory API for exact local installed package versions.
No credentials; no installation, no exploitation, no scan of learner machines.
Usage: python query_advisories.py dependency_inventory.json NEW_OUTPUT_DIR [CA_BUNDLE]
"""
import json, subprocess, sys, urllib.parse, urllib.request, ssl
from pathlib import Path
inventory=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=False,parents=True)
ssl_context=ssl.create_default_context(cafile=sys.argv[3] if len(sys.argv)>3 else None)
versions={name:d['version'] for name,d in inventory['installed_closure'].items() if d['installed']}
query=','.join(f'{n}@{v}' for n,v in sorted(versions.items()));records=[]
for label,kind,affects in [('reviewed','reviewed',query),('unreviewed','unreviewed',query),('malware','malware',query),('positive-control','reviewed','setuptools@84.0.0')]:
    url='https://api.github.com/advisories?'+urllib.parse.urlencode(dict(ecosystem='pip',type=kind,affects=affects,per_page=100,is_withdrawn='false'))
    seen=set();count=0;pages=[]
    while url:
        if url in seen or len(seen)>=20:raise RuntimeError('invalid or excessive pagination')
        seen.add(url);parsed=urllib.parse.urlsplit(url)
        if (parsed.scheme,parsed.netloc,parsed.path)!=('https','api.github.com','/advisories'):raise RuntimeError('unexpected pagination URL')
        # No token, authentication or local financial data sent. Respect server pagination.
        with urllib.request.urlopen(urllib.request.Request(url,headers={'Accept':'application/vnd.github+json','User-Agent':'Book-1-release-QA'}),context=ssl_context,timeout=20) as response:
            data=json.load(response);status=response.status;headers={k:response.headers.get(k) for k in ('Date','Content-Type','Link')}
        if status!=200 or not isinstance(data,list):raise RuntimeError(f'Unexpected response {status}')
        file=f'{label}-{len(pages)+1}.json';(out/file).write_text(json.dumps(data,indent=2)+'\n');count+=len(data)
        pages.append(dict(url=url,status=status,headers=headers,file=file,advisory_ids=[x.get('ghsa_id') for x in data]))
        url=None
        for link in (headers['Link'] or '').split(','):
            if 'rel="next"' in link:url=link.split('<',1)[1].split('>',1)[0]
    records.append(dict(label=label,type=kind,affects=affects,count=count,pages=pages));print(label,count,flush=True)
(out/'summary.json').write_text(json.dumps(dict(versions=versions,queries=records),indent=2)+'\n')
control=next(r for r in records if r['label']=='positive-control');assert any('GHSA-xmj3-9gf7-h52w' in p['advisory_ids'] for p in control['pages']),'expected dated setuptools advisory absent; do not interpret empty result as clean'
