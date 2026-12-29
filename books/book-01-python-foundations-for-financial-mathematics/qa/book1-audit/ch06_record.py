"""Apply scoped evidence only to matching Chapter 6 files."""
import csv, re
from pathlib import Path
import audit as a

rows = list(csv.DictReader((a.q/'sections.csv').open()))
manifest = dict(line.split() for line in (a.q/'ch06_manifest.txt').read_text().splitlines())
selected = [r for r in rows if r['section'].startswith('6.')]
if len(selected)!=18 or any(a.blob(Path(r['path']))!=manifest[r['section']] for r in selected):
    raise ValueError('Revalidate Chapter 6 before changing the tracker')
for r in selected:
    s = Path(r['path']).read_text()
    urls = set(re.findall(r'https?://[^\s)>\]]+',s))
    r.update(blob=manifest[r['section']],url_count=len(urls),
             reference_headings=len(re.findall(r'^#+ .*?(?:[Rr]eferences|[Ss]ources)',s,re.M)),
             math_finance='selected Ch6 examples and contracts', explanation='scoped Ch6 review',
             sources='pages retrieved, selected claims checked', release='hold')
    if r['section']!='6.17':
        r['diagnostics']='see ch06_suites.log'
with (a.q/'sections.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
