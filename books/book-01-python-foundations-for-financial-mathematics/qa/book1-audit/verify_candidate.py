"""Compare the previous review inputs with the private candidate. Use two HTML roots."""
from pathlib import Path
import sys, re, zipfile, hashlib, json
from lxml import html
if not __debug__:raise RuntimeError('assertions required')
prior,current=map(Path,sys.argv[1:])
def compare_links(doc):
    return [re.sub(r'(/sssamant21/python-financial-mathematics/(blob|tree)/)[0-9a-f]{40}/',r'\1REV/',u) for u in doc.xpath('//a/@href')]
pages=sorted(current.rglob('*.html'))
assert len(pages)==359
for p in pages:
    a,b=html.parse(str(prior/p.relative_to(current))),html.parse(str(p))
    assert compare_links(a)==compare_links(b),p
    assert 'distribution on hold' in b.xpath('string(//p[@class="proof-note"])')
    assert b.xpath('//meta[@name="author"]/@content')==['Surendra Samant'],p
    assert 'for educational purposes only' in b.xpath('string(//p[@class="proof-note"])'),p
    if p.name=='index.html':
        assert b.xpath('string(//p[@class="byline"])')=='By Surendra Samant'
        assert 'For educational purposes only.' in b.xpath('string(//header[@class="cover"])')
        assert len(b.xpath('//header[@class="cover"]'))==1
        bio=b.xpath('string(//section[@aria-labelledby="about-author"]/p)')
        assert b.xpath('string(//h2[@id="about-author"])')=='About the Author'
        assert bio.count('master’s degree')==3
        for name in ('Surendra Samant','Tribhuvan University','North Carolina State University',
                     'Ascencia Business School','Collège de Paris','Nepal','United States','France'):
            assert name in bio,name
        assert a.xpath('//main//li/a/text()')==b.xpath('//main//li/a/text()')
    else:
        assert a.xpath('string(//main)')==b.xpath('string(//main)'),p
    for query in ('//pre','//table','//math'):
        assert [e.text_content() for e in a.xpath(query)]==[e.text_content() for e in b.xpath(query)],p
archive=current.parent/'book1-html-review-proof.zip'
with zipfile.ZipFile(archive) as z:
    assert len(z.namelist())==360 and z.testzip() is None
    assert all((current/name).read_bytes()==z.read(name) for name in z.namelist())
print('PASS byline, biography, educational purpose and 359 author metadata fields')
print('PASS 358 unchanged main texts, contents, links modulo revision, listings, tables, math, 359 holds and 360 archive members')
print(hashlib.sha256(archive.read_bytes()).hexdigest())
