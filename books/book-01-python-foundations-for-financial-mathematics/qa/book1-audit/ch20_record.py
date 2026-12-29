"""Apply scoped evidence only to matching Chapter 20 files."""
import csv, re
from pathlib import Path
import audit as a

rows = list(csv.DictReader((a.q/'sections.csv').open()))
manifest = dict(line.split() for line in (a.q/'ch20_manifest.txt').read_text().splitlines())
selected = [r for r in rows if r['section'].startswith('20.')]
if len(selected)!=16 or any(a.blob(Path(r['path']))!=manifest[r['section']] for r in selected):
    raise ValueError('Revalidate Chapter 20 before changing the tracker')
for r in selected:
    s = Path(r['path']).read_text()
    urls = set(re.findall(r'https?://[^\s)>\]]+',s))
    r.update(blob=manifest[r['section']],url_count=len(urls),
             reference_headings=len(re.findall(r'^#+ .*?(?:[Rr]eferences|[Ss]ources)',s,re.M)),
             math_finance='selected Ch20 examples and contracts', explanation='scoped Ch20 review',
             sources='pages retrieved, selected claims checked', release='hold')
    r["diagnostics"]='see testing.log'
    if r["section"] == "20.8":
        r["benchmarks"] = sum(x["section"] == "20.8" for name in ("testing_checks","input_checks")
                              for x in csv.DictReader((a.q/(name+".csv")).open()))
with (a.q/'sections.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
