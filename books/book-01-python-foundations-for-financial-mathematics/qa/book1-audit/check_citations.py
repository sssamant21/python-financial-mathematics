"""Check the public HTTP references of a trusted offline Book 1 proof. Use a fresh output directory."""
import concurrent.futures as cf, hashlib, json, sys, threading, time
from pathlib import Path
from urllib.parse import unquote, urldefrag, urlparse
import urllib.request
from lxml import html

root,out=map(Path,sys.argv[1:3])
out.mkdir(exist_ok=True)
urls={}
for f in sorted(root.rglob('*.html')):
    for a in html.parse(str(f)).xpath('//a[@href]'):
        u=a.get('href')
        if u.startswith(('https://','http://')) and 'github.com/sssamant21/' not in u:
            page,frag=urldefrag(u)
            urls.setdefault(page,set()).add(unquote(frag))
locks={urlparse(p).hostname:threading.BoundedSemaphore(4) for p in urls}
def fetch(page):
    path=out/(hashlib.sha256(page.encode()).hexdigest()+'.json')
    if path.exists():return
    with locks[urlparse(page).hostname]:
        result={'page':page,'status':0,'title':'','final':page,'missing':[]}
        try:
            with urllib.request.urlopen(page,timeout=15) as r:
                result.update(status=r.status,final=r.url)

                data=b''
                while part:=r.read(65536):
                    data+=part
                    if len(data)>12000000:raise ValueError('oversize')
                if data.startswith(b'%PDF'):
                    result['title']='PDF'
                else:
                    doc=html.fromstring(data)
                    result['title']=' '.join(doc.xpath('string(//title)').split())[:180]
                    anchors=set(doc.xpath('//@id|//a/@name'))
                    result['missing']=sorted(s for s in urls[page] if s and s not in anchors)
                result['sha256']=hashlib.sha256(data).hexdigest()
        except Exception as exc:
            result['error']=type(exc).__name__;result['status']=getattr(exc,'code',result['status'])
        path.write_text(json.dumps(result))
        time.sleep(.12)
with cf.ThreadPoolExecutor(16) as pool:
    list(pool.map(fetch,sorted(urls,key=lambda p:hashlib.sha256(p.encode()).hexdigest())))
print(len(urls))
