"""Run from Book 1. Inputs are prior HTML root, new HTML root and check_citations output."""
import csv, json, re, sys, hashlib
from pathlib import Path
from urllib.parse import urldefrag,unquote,urlsplit
from collections import Counter
from lxml import html
import audit
if not __debug__:raise RuntimeError("Assertions required")
q=audit.q
old,new,checks=map(Path,sys.argv[1:])
def clean(s):return ' '.join(s.split())
def save(name,r):
    with (q/name).open('w',newline='') as f:
        w=csv.DictWriter(f,list(r[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(r)
def links(doc):
    return [re.sub(r'(/sssamant21/python-financial-mathematics/(?:blob|tree)/)[0-9a-f]{40}/',r'\1REV/',u) for u in doc.xpath('//a/@href')]
def text(a):return clean(a.text_content())
def body(doc):
    for a in doc.xpath('//a'):
        a.clear(keep_tail=True)
    return doc.xpath('string(//main)')
rows={r['path']:r for r in csv.DictReader((q/'sections.csv').open())}
assert len(rows)==330 and len(audit.toc)==322
prior=set()
ledgers=sorted(q.glob('ch??_sources.tsv'))
assert len(ledgers)==21
for f in ledgers:
    for a in list(csv.reader(f.open(),delimiter='\t'))[1:]:
        if not a:continue
        n=next(i for i,s in enumerate(a) if s.startswith('http'))
        for key in a[n+1].split(','):prior.add((key.strip(),urldefrag(a[n])[0]))
http={r['page']:r for f in checks.glob('*.json') if (r:=json.loads(f.read_text()))}
fallback=json.loads((q/'reference_fallback.json').read_text())
seen=set()
docs=[]
refs=[]
stats=Counter()
for p in sorted(new.rglob('*.html')):
    rel=p.relative_to(new)
    a,b=html.parse(str(old/rel)),html.parse(str(p))
    assert links(a)==links(b),rel
    for rule in ['//pre/code','//math','//table']:
        assert [e.text_content() for e in a.xpath(rule)]==[e.text_content() for e in b.xpath(rule)],rel
    src=str(rel.with_suffix('.md'))
    row=rows.get(src)
    key=row['section'] if row else ''
    if row:
        assert row['release']=='hold' and audit.blob(Path(src))==row['blob']
    main=b.xpath('//main')[0]
    title=text(main.xpath('.//h1')[0])
    if key in audit.toc:
        assert title==key+' — '+audit.toc[key].replace('`',''),(key,title)
        for s in Path(src).read_text().splitlines():
            m=re.match(r'^(?:\*\*)?Next(?: section)?:\s*[* ]*(\d+\.\d+)',s)
            if m:
                assert m[1]==list(audit.toc)[list(audit.toc).index(key)+1]
                stats['numbered_next']+=1
    assert not main.xpath('.//img|.//svg|.//video|.//audio|.//iframe|.//object|.//embed')
    assert not re.search(r'\b(TODO|TBD|FIXME|Lorem ipsum)\b',text(main),re.I)
    legacy=bool(re.search(r'copyright.{0,38}\b(pass|low)\b',text(main),re.I))
    recovery='recovery note' in text(main).lower()
    assert 'Rights clearance remains open' in b.xpath('string(//p[@class="proof-note"])')
    headings=[text(h) for h in main.xpath('.//h2|.//h3') if re.search(r'\b(references|source basis|sources|bibliography)\b',text(h),re.I)]
    before=len(refs)
    for x,y in zip(a.xpath('//a'),b.xpath('//a'),strict=True):
        url=y.get('href')
        if not url.startswith('http') or 'github.com/sssamant21/' in url:continue
        page,frag=urldefrag(url)
        seen.add((key,page))
        v=http[page]
        method='HTTP'
        source=v['title']
        if v['status']!=200 or v.get('error') or source=='OpenStax':
            method='web title' if v['status']!=200 else 'HTTP and web title'
            source=fallback[page]
        assert source and (key,page) in prior
        assert text(y) and not text(y).startswith('http')
        if text(x)!=text(y):stats['relabeled']+=1
        anchor=''
        if frag:
            if v['status']==200:
                assert unquote(frag) not in v['missing']
                anchor='id or name found'
            else:
                assert url=='https://openpyxl.readthedocs.io/en/stable/index.html#security'
                anchor='Security heading verified by web, DOM id unverified'
        refs.append(dict(section=key,link=text(y),url=url,page=page,source_title=source,
            direct_status=v['status'],method=method,anchor=anchor,
            response_sha256=v.get('sha256',''),redirect=v['final'] if page!=v['final'] else ''))
    docs.append(dict(path=str(rel),section=key,title=title,external=len(refs)-before,
        source_heading=' | '.join(headings),blockquotes=len(main.xpath('.//blockquote')),
        tables=len(main.xpath('.//table')),legacy_copyright_rating=legacy,recovery_note=recovery,
        release='hold'))
    assert body(a)==body(b),rel
assert seen==prior and len(refs)==1499 and len(docs)==359
assert set(http)=={u for _,u in seen}
save('citation_register.csv',refs)
save('editorial_register.csv',docs)
stats.update(pages=len(docs),source_pairs=len(seen),references=len(refs),targets=len({r['url'] for r in refs}),
    pages_cited=len(http),hosts=len({urlsplit(u).hostname for u in http}),
    direct=sum(r['status']==200 for r in http.values()),web_only=sum(r['status']!=200 for r in http.values()),
    fragments=sum(bool(r['anchor']) for r in refs),legacy_pages=sum(r['legacy_copyright_rating'] for r in docs),
    recovery_pages=sum(r['recovery_note'] for r in docs),quotes=sum(r['blockquotes'] for r in docs))
print(dict(stats))
print('Check headings', [r['section'] for r in docs if r['section'] and not r['source_heading']])
