"""Pinned whole-book static markup, navigation and source compilation inventory.
Usage: python audit.py REPO REV OUTPUT_JSON. No network fetch or execution of code fences.
"""
import ast, collections, concurrent.futures, hashlib, json, os, posixpath, re, subprocess, sys
from pathlib import Path
from urllib.parse import urlsplit, unquote
from lxml import html
repo=Path(sys.argv[1]).resolve(); revision=sys.argv[2]; output=Path(sys.argv[3]); book='books/book-01-python-foundations-for-financial-mathematics'; root=repo/book
assert subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()==revision
entries={line.split('\t',1)[1]:line.split()[2] for line in subprocess.check_output(['git','-C',str(repo),'ls-tree','-r',revision],text=True).splitlines()}
paths=sorted(p for p in entries if p.startswith(book+'/') and not p.startswith(book+'/qa/') and p.endswith('.md'))
assert paths

def pinned(path):
 p=repo/path; data=p.read_bytes(); actual=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest(); assert actual==entries[path],path; return data.decode()
def render(text):
 proc=subprocess.run(['pandoc','-f','gfm','-t','html5','--no-highlight','--mathjax','--wrap=none'],input=text,text=True,capture_output=True,check=True,timeout=40)
 return html.fragment_fromstring(proc.stdout,create_parent='main'),proc.stderr
fences=re.compile(r'(?ms)^(`{3,}|~{3,})python[^\n]*\n(.*?)^\1[ \t]*$')
secret=re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----|AKIA[0-9A-Z]{16}|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|https?://[^\s/]+:[^\s/@]+@')

def one(path):
 s=pinned(path); dom,stderr=render(s); headings=dom.xpath('.//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6]'); ids=[n.get('id') for n in dom.xpath('.//*[@id]')]; findings=[]; stats=collections.Counter(headings=len(headings),ids=len(ids)); refs=[]; links=[]; syntax=[]
 if sum(h.tag=='h1' for h in headings)!=1:
  if path==book+'/MASTER-TOC.md' and sum(h.tag=='h1' for h in headings)==23: stats['locked_toc_h1_exception']+=1
  else:findings.append(['H1 count',sum(h.tag=='h1' for h in headings)])
 for a,b in zip(headings,headings[1:]):
  if int(b.tag[1])>int(a.tag[1])+1:findings.append(['heading jump',a.text_content(),b.text_content()])
 if len(ids)!=len(set(ids)):findings.append(['duplicate IDs'])
 if dom.xpath('.//script|.//iframe|.//object|.//embed|.//*[@onclick or @onerror or @onload]'):findings.append(['active markup'])
 for img in dom.xpath('.//img'):
  stats['images']+=1
  if not img.get('alt','').strip():findings.append(['image missing alt'])
 for table in dom.xpath('.//table'):
  stats['tables']+=1
  if not table.xpath('./thead//th'):findings.append(['table missing header'])
  widths=[len(tr.xpath('./th|./td')) for tr in table.xpath('.//tr')]
  if widths and len(set(widths))!=1:findings.append(['irregular rendered table',widths])
 if secret.search(s):findings.append(['credential-shaped candidate (value suppressed)'])
 if stderr.strip():findings.append(['renderer diagnostic',stderr.strip()])
 for a in dom.xpath('.//a[@href]|.//img[@src]'):
  href=a.get('href') or a.get('src'); stats['links']+=1; u=urlsplit(href)
  if u.scheme or u.netloc:
   stats['external_links']+=1
   if u.scheme not in ('http','https','mailto',''):findings.append(['unexpected link scheme',u.scheme]);continue
   if u.scheme in ('http','https'):refs.append(href)
   continue
  stats['local_links']+=1
  target=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(u.path))) if u.path else path
  if target.startswith('/') or target.startswith('../'):findings.append(['outside repository/path absolute',href]);continue
  if target not in entries:
   if target+'/README.md' in entries:target+='/README.md'
   elif not any(k.startswith(target+'/') for k in entries):findings.append(['missing link target',href]);continue
   elif u.fragment:findings.append(['directory anchor unsupported',href]);continue
  links.append([href,target,unquote(u.fragment)])
 for m in fences.finditer(s):
  stats['python_fences']+=1
  try:compile(m[2],path,'exec');stats['compiled']+=1
  except SyntaxError as exc:
   sha=hashlib.sha256(m[2].encode()).hexdigest()
   expected={'bac8b727b669d9df87b7a3da93a0c1762df146a884dd243e23b8c82592ba862c','9d2d6247e56e19347c8ec1b951f8e895b001e3a630d61d782b6588353b8cb57e'}
   if path.endswith('/chapter-02/2.10-break-continue-and-loop-control.md') and sha in expected:
    compile('for _ in range(1):\n'+''.join('    '+line+'\n' for line in m[2].splitlines()),path,'exec');stats['known_loop_body_compiled_in_context']+=1
   else:syntax.append([s[:m.start()].count('\n')+1,exc.msg,sha])
 stats['math_nodes']=len(dom.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," math ")]'))
 return dict(path=path,blob=entries[path],stats=dict(stats),findings=findings,syntax=syntax,links=links,external_refs=sorted(set(refs)),ids=ids)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:rows=list(pool.map(one,paths))
by_path={r['path']:r for r in rows}; anchors={p:set(r['ids']) for p,r in by_path.items()}; target_verified=set()
for row in rows:
 for href,target,fragment in row['links']:
  if target in entries and (repo/target).is_file():
   data=(repo/target).read_bytes();assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==entries[target];target_verified.add(target)
  if fragment:
   if target not in anchors and target.endswith('.md') and (repo/target).is_file():
    dom,_=render(pinned(target));anchors[target]={n.get('id') for n in dom.xpath('.//*[@id]')}
   if target not in anchors:row['findings'].append(['unverified fragment',href]);continue
   if fragment not in anchors[target]:row['findings'].append(['missing rendered anchor',href])
stats=collections.Counter();problem_counts=collections.Counter()
for row in rows:
 stats.update(row['stats']);problem_counts.update(f[0] for f in row['findings']);row.pop('ids')
record=dict(revision=revision,documents=len(rows),stats=dict(stats),findings=dict(problem_counts),syntax_candidates=sum(len(r['syntax']) for r in rows),distinct_external_urls=len({u for r in rows for u in r['external_refs']}),verified_local_file_targets=len(target_verified),rows=rows)
output.write_text(json.dumps(record,indent=2)+'\n'); print(json.dumps({k:v for k,v in record.items() if k!='rows'},indent=2))
