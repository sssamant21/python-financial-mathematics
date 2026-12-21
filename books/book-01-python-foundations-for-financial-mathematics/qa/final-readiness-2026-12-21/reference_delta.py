"""Recheck current cited external URLs absent from the prior successful URL/anchor audit.
Usage: python reference_delta.py MANUSCRIPT_AUDIT_JSON HISTORICAL_URL_RESULTS OUTPUT_DIR CA_BUNDLE
Prior links remain historical evidence; record actual HTTP/anchor check status of new URLs.
"""
import collections,concurrent.futures,datetime,hashlib,json,pathlib,re,ssl,sys,threading,time,urllib.error,urllib.parse,urllib.request
from html.parser import HTMLParser
current=json.loads(pathlib.Path(sys.argv[1]).read_text());prior=json.loads(pathlib.Path(sys.argv[2]).read_text());out=pathlib.Path(sys.argv[3]);out.mkdir(exist_ok=False,parents=True)
all_urls={u for row in current['rows'] for u in row['external_refs']}
prior_ok={r['url'] for r in prior if r['availability']=='AVAILABLE' and r['anchor_status'] in ('FOUND','NOT_APPLICABLE')}
urls=sorted(all_urls-prior_ok);bases=sorted({urllib.parse.urldefrag(u)[0] for u in urls})
class Metadata(HTMLParser):
 def __init__(self):super().__init__();self.in_title=False;self.title=[];self.ids=set();self.h1=False;self.heading=[];self.canonical=[]
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='title':self.in_title=True
  if tag=='h1':self.h1=True
  for n in ('id','name'):
   if a.get(n):self.ids.add(a[n])
  if tag=='link' and 'canonical' in (a.get('rel') or '').split() and a.get('href'):self.canonical.append(a['href'])
 def handle_endtag(self,tag):
  if tag=='title':self.in_title=False
  if tag=='h1':self.h1=False
 def handle_data(self,data):
  if self.in_title:self.title.append(data)
  if self.h1:self.heading.append(data)
class Redirects(urllib.request.HTTPRedirectHandler):
 def __init__(self):self.chain=[]
 def redirect_request(self,req,fp,code,msg,headers,newurl):self.chain.append({'status':code,'from':req.full_url,'to':newurl});return super().redirect_request(req,fp,code,msg,headers,newurl)
hosts={urllib.parse.urlsplit(u).netloc:threading.Semaphore(2) for u in bases};context=ssl.create_default_context(cafile=sys.argv[4]);limit=2*1024*1024

def fetch(url):
 start=time.monotonic();redirect=Redirects();record={'url':url,'checked_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'method':'GET'}
 try:
  with hosts[urllib.parse.urlsplit(url).netloc]:
   opener=urllib.request.build_opener(urllib.request.HTTPSHandler(context=context),redirect)
   req=urllib.request.Request(url,headers={'User-Agent':'Book1ReferenceAudit/1.0 (educational documentation availability audit)','Accept':'text/html,application/pdf,text/plain;q=0.8,*/*;q=0.1'})
   try:response=opener.open(req,timeout=10)
   except urllib.error.HTTPError as e:response=e
   with response:
    body=response.read(limit+1);truncated=len(body)>limit;body=body[:limit];status=response.code;record.update(http_status=status,final_url=response.geturl(),content_type=response.headers.get('Content-Type',''),body_truncated=truncated,body_bytes=len(body),body_sha256=hashlib.sha256(body).hexdigest(),redirects=redirect.chain)
    if 200<=status<300:
     record['availability']='AVAILABLE'
     if 'html' in record['content_type']:
      charset=response.headers.get_content_charset() or 'utf-8';text=body.decode(charset,errors='replace');parser=Metadata();parser.feed(text);record.update(title=' '.join(''.join(parser.title).split()),h1=' '.join(''.join(parser.heading).split()),canonical_urls=parser.canonical,anchor_ids=sorted(parser.ids))
      if re.search(r'\b(?:404|page not found|not found|access denied|just a moment)\b',record['title'],re.I):record['availability']='SOFT_ERROR_REVIEW'
    elif status in (401,403,429):record['availability']='ACCESS_RESTRICTED'
    elif status in (404,410):record['availability']='MISSING_CANDIDATE'
    else:record['availability']='HTTP_ERROR_REVIEW'
 except Exception as e:record.update(availability='NETWORK_INCONCLUSIVE',error=type(e).__name__+': '+str(e))
 record['elapsed_seconds']=round(time.monotonic()-start,3);return record

byhost=collections.defaultdict(collections.deque)
for u in bases:byhost[urllib.parse.urlsplit(u).netloc].append(u)
ordered=[]
while any(byhost.values()):
 for values in byhost.values():
  if values:ordered.append(values.popleft())
results=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
 for future in concurrent.futures.as_completed({pool.submit(fetch,u):u for u in ordered}):
  r=future.result();results.append(r);print(r['availability'],r.get('http_status'),r['url'],flush=True)
  (out/'requests.json').write_text(json.dumps(sorted(results,key=lambda x:x['url']),indent=2)+'\n')
byurl={r['url']:r for r in results};links=[]
for url in urls:
 base,fragment=urllib.parse.urldefrag(url);fragment=urllib.parse.unquote(fragment);r=byurl[base];status=r['availability'];anchor='NOT_APPLICABLE'
 if fragment:
  if status!='AVAILABLE':anchor='NOT_CHECKED_UNAVAILABLE'
  elif r.get('body_truncated'):anchor='NOT_CHECKED_TRUNCATED'
  elif 'html' not in r.get('content_type',''):anchor='NON_HTML_REVIEW'
  else:anchor='FOUND' if fragment in r.get('anchor_ids',[]) else 'MISSING_REVIEW'
 links.append(dict(url=url,availability=status,http_status=r.get('http_status'),final_url=r.get('final_url'),title=r.get('title'),fragment=fragment,anchor_status=anchor))
summary=dict(current_distinct_urls=len(all_urls),prior_successful_overlap=len(all_urls&prior_ok),delta_urls=len(urls),delta_request_urls=len(bases),availability=dict(collections.Counter(r['availability'] for r in results)),fragment_results=dict(collections.Counter(r['anchor_status'] for r in links)))
(out/'url-results.json').write_text(json.dumps(links,indent=2)+'\n');(out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2),flush=True)
