"""Compare literal sequences in code and tables with cited public HTML. Store no publisher text."""
from pathlib import Path
import re,csv,sys,hashlib,urllib.request,threading,time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit
from lxml import html
q=Path(__file__).resolve().parent
def windows(doc,kind):
    for e in doc.xpath('//'+kind):
        if kind=='pre':
            items=[re.sub(r'^\s*(>>>|\.\.\.)\s?', '',s).strip() for s in e.text_content().splitlines()]
            size=5
        else:
            items=[' '.join(c.text_content().lower().split()) for c in e.xpath('.//td|.//th')]
            size=10
        items=[s for s in items if s]
        for i in range(len(items)-size+1):
            yield tuple(items[i:i+size])
indexes={'pre':defaultdict(set),'table':defaultdict(set)}
for p in sorted(Path(sys.argv[1]).rglob('*.html')):
    doc=html.parse(str(p))
    for k,ix in indexes.items():
        for w in windows(doc,k):ix[w].add(p.name)
pages=sorted({r['page'] for r in csv.DictReader((q/'citation_register.csv').open()) if r['response_sha256'] and not r['page'].lower().endswith('.pdf')},key=lambda u:hashlib.sha256(u.encode()).hexdigest())
locks={urlsplit(u).netloc:threading.Semaphore(4) for u in pages}
def run(url):
    row=dict(url=url,sha256='',status='',pre=0,table=0,pre_hits=0,table_hits=0,paths='')
    try:
        with locks[urlsplit(url).netloc]:
            time.sleep(.15)
            with urllib.request.urlopen(url,timeout=12) as r:raw=r.read(12000001)
        if len(raw)>12000000 or raw.startswith(b'%PDF'):raise ValueError()
        row['sha256']=hashlib.sha256(raw).hexdigest()
        doc=html.fromstring(raw)
        paths=set()
        for k,ix in indexes.items():
            sample=set(windows(doc,k))
            hits=sample.intersection(ix)
            row[k]=len(sample)
            row[k+'_hits']=len(hits)
            for w in hits:paths.update(ix[w])
        row['paths']=' '.join(sorted(paths))
        row['status']='screened' if row['pre']+row['table'] else 'no comparable window'
    except Exception as exc:row['status']=type(exc).__name__
    return row
prior={}
if len(sys.argv)>2:
    prior={r['url']:r for r in csv.DictReader(Path(sys.argv[2]).open()) if r['sha256']}
def retry(u):
    return prior[u] if u in prior else run(u)
with ThreadPoolExecutor(14) as pool,(q/'reuse_screen.csv').open('w',newline='') as stream:
    for i,r in enumerate(pool.map(retry,pages)):
        if i==0:
            writer=csv.DictWriter(stream,list(r),lineterminator='\n')
            writer.writeheader()
        writer.writerow(r)
        stream.flush()
