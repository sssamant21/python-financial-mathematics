"""Refresh section evidence after audit.py, typecheck.py and benchmarks.py."""
import audit as a
import csv, re, subprocess, collections, concurrent.futures
from pathlib import Path
q=a.q
rows=list(csv.DictReader((q/'sections.csv').open()))
counts=collections.Counter(x['section'] for x in csv.DictReader((q/'benchmarks.csv').open()))
errors={}
for part in (q/'isolated.log').read_text().split('### ')[1:]:
    errors[part.split()[0]]=collections.Counter(re.findall(r'error: .*?\[([\w-]+)\]$',part,re.M))
def scan(row):
    p=Path(row['path'])
    s=row['section']
    row['blob']=a.blob(p)
    proc=subprocess.run(['pandoc','-f','gfm+tex_math_dollars','-t','html5','--mathjax',str(p)],capture_output=True,text=True)
    row['html_conversion']='clear' if not proc.returncode and not proc.stderr and '<h1' in proc.stdout else 'inspect'
    row['benchmarks']=counts[s]
    row['math_finance']='selected identities only' if counts[s] else 'pending'
    row['diagnostics']=' '.join(f'{k}={v}' for k,v in sorted(errors.get(s,{}).items()))
    row['sources']='selected convention only' if s in ('10.12','17.2','21.6','12.6','21.8','14.10','15.1','21.11') else 'pending'
    row['explanation']='execution note corrected, rest pending' if s in ('21.3','21.5','21.6') else 'pending'
    row['holdings_probes']='see holdings.tsv' if s in ('4.11','4.12','4.13','4.14-solutions') else ''
    return row
with concurrent.futures.ThreadPoolExecutor(5) as pool:
    rows=list(pool.map(scan,rows))
with (q/'sections.csv').open('w') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
print(collections.Counter(r['html_conversion'] for r in rows))
print([r['section'] for r in rows if r['html_conversion']!='clear'][:20])
print(sum(sum(x.values()) for x in errors.values()))

