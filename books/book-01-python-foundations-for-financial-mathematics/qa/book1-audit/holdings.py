"""Pass the pinned Book 1 root as an optional argument to compare both revisions."""
import audit as a
import sys, types, csv
from pathlib import Path

class Rows(list): pass
class Row(dict): pass
class Key(str): pass

def execute(root,label):
    def load(n,name):
        p=next((root/'chapter-04').rglob(f'4.{n}-*.md' if n!=14 else '4.14-solutions*.md'))
        if label=='base' and a.blob(p)!=a.base[str(p.relative_to(root))]:
            raise ValueError(p)
        m=types.ModuleType(name)
        sys.modules[name]=m
        exec(max(a.blocks(p.read_text()),key=len),m.__dict__)
        return m
    u=load(11,'immutable')
    v=load(12,'views')
    p=load(13,'portfolio_holdings_manager')
    sol=load(14,'answers')
    for s,fun,data in [('4.11',u.capture_holdings,u.sample_holdings),('4.12',v.build_views,v.sample_holdings),
                       ('4.13',lambda x:p.validated_inputs(x,p.sample_portfolio()),p.sample_catalog),
                       ('4.14-solutions',sol.capture,u.sample_holdings)]:
        for mode in ['plain','list subclass','dict subclass','key subclass']:
            x=data()
            if mode=='list subclass':x=Rows(x)
            if mode=='dict subclass':x[0]=Row(x[0])
            if mode=='key subclass':x[0]={Key(k):val for k,val in x[0].items()}
            try:
                fun(x)
                result='accept'
            except (TypeError,ValueError) as e:
                result=type(e).__name__
            if label=='candidate' and (result=='accept')!=(mode=='plain'):
                raise ValueError((s,mode,result))
            yield label,s,mode,result

rows=list(execute(Path(sys.argv[1]),'base')) if len(sys.argv)>1 else []
rows.extend(execute(Path('.'),'candidate'))
with (a.q/'holdings.tsv').open('w') as f:
    w=csv.writer(f,delimiter='\t',lineterminator='\n')
    w.writerow(['revision','section','case','result'])
    w.writerows(rows)
