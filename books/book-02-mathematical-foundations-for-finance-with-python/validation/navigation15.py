from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]/'chapter-15'
pages=[next(root.glob(f'15.{i:02}*.md')) for i in range(1,11)]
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
for listing,prefix in [(index,''),(toc,'chapter-15/')]:
    expected=[prefix+p.name for p in pages]
    assert [x for x in targets(listing) if x in expected]==expected,listing
for page in pages:
    assert {'README.md','../MASTER-TOC.md'}<=set(targets(page)),page
assert '../MASTER-TOC.md' in targets(index)
print('20 ordered section links, 20 return links, index to TOC passed')

import gzip,json,hashlib
book=root.parent
assert 'chapter-15/README.md' in targets(book/'README.md')
assert '../README.md' in targets(index)
with gzip.open(book/'validation/full-runtime-930684b/runtime.json.gz') as f:
    record=json.load(f)
passed={Path(s[0]).name for s in record['scripts'] if '/chapter-15/code/' in s[0] and s[1]==0}
for name,sha in record['manifest']['required']:
    if '/chapter-15/code/' in name:
        if name.endswith("/section_15_03.py"):
            import subprocess,sys
            for script in (root/"code/check_section_15_03.py",book/"validation/scale153.py"):
                subprocess.run([sys.executable,"-B",script],check=True)
            continue
        if name.endswith("/section_15_02.py"):
            for script in (root/"code/check_section_15_02.py",book/"validation/partials15.py"):
                import subprocess,sys
                subprocess.run([sys.executable,"-B",script],check=True)
            continue
        if name.endswith("/section_15_01.py"):
            import subprocess,sys
            for script in (root/"code/check_section_15_01.py",book/"validation/rate15.py"):
                subprocess.run([sys.executable,"-B",script],check=True)
            continue
        data=(book.parents[1]/name).read_bytes()
        assert hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()==sha
for n,page in enumerate(pages,1):
    assert f'check_section_15_{n:02}.py' in passed
    assert '../validation/full-runtime-930684b/README.md' in targets(page),page
print('10 historical passes; updated 15.1–15.3 sources checked separately')
