from pathlib import Path
import re,html,os
from lxml import html as h
root=Path('new')
def blocks(s):return re.findall(r'^```python\s*\n(.*?)^```[ \t]*$',s,re.S|re.M)
n=0
for p in Path('A').glob('chapter-*/[68].*.md'):
 rel=p.relative_to('A')
 o=(Path('O')/rel).read_text()
 t=p.read_text()
 if o==t:continue
 q=root/rel.with_suffix('.html')
 s=q.read_text()
 for a,b in zip(blocks(o),blocks(t),strict=True):
  if a==b:continue
  x,y=[html.escape(z.rstrip('\n'),quote=False) for z in (a,b)]
  assert s.count(x)==1,(p,x[:35])
  s=s.replace(x,y)
 if p.name.startswith('6.01'):
  x,y=[next(l for l in z.splitlines() if l.startswith('The overflow test supplies')) for z in (o,t)]
  assert x in s
  s=s.replace(x,y)
 assert s!=q.read_text()
 assert [x.text_content().rstrip('\n') for x in h.fromstring(s).xpath('//pre[@class="python"]/code')]==[z.rstrip('\n') for z in blocks(t)],p
 q.write_text(s)
 n+=1
assert n==9
base='https://github.com/sssamant21/python-financial-mathematics/blob/05307dd9592010228c826cecc70f7ac2b3f028f1/books/book-02-mathematical-foundations-for-finance-with-python/validation/publication-review/'
note=f'<p>Both books passed <a href="{base}windows11-2026-12-29/README.md">regression testing on Windows 11</a> using x64 Python 3.13.17 on an Arm runner. Independent editorial review and manual accessibility testing, including screen-reader checks, remain open. The <a href="{base}wcag22-2026-12-29/README.md">accessibility assessment</a> does not establish WCAG 2.2 AA conformance.</p>'
p=root/'index.html'
s=p.read_text().replace('<h2 id="copyright">','<h2 id="validation">Testing and review</h2>'+note+'\n<h2 id="copyright">')
p.write_text(s)
b=root/'book-2'
p=b/'index.html'
s=p.read_text().replace('Windows execution and independent external review remain deferred.', 'Draft labels and unchecked Windows items reflect the earlier manuscript review.').replace('<h2 id="about-the-author">',note+'\n<h2 id="about-the-author">')
p.write_text(s)
count=0
for p in b.rglob('*.html'):
 if p==b/'index.html':continue
 s=p.read_text()
 if not re.search(r'Windows (?:testing|execution|and independent review)[^<.]{0,135}(?:pending|unverified|open)|Unchecked</strong> · Windows',s):continue
 link=os.path.relpath(b/'index.html',p.parent)
 assert s.count('</h1>')==1
 s=s.replace('</h1>',f'</h1>\n<p><strong>Review history.</strong> Draft labels and Windows checklists reflect the original review. See the <a href="{link}#validation-progress">Windows 11 results and current limitations</a>.</p>')
 p.write_text(s)
 count+=1
print(n,count)
