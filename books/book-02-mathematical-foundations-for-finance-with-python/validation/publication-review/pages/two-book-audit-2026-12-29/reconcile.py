"""Run python reconcile.py PATH_TO_DEPLOYED_TREE with Python 3.10+ and lxml."""
from pathlib import Path
from urllib.parse import urlsplit, unquote, quote
import csv, json, hashlib, sys, subprocess
from lxml import html
if not __debug__:raise RuntimeError("Use Python without -O")
here=Path(__file__).resolve().parent
site=Path(sys.argv[1]).resolve()
subprocess.run([sys.executable,here/'verify.py',site],check=True)
base='https://sssamant21.github.io/python-financial-mathematics/'
def records(name):
 with (here/name).open(encoding='utf-8',newline='') as f:return list(csv.DictReader(f))
assets=records('assets.csv')
expected={base+quote(p.relative_to(site).as_posix()):p for p in site.rglob('*') if p.suffix in ['.json','.py'] and '.git' not in p.parts}
assert len(assets)==len(expected)==872 and set(expected)=={r['url'] for r in assets}
for r in assets:
 data=expected[r['url']].read_bytes()
 assert r['http']=='200' and r['matched']=='True' and len(data)==int(r['bytes'])
 assert r['expected_sha256']==r['received_sha256']==hashlib.sha256(data).hexdigest()
files={p.relative_to(site).as_posix() for p in site.rglob('*.html')}
layouts=list(map(json.loads,(here/'layout.jsonl').read_text().splitlines()))
assert len(layouts)==1204 and {(x['file'],x['width']) for x in layouts}=={(p,w) for p in files for w in (320,1280)}
assert all(not x['errors'] and not x['issues'] for x in layouts)
external=records('destinations.csv')
urls=[]
for f in files:
 t=html.parse(str(site/f))
 urls.extend(u for u in t.xpath('//@href|//@src') if urlsplit(u).netloc)
from collections import Counter
assert len(external)==1265 and Counter(urls)=={r['url']:int(r['uses']) for r in external}
print('872 downloads, 1204 layout observations and 1265 external destinations reconciled')
