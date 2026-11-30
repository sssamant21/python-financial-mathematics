from pathlib import Path
import json,subprocess,urllib.parse
root=Path(__file__).resolve().parents[2]
pages=sorted(list(root.glob('*.md'))+list(root.glob('chapter-*/*.md')))
def nodes(v):
    if isinstance(v,dict):
        yield v
        for x in v.values():yield from nodes(x)
    elif isinstance(v,list):
        for x in v:yield from nodes(x)
count=external=fragments=fail=0
for p in pages:
    tree=json.loads(subprocess.check_output(['pandoc','-f','gfm','-t','json',str(p)]))
    for node in nodes(tree):
        if node.get('t') not in ('Link','Image'):continue
        raw=node['c'][-1][0]
        u=urllib.parse.urlsplit(raw)
        if u.scheme or u.netloc:external+=1;continue
        count+=1
        target=(p.parent/urllib.parse.unquote(u.path)).resolve() if u.path else p.resolve()
        ok=target.exists()
        if u.fragment:
            fragments+=1
            # Fragment resolution intentionally excluded from path count.
        if not ok:fail+=1;print('MISSING',p.relative_to(root),raw)
print('SUMMARY',len(pages),count,external,fragments,fail)
raise SystemExit(bool(fail))
