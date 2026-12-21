"""Book 1 scoped changed-listing and locked navigation checks.
Run from repository root with BASE_REV and a new output path.
Only exact numbered headings and direct Markdown link destinations in the chapter indexes
are checked; this does not parse or render arbitrary Markdown.
"""
import hashlib, importlib.metadata as md, ensurepip, json, re, subprocess, sys
from pathlib import Path

base=sys.argv[1]
output=Path(sys.argv[2])
if output.exists(): raise SystemExit("Use a new output path")
book=Path("books/book-01-python-foundations-for-financial-mathematics")
paths=[next((book/'chapter-01').glob('1.05-*.md')),
       next((book/'chapter-05').glob('5.12-*.md')),
       book/'chapter-05/solutions/5.13-solutions-and-reference-implementations.md',
       next((book/'chapter-19').glob('19.04-*.md'))]
pattern=re.compile(r'(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1\s*$')
changes={}
for path in paths:
    old=subprocess.check_output(['git','show',base+':'+str(path)])
    new=path.read_bytes()
    a=[m.group(2) for m in pattern.finditer(old.decode())]
    b=[m.group(2) for m in pattern.finditer(new.decode())]
    assert len(a)==len(b)
    changed=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    if path.name.startswith('5.12-'):
        assert changed==[5] and a[5].replace('84.0.0','84.2.1')==b[5]
    else: assert not changed
    for i,code in enumerate(b):compile(code,f'{path}:{i}','exec')
    changes[str(path)]={'sha256_before':hashlib.sha256(old).hexdigest(),
                        'sha256_after':hashlib.sha256(new).hexdigest(),
                        'python_fences':len(a),'changed_python_indices':changed}
versions={}
for name in ['numpy','pandas','matplotlib','scipy','openpyxl','tzdata','pip','setuptools','jupyterlab','mypy','defusedxml','pip-audit']:
    try:versions[name]=md.version(name)
    except md.PackageNotFoundError:versions[name]=None
versions['ensurepip_bundled_pip']=ensurepip.version()

toc=(book/'MASTER-TOC.md').read_bytes()
assert toc==subprocess.check_output(['git','show',base+':'+str(book/'MASTER-TOC.md')])
entries=re.findall(r'(?m)^(\d+\.\d+) — (.+?)\s*$',toc.decode())
chapter_titles=re.findall(r'(?m)^# Chapter (\d+) — (.+)$',toc.decode())
assert len(entries)==322 and len(chapter_titles)==21
root=(book/'README.md').read_text()
for c,title in chapter_titles:
    assert f'(chapter-{int(c):02}/README.md)' in root
    assert (book/f'chapter-{int(c):02}/README.md').exists()
observed={'Previous':0,'Next':0}
for i,(num,title) in enumerate(entries):
    c,n=map(int,num.split('.'))
    directory=book/f'chapter-{c:02}'
    candidates=[p for p in directory.glob(f'{c}.{n:02}-*.md') if 'solutions-and-reference' not in p.name]
    assert len(candidates)==1,(num,candidates)
    path=candidates[0]
    source=path.read_text()
    heading=next(l for l in source.splitlines() if l.startswith('# '))
    assert heading==f'# {num} — {title}',(num,heading,title)
    index=(directory/'README.md').read_text()
    assert re.search(r'\]\('+re.escape(path.name)+r'\)',index),path
    for label,j in [('Previous',i-1),('Next',i+1)]:
        if not 0<=j<len(entries):continue
        m=re.search(rf'(?m)^\*\*{label}:\*\*\s*(?:\[)?(\d+\.\d+)\b',source)
        if m:
            assert m.group(1)==entries[j][0],(num,label,m.group(1),entries[j][0])
            observed[label]+=1
data={'base_revision':base,'source_changes':changes,'environment':versions,
      'locked_toc_sha256':hashlib.sha256(toc).hexdigest(),
      'primary_exact_heading_and_index_link_passes':len(entries),
      'book_to_chapter_link_passes':len(chapter_titles),
      'numeric_footer_labels_present_and_in_order':observed}
output.write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
