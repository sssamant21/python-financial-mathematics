from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]/'chapter-14'
pages=[next(root.glob(f'14.{i:02}*.md')) for i in range(1,11)]
missing=[]
for i,page in enumerate(pages):
    links=re.findall(r'\]\(([^)]+)\)',page.read_text())
    for link in links:
        if '://' not in link:
            assert (root/link.split('#')[0]).exists(),(page,link)
    for other in pages[max(0,i-1):i+2]:
        if other!=page and other.name not in links: missing.append((page.name[:5],other.name))
print(missing)
assert not missing

def targets(page):
    return re.findall(r'\]\(([^)]+)\)',page.read_text())

index=root/'README.md'
toc=root.parent/'MASTER-TOC.md'
for listing,prefix in [(index,''),(toc,'chapter-14/')]:
    expected=[prefix+p.name for p in pages]
    assert [x for x in targets(listing) if x in expected]==expected,listing
for page in pages:
    assert {'README.md','../MASTER-TOC.md'}<=set(targets(page)),page
assert '../MASTER-TOC.md' in targets(index)
print('20 ordered section links, 20 return links, index to TOC passed')
