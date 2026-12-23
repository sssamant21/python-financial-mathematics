"""Deterministic, offline HTML review proof (not a print or EPUB release).
Usage: python build_html_proof.py REPO REV NEW_OUTPUT_DIR [--private-candidate]
Requires Python 3.12+, lxml and Pandoc 3.1.11.1. No network or code-fence execution.
"""
import collections
import concurrent.futures
import hashlib
import html as stdhtml
import json
import posixpath
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit
from lxml import html
from accessible_proof import enhance, CSS
labels=json.loads(Path(__file__).with_name("citation_labels.json").read_text())
currency=json.loads(Path(__file__).with_name("currency_prose.json").read_text())

repo=Path(sys.argv[1]).resolve()
rev=sys.argv[2]
out=Path(sys.argv[3]).resolve()
private=sys.argv[4:]==['--private-candidate']
if sys.argv[4:] and not private:
    raise SystemExit('Unknown proof option')
if private:
    import candidate
book='books/book-01-python-foundations-for-financial-mathematics'
assert subprocess.check_output(['git','-C',str(repo),'rev-parse','HEAD'],text=True).strip()==rev
tree={line.split('\t',1)[1]:line.split()[2] for line in subprocess.check_output(['git','-C',str(repo),'ls-tree','-r',rev],text=True).splitlines()}
paths=sorted(p for p in tree if p.startswith(book+'/') and not p.startswith(book+'/qa/') and p.endswith('.md'))
assert len(paths)==358
out.mkdir(parents=True,exist_ok=False)
site=out/'html'
site.mkdir()
def sha(data): return hashlib.sha256(data).hexdigest()
def read(p):
    raw=(repo/p).read_bytes()
    assert hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==tree[p],p
    return raw
def dest(p): return p.removeprefix(book+'/').removesuffix('.md')+'.html'
def rel_href(target,src): return quote(posixpath.relpath(target,posixpath.dirname(src) or '.'),safe='/.-_~')
def pinned_url(target,fragment):
    mode='blob' if target in tree else 'tree'
    return f'https://github.com/sssamant21/python-financial-mathematics/{mode}/{rev}/{quote(target,safe="/")}' + ('#'+quote(fragment,safe='-._~') if fragment else '')
css="""html{font-family:system-ui,sans-serif;color:#16243a;background:#f2f5f9;line-height:1.65}
body{max-width:1000px;background:white;margin:0 auto;padding:clamp(12px,3vw,40px)}
main{max-width:100%;overflow-wrap:anywhere} a{color:#154b83;text-decoration:underline} a:focus-visible{outline:3px solid #ac7100}
nav{display:flex;flex-wrap:wrap;gap:1rem;border-bottom:1px solid #cad2df;padding:0 0 1rem} h1,h2,h3{line-height:1.3;color:#192d48} h1{font-size:clamp(1.65rem,3vw,2.2rem)}
h2{margin-top:1.75rem} pre{overflow-x:auto;white-space:pre;max-width:100%;background:#f2f4f8;border:1px solid #cad2df;border-radius:5px;padding:1rem;font-size:.9rem;line-height:1.45;overflow-wrap:normal}
code{font-family:ui-monospace,Consolas,monospace} .table-wrap,.math-wrap{overflow-x:auto;max-width:100%}
table{border-collapse:collapse;font-size:.94rem;width:100%;margin:.6rem 0} th,td{border:1px solid #b8c4d3;padding:.5rem;text-align:left;vertical-align:top} th{background:#e7edf5;font-weight:650}
img{max-width:100%;height:auto} math{max-width:100%} blockquote{border-left:4px solid #b8c4d3;margin-left:0;padding-left:1rem}
.proof-note{font-size:.92rem;color:#37485e;padding:.6rem;border-left:4px solid #b77700;background:#fff6df}
footer{overflow-wrap:anywhere;border-top:1px solid #cad2df;margin-top:2rem;padding-top:1rem;font-size:.85rem;color:#37485e}
@media print{body{max-width:none;padding:0;background:white}nav{display:none}pre{white-space:pre-wrap;overflow-wrap:anywhere}a{color:inherit}}
"""
(site/'proof.css').write_text(css+CSS+(candidate.CSS if private else ''),encoding='utf-8')
def esc(s): return stdhtml.escape(s,quote=True)
def shell(title,body,src,chapter=None):
    style=rel_href('proof.css',src);home=rel_href('index.html',src)
    chapter_link=f' <a href="{rel_href(chapter,src)}">Chapter index</a>' if chapter else ''
    label='Private candidate 03 • for educational purposes only • distribution on hold' if private else 'Review proof'
    if private and src=='index.html':
        title='Python Foundations for Financial Mathematics — Book 1'
        body=candidate.front(body)
    author_meta=f'<meta name="author" content="{esc(candidate.AUTHOR)}">' if private else ''
    return enhance(f'<!doctype html>\n<html lang="en"><head><meta charset="utf-8">{author_meta}<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light"><title>{esc(title)}</title><link rel="stylesheet" href="{style}"></head><body><nav aria-label="Book navigation"><a href="{home}">Book contents</a>{chapter_link}</nav><p class="proof-note">{label} • source revision {esc(rev[:12])} • educational manuscript; release approval pending. Draft, completion and copyright ratings describe earlier editorial work. Rights clearance remains open. Use Tab to focus wide code, formulas or tables and arrow keys to scroll. Evidence links may open the pinned GitHub repository.</p><main id="book-content">{body}</main><footer>Book 1 — publication review proof, source {esc(rev)}.</footer></body></html>\n')
def render(p,mode):
    # Reviewed currency-only pages must be reclassified after a manuscript change.
    key=p.removeprefix(book+'/')
    reader='gfm'
    if key in currency:
        if tree[p]!=currency[key]:
            raise ValueError('Review currency and math delimiters in '+p)
        reader='gfm-tex_math_dollars-tex_math_gfm'
    return subprocess.run(['pandoc','-f',reader,'-t','html5','--no-highlight',mode,'--wrap=none'],input=read(p),capture_output=True,check=True,timeout=45)
def one(p):
    output=dest(p)
    mathjax=render(p,'--mathjax')
    mathml=render(p,'--mathml')
    ref=html.fragment_fromstring(mathjax.stdout.decode(),create_parent='div')
    dom=html.fragment_fromstring(mathml.stdout.decode(),create_parent='div')
    diag=[]
    if mathjax.stderr: diag.append(['mathjax renderer',mathjax.stderr.decode()])
    if mathml.stderr: diag.append(['mathml renderer',mathml.stderr.decode()])
    ref_ids=[i.get('id') for i in ref.xpath('.//*[@id]')]
    ids=[i.get('id') for i in dom.xpath('.//*[@id]')]
    if ref_ids!=ids or len(ids)!=len(set(ids)):diag.append(['IDs changed or duplicate'])
    if 'book-content' in ids:diag.append(['wrapper ID collision'])
    ref_math=len(ref.xpath('.//*[contains(concat(" ",normalize-space(@class)," ")," math ")]'))
    maths=dom.xpath('.//math')
    if ref_math!=len(maths):diag.append(['math count mismatch',ref_math,len(maths)])
    # MathML must contain a semantic expression, not just empty wrappers.
    if any(not m.xpath('.//mi|.//mn|.//mo|.//mtext|.//ms') for m in maths):diag.append(['empty math expression'])
    code_ref=[x.text_content() for x in ref.xpath('.//pre/code')]
    code_actual=[x.text_content() for x in dom.xpath('.//pre/code')]
    if code_ref!=code_actual:diag.append(['code block text changed'])
    tables=dom.xpath('.//table')
    if len(tables)!=len(ref.xpath('.//table')):diag.append(['table count mismatch'])
    if dom.xpath('.//script|.//iframe|.//object|.//embed|.//form|.//*[@onclick or @onerror or @onload]'):diag.append(['active markup'])
    counts=collections.Counter()
    for elem in dom.xpath('.//a[@href]|.//img[@src]'):
        attr='href' if elem.tag=='a' else 'src'
        href=elem.get(attr);u=urlsplit(href)
        if u.scheme or u.netloc:
            if u.scheme not in ('http','https','mailto'):diag.append(['unexpected scheme',href])
            if attr=='src':diag.append(['external loaded asset',href])
            counts['external']+=1
            continue
        target=posixpath.normpath(posixpath.join(posixpath.dirname(p),unquote(u.path))) if u.path else p
        if target not in tree and target+'/README.md' in tree:target+='/README.md'
        if target in paths:
            if attr=='src':diag.append(['unexpected local source',href]);continue
            link=rel_href(dest(target),output)
            elem.set(attr,urlunsplit(('', '',link,u.query,u.fragment)))
            counts['local']+=1
        elif target in tree or any(k.startswith(target+'/') for k in tree):
            if attr=='src':diag.append(['unbundled image',href]);continue
            elem.set(attr,pinned_url(target,unquote(u.fragment)))
            counts['repository_pinned']+=1
        else:
            diag.append(['unresolved source',href,target])
    # Only edit plain-text link names. Preserve destinations and code examples.
    for a in dom.xpath('.//a[@href]'):
        u=a.get('href')
        if u in labels and len(a)==0 and a.text in (u,'8.2','zip'):
            a.text=labels[u]
    for table in tables:
        parent=table.getparent();idx=parent.index(table);wrap=html.Element('div',{'class':'table-wrap','tabindex':'0','role':'region','aria-label':'Scrollable table'});parent.remove(table);wrap.append(table);parent.insert(idx,wrap)
    # Escape and serialize only the parsed markup; leave math namespace/attributes intact.
    body=''.join(html.tostring(x,encoding='unicode',method='html',with_tail=True) for x in dom)
    title=next((h.text_content() for h in dom.xpath('.//h1')),Path(p).stem)
    chapter=next((part+'/README.html' for part in output.split('/') if re.fullmatch(r'chapter-\d{2}',part)),None)
    if chapter==output:chapter=None
    f=site/output;f.parent.mkdir(parents=True,exist_ok=True)
    f.write_text(shell(title,body,output,chapter),encoding='utf-8')
    return dict(source=p,blob=tree[p],html=output,sha256=sha(f.read_bytes()),title=title,math=len(maths),code_blocks=len(code_actual),tables=len(tables),ids=len(ids),links=dict(counts),findings=diag)
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    rows=list(pool.map(one,paths))
canonical=[]
for r in rows:
    m=re.fullmatch(r'chapter-(\d{2})/(\d+)\.(\d+)-[^/]+\.html',r['html'])
    if m and not r['html'].endswith('-solutions-and-reference-implementations.html'):
        assert int(m[1])==int(m[2]);canonical.append((int(m[1]),int(m[3]),r))
canonical.sort(key=lambda x:x[:2])
assert len(canonical)==322 and len({x[:2] for x in canonical})==322
locked=read(book+'/MASTER-TOC.md').decode()
toc_order=[(int(a),int(b)) for a,b in re.findall(r'(?m)^(\d+)\.(\d+) — ',locked)]
assert toc_order==[x[:2] for x in canonical],(len(toc_order),len(canonical))
body='<h1>Python Foundations for Financial Mathematics</h1><p>21 chapters • 322 numbered sections • offline reading proof</p><p><a href="README.html">Manuscript index</a> · <a href="MASTER-TOC.html">Locked table of contents</a></p>'
for c in range(1,22):
    idx=next(r for r in rows if r['html']==f'chapter-{c:02}/README.html')
    body+=f'<h2><a href="{idx["html"]}">{esc(idx["title"])}</a></h2><ol>'
    for _,_,r in (x for x in canonical if x[0]==c):
        body+=f'<li><a href="{esc(r["html"])}">{esc(r["title"])}</a></li>'
    body+='</ol>'
(site/'index.html').write_text(shell('Book 1 — publication proof',body,'index.html'),encoding='utf-8')
# Validate written artifact, not just fragments. Every generated file and internal anchor.
pages={f.relative_to(site).as_posix():html.parse(str(f)).getroot() for f in sorted(site.rglob('*.html'))}
page_ids={path:{e.get('id') for e in doc.xpath('//*[@id]')} for path,doc in pages.items()}
link_errors=[];link_counts=collections.Counter()
for path,doc in pages.items():
    for elem in doc.xpath('//a[@href]|//link[@href]|//img[@src]'):
        href=elem.get('href') or elem.get('src');u=urlsplit(href)
        if u.scheme or u.netloc:link_counts['external']+=1;continue
        target=posixpath.normpath(posixpath.join(posixpath.dirname(path),unquote(u.path))) if u.path else path
        link_counts['offline']+=1
        if (site/target).is_file() is False or (u.fragment and unquote(u.fragment) not in page_ids.get(target,set())):
            link_errors.append([path,href,target])
    if doc.xpath('//script|//iframe|//object|//embed|//*[@onclick or @onload or @onerror]'):link_errors.append([path,'active markup'])
artifacts={f.relative_to(site).as_posix():{'sha256':sha(f.read_bytes()),'bytes':f.stat().st_size} for f in sorted(site.rglob('*')) if f.is_file()}
archive=out/'book1-html-review-proof.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for name in artifacts:
        info=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED
        info.external_attr=0o644<<16
        z.writestr(info,(site/name).read_bytes(),compresslevel=9)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert z.namelist()==list(artifacts)
    assert all(sha(z.read(k))==v['sha256'] for k,v in artifacts.items())
report=dict(source=rev,renderer=subprocess.check_output(['pandoc','--version'],text=True).splitlines()[0],documents=len(rows),html_pages=len(pages),numbered_sections=len(canonical),chapters=21,companion_solutions=sum(r['html'].endswith('-solutions-and-reference-implementations.html') for r in rows),mathml=sum(r['math'] for r in rows),code_blocks=sum(r['code_blocks'] for r in rows),tables=sum(r['tables'] for r in rows),link_counts=dict(link_counts),repository_pinned_links=sum(r['links'].get('repository_pinned',0) for r in rows),source_external_links=sum(r['links'].get('external',0) for r in rows),findings=[(r['source'],r['findings']) for r in rows if r['findings']],artifact_errors=link_errors,archive={'sha256':sha(archive.read_bytes()),'bytes':archive.stat().st_size,'members':len(artifacts)},rows=rows,artifacts=artifacts)
(out/'report.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in report.items() if k not in ('rows','artifacts')},indent=2,ensure_ascii=False))
if report['findings'] or link_errors:sys.exit(1)
