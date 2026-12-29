from pathlib import Path
import collections
from lxml import html
def inventory(base):
 return {p.relative_to(base) for p in Path(base).rglob('*') if p.is_file() and '.git' not in p.parts}
a=inventory('site')
assert a==inventory('new') and len(a)==1480
titles=set()
counts=collections.Counter()
for f in sorted(a):
 old,new=(Path(d)/f for d in ['site','new'])
 if f.suffix!='.html':
  assert old.read_bytes()==new.read_bytes()
  continue
 o,n=[html.parse(str(q)) for q in (old,new)]
 title=n.findtext('.//title')
 assert title and title not in titles
 titles.add(title)
 for tag in ['math','table','code','a']:
  def parts(tree):
   return [(x.get('href') if tag=='a' else html.tostring(x,with_tail=False)) for x in tree.iter(tag)]
  before,after=parts(o),parts(n)
  counts[tag]+=len(after)
  if tag=='a':assert not collections.Counter(before)-collections.Counter(after),f
  elif tag=='code':
   assert len(before)==len(after)
   if before!=after:assert f.parent.name in ('chapter-06','chapter-08') and 'book-2' not in f.parts
  else:assert before==after,f
print(len(a),'paths',len(titles),'distinct page titles',dict(counts))
