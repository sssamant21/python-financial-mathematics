"""Answers 41–49 compared with actual JSON at base and shocked inputs."""
from decimal import Decimal as D,localcontext
import json,math,subprocess,sys
from pathlib import Path
code=Path(__file__).resolve().parents[1]/'chapter-15/code'
def report(section):
    return json.loads(subprocess.check_output([sys.executable,'-B',f'section_15_{section}.py'],cwd=code))
p,a=report('09'),report('10')
def close(got,want):
    assert math.isclose(got,float(want),rel_tol=2e-14,abs_tol=1e-13),(got,want)
with localcontext() as ctx:
    ctx.prec=60
    total=0
    for i,(s,k) in enumerate(((1,D(1)),(-1,D('.5')))):
        factor=k*(s*D('.1')).exp()
        base=1000*factor
        shocked=1100*k*(s*D('.15')).exp()
        grad=(factor,s*2000*factor,s*50*factor)
        first=sum(g*h for g,h in zip(grad,(100,D('.01'),D('.5'))))
        close(p['shocked_values'][i],shocked)
        for got,want in zip(p['jacobian'][i],grad,strict=True): close(got,want)
        for key,want in [('base_values',base),('exact_changes',shocked-base),('first_order_changes',first)]:
            close(p[key][i],want)
            close(a['engine_'+key][i],want)
        total+=first
    close(p['portfolio_first_order_change'],total)
print('Applied answers 41–49 reconciled with project and assessment fields')
