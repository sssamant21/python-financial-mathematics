from pathlib import Path
import re,urllib.parse,collections
root=Path(__file__).resolve().parents[2]
files=sorted(list(root.glob('*.md'))+list(root.glob('chapter-*/*.md')))
missing=[];links=[];external=0;fragments=0
for p in files:
    fenced=None
    for n,line in enumerate(p.read_text().splitlines(),1):
        m=re.match(r'^\s*(`{3,}|~{3,})',line)
        if m:
            if fenced is None:fenced=m[1][0]
            elif fenced==m[1][0]:fenced=None
            continue
        if fenced:continue
        for match in re.finditer(r'(?<!\\)\[[^\]\n]*\]\(([^\s)]+)(?:\s+["\'][^)]*["\'])?\)',line):
            raw=match[1]
            u=urllib.parse.urlsplit(raw)
            if u.scheme or u.netloc:external+=1;continue
            if u.fragment:fragments+=1
            target=(p.parent/urllib.parse.unquote(u.path)).resolve() if u.path else p.resolve()
            links.append((str(p.relative_to(root)),n,raw))
            if not target.exists():missing.append(links[-1])
print('manuscript files',len(files),'relative links',len(links),'external occurrences',external,'fragment occurrences',fragments)
for row in missing:print('MISSING',*row)
print('SUMMARY',len(links)-len(missing),len(missing))
raise SystemExit(bool(missing))
