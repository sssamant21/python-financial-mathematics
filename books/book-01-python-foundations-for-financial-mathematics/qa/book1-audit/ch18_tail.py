"""Independent discrete risk check by equal-mass atom replication."""
from fractions import Fraction
import csv, math, types, sys
from pathlib import Path
import audit as a

manifest = dict(line.split() for line in (a.q/'ch18_manifest.txt').read_text().splitlines())
modules = []
for section in ('18.12', '18.14'):
    p = next(Path('chapter-18').glob(section+'-*.md'))
    if a.blob(p) != manifest[section]:
        raise ValueError(p)
    m = types.ModuleType('sample'+section)
    sys.modules[m.__name__] = m
    exec(compile(max(a.blocks(p.read_text()),key=len),str(p),'exec'),m.__dict__)
    modules.append(m)

with (a.q/'ch18_tail.csv').open('w',newline='') as out:
    writer = csv.writer(out)
    writer.writerow(['section','sample','alpha','var','es','reference_var','reference_es'])
    for label, xs in enumerate(([-20,0,0,20],[-10,0,20,40],[-7,-5,-1],[8],[3]*7,
                                list(range(50)),[1,2,3,4,4,4,5],[-100,0,1,1,1,2])):
        for percent in range(1,100):
            # With 100 copies of each observation, the tail always has integer size.
            ordered = sorted(xs * 100)
            cut = len(xs) * percent
            ref_var = ordered[cut-1]
            ref_es = Fraction(sum(ordered[cut:]),len(ordered)-cut)
            level = percent / 100
            for section,m in zip(('18.12','18.14'),modules):
                v,e = ((m.nearest_rank_var(xs,level),m.empirical_es(xs,level))
                       if section=='18.12' else m.empirical_risk(xs,level))
                if v != ref_var or e != float(ref_es):
                    raise AssertionError((section,label,percent,v,e,ref_var,ref_es))
                writer.writerow([section,label,level,v,e,ref_var,ref_es])
