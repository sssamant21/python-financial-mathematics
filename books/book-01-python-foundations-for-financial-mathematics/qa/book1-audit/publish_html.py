"""Build Book 1 only from the verified, author-approved private candidate 03."""
from pathlib import Path
from lxml import html
from urllib.parse import urlsplit,unquote
from html import escape
import hashlib,sys,re,os,json
from collections import Counter
if not __debug__: raise RuntimeError("Assertions required")
src,dst=map(Path,sys.argv[1:])
archive=src.parent/'book1-html-review-proof.zip'
assert hashlib.sha256(archive.read_bytes()).hexdigest()=='d172a07652e0bc1cf985197959b4e0aa132a33f0122e3f20f97435f396c16d02'
import zipfile
with zipfile.ZipFile(archive) as z:
    assert set(z.namelist())=={p.relative_to(src).as_posix() for p in src.rglob('*') if p.is_file()}
    assert all(z.read(n)==(src/n).read_bytes() for n in z.namelist())
dst.mkdir(exist_ok=False)
(dst/'.nojekyll').write_text('\n')
css=(src/'proof.css').read_text()
css=re.sub(r'^\.proof-note\{.*?\}\n','',css,flags=re.M)
css+="""
.edition{font-size:.9rem;letter-spacing:.02em;color:#37485e;margin:1.25rem 0}
.cover{margin-top:1.5rem}
.cover h1{max-width:26ch}
.reading{border-top:1px solid #cad2df;border-bottom:none;padding:1.25rem 0 0;margin-top:2rem;justify-content:space-between}
.reading a{max-width:28rem;overflow-wrap:anywhere}
details.history{font-size:.9rem;padding:.6rem 1rem;background:#f2f5f9;margin:1.2rem 0}
summary{cursor:pointer;font-weight:600}
li{margin-block:.28em}
@media print{details.history{display:none}}
"""
(dst/'book.css').write_text(css)
contents=html.parse(str(src/'index.html'))
order={a.get('href'):a.text_content() for a in contents.xpath('//main/ol/li/a')}
keys=list(order)
assert len(keys)==322
stats=Counter()
for p in sorted(src.rglob('*.html')):
    rel=p.relative_to(src).as_posix()
    raw=p.read_text().replace('proof.css','book.css')
    original=html.fromstring(p.read_bytes())
    note='' if rel=='index.html' else '<p class="edition">Book 1 · Surendra Samant · Free educational edition</p>'
    raw,n=re.subn(r'<p class="proof-note">.*?</p>',note,raw,count=1)
    assert n==1
    if rel=='index.html':
        raw=raw.replace('BOOK 1 · PRIVATE CANDIDATE 03','BOOK 1 · FREE EDUCATIONAL EDITION')
        raw=re.sub(r'<p class="scope">.*?</header>','<p class="scope">Learn to model cash flows, value investments and test financial calculations with Python.</p></header>',raw,count=1)
        acknowledgment = (
            '<section class="author-bio" aria-labelledby="acknowledgments">'
            '<h2 id="acknowledgments">Acknowledgments</h2>'
            '<p>The author acknowledges the assistance of ChatGPT, developed by OpenAI, '
            'in organizing, refining, and reviewing the educational material, mathematical explanations, '
            'Python implementations, and technical examples presented in this book.</p>'
            '<p>The author assumes responsibility for the final content, accuracy, interpretations, '
            'and any remaining errors or omissions.</p></section>'
        )
        anchor='</section><p><a href="README.html">'
        assert raw.count(anchor)==1
        raw=raw.replace(anchor,'</section>'+acknowledgment+'<p><a href="README.html">')
        raw=raw.replace('Manuscript index</a>','Book overview</a>').replace('Locked table of contents</a>','Full outline</a>')
    else:
        def collapse(m):
            if not re.match(r'(Book:|Workflow Stage:|Status:|Status ·|Edition:|Chapter:|Book 1 —)',html.fromstring(m[2]).text_content().strip()):return m[0]
            return m[1]+'<details class="history"><summary>Manuscript history</summary>'+m[2]+'</details>'
        raw=re.sub(r'(<main id="book-content">\s*<h1[^>]*>.*?</h1>\s*)(<p>.*?</p>)',collapse,raw,count=1,flags=re.S)
    nav=''
    if rel in order:
        i=keys.index(rel)
        nav='<nav class="reading" aria-label="Section navigation">'
        for j,label in [(i-1,'Previous'),(i+1,'Next')]:
            if 0<=j<len(keys):
                target=os.path.relpath(keys[j],p.relative_to(src).parent)
                nav+=f'<a href="{escape(target)}">{label} · {escape(order[keys[j]])}</a>'
        nav+='</nav>'
    raw,n=re.subn(r'</main><footer>.*?</footer>',nav+'</main><footer>Surendra Samant · 2026 edition · Free for educational use. This book is for learning purposes only. Review labels in the manuscript describe its editorial history. Use Tab and the arrow keys to navigate wide examples.</footer>',raw,count=1)
    assert n==1
    assert not re.search(r'private candidate|distribution on hold|rights clearance remains open|private review copy|review proof •',raw,re.I),rel
    result=html.fromstring(raw)
    for tag in ('pre','math','table'):
        def values(doc):return [e.text_content() for e in doc.xpath('//'+tag)]
        assert values(original)==values(result),(rel,tag)
        stats[tag]+=len(values(result))
    assert result.xpath('//meta[@name="author"]/@content')==['Surendra Samant']
    assert not result.xpath('//script|//iframe|//object|//embed|//form|//*[@onclick or @onerror or @onload]')
    dest=dst/rel
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(raw)
pages={p.resolve():html.parse(str(p)) for p in dst.rglob('*.html')}
assert len(pages)==359
ids={p:set(t.xpath('//@id')) for p,t in pages.items()}
for p,t in pages.items():
    for href in t.xpath('//a/@href|//link/@href|//img/@src'):
        u=urlsplit(href)
        if u.scheme:
            assert u.scheme in ('https','http','mailto')
            stats['external']+=1
            continue
        target=(p.parent/unquote(u.path)).resolve() if u.path else p
        assert target.is_relative_to(dst.resolve()) and target.is_file(),(p,target)
        assert not u.fragment or unquote(u.fragment) in ids[target],href
        stats['local']+=1
print(json.dumps(dict(stats,html=len(pages),sections=len(keys),members=sum(p.is_file() for p in dst.rglob('*'))),indent=2))
