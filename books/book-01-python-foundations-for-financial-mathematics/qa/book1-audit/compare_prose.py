"""Narrow exact sequence screen. Store counts, never publisher text. Use the trusted citation register."""
import subprocess, csv, hashlib, re, sys, time, urllib.request, threading
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit
from lxml import html

q=Path(__file__).parent
root=Path(sys.argv[1])
def phrases(doc):
    for el in doc.xpath('//pre|//code|//script|//style|//nav|//footer|//math|//header'):
        el.drop_tree()
    for el in doc.xpath('//p|//li|//blockquote'):
        words=re.findall(r"[a-z0-9]+",el.text_content().lower())
        for i in range(len(words)-14):
            yield ' '.join(words[i:i+15])

index=defaultdict(set)
for f in sorted(root.rglob('*.html')):
    for gram in phrases(html.parse(str(f))):index[gram].add(str(f.relative_to(root)))
pages={r['page']:r['response_sha256'] for r in csv.DictReader((q/'citation_register.csv').open()) if r['response_sha256']}
locks={urlsplit(u).netloc:threading.Semaphore(4) for u in pages}
def screen(u):
    result=dict(page=u,sha256='',same_response='',source_windows=0,shared_windows=0,documents='',status='pending')
    try:
        with locks[urlsplit(u).netloc]:
            time.sleep(.15)
            with urllib.request.urlopen(u,timeout=12) as resp:
                data=resp.read(12000001)
        if len(data)>12000000:raise ValueError()
        result['sha256']=hashlib.sha256(data).hexdigest()
        result['same_response']=result['sha256']==pages[u]
        if data.startswith(b'%PDF'):
            raw=subprocess.run(['pdftotext','-','-'],input=data,check=True,timeout=25,capture_output=True).stdout.decode()
            words=re.findall(r"[a-z0-9]+",raw.lower())
            grams={' '.join(words[i:i+15]) for i in range(len(words)-14)}
        else:
            grams=set(phrases(html.fromstring(data)))
        shared=grams.intersection(index)
        result.update(source_windows=len(grams),shared_windows=len(shared),
                      documents=' '.join(sorted({s for g in shared for s in index[g]})),
                      status='screened' if grams else 'no qualifying text')
    except Exception as e:
        result['status']=type(e).__name__
    return result
cache={}
if len(sys.argv)>2:
    cache={r['page']:r for r in csv.DictReader(Path(sys.argv[2]).open()) if r['status']=='screened'}
def process(u):
    return cache[u] if u in cache else screen(u)
with ThreadPoolExecutor(16) as pool, (q/'prose_screen.csv').open('w',newline='') as stream:
    writer=None
    for r in pool.map(process,sorted(pages,key=lambda x:hashlib.sha256(x.encode()).hexdigest())):
        if writer is None:
            writer=csv.DictWriter(stream,list(r),lineterminator='\n')
            writer.writeheader()
        writer.writerow(r)
        stream.flush()
