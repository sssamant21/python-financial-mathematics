"""Run from Book 1 root, after charts_review.py. Use a headless runtime."""
import csv, re, sys, types, math, statistics
from decimal import Decimal, localcontext
from fractions import Fraction as F
from pathlib import Path
import audit as a
import numpy as np
import pandas as pd
q=a.q
def module(n):
    p=next(Path('chapter-08').glob(f'8.{n:02}-*.md'))
    s=p.read_text()
    fn,src=next(iter(a.files_for(8,n,False,s,a.blocks(s)).items()))
    m=types.ModuleType(fn[:-3])
    sys.modules[m.__name__]=m
    exec(compile(src,fn,'exec'),m.__dict__)
    return m

if not __debug__:
    raise RuntimeError("Run without -O")
blocks = 0
for p in Path('chapter-08').glob('8.*md'):
    for src in a.blocks(p.read_text()):
        compile(src,str(p),'exec')
        blocks += 1
print(blocks,'Python blocks compiled')
m = {i:module(i) for i in (1,2,3,5,6,9,10,11,13)}
cases = [(m[1].prepare,m[1].fixture()),(m[2].balance_schedule,(1000,.05,np.arange(5))),
         (m[3].prepare,m[3].fixture()),(m[6].summarize,(np.array([0.,.5]),np.array([-1.,1.]))),
         (m[9].option_result,(np.array([0.,100.,110.]),100.,6.,'call')),
         (m[10].growth,(1000,.05,np.arange(3),'simple')),
         (m[11].balance_grid,(1000,np.array([0.,.05]),np.array([0,1,2])))]
count = 0
for fn,args in cases:
    fn(*args)
    for i,arg in enumerate(args):
        if type(arg) is not np.ndarray:
            continue
        masked=np.ma.array(arg,mask=False)
        masked.mask.flat[-1]=True
        try:
            fn(*args[:i],masked,*args[i+1:])
        except ValueError:
            count+=1
        else:
            raise AssertionError((fn.__name__,i))
print(count,'masked inputs rejected across seven labs')
import itertools
for mask in itertools.product((True,False),repeat=5):
    path=np.array([100.,110.,99.,108.,103.,111.])
    path[1:][~np.array(mask)]=np.nan
    grid=pd.date_range('2026-01-01',periods=len(path),tz='UTC')
    result=m[13].analyze(pd.DataFrame({'ALPHA':path,'BETA':200.},index=grid))
    single,_=m[5].calculate(pd.Series(path,index=grid))
    for j in range(1,len(path)):
        expected=path[j]/100-1 if all(mask[:j]) else np.nan
        for v in [single.linked.iloc[j],result['linked'].ALPHA.iloc[j]]:
            np.testing.assert_allclose(v,expected,equal_nan=True,atol=1e-14,rtol=0)
print('32 observation patterns passed for both linked paths')
for n in range(3,32):
    grid=pd.date_range('2026-01-01',periods=n,tz='UTC')
    p=pd.DataFrame({'ALPHA':100.+np.arange(n),'BETA':200.+np.arange(n)},index=grid)
    fig,axes=m[13].build_dashboard(m[13].analyze(p))
    try:
        fig.canvas.draw()
        for ax in axes[0]:
            boxes=[t.get_window_extent() for t in ax.get_xticklabels()]
            assert len(boxes)==min(n,6) and len(ax.lines[0].get_xdata())==n
            assert not any(x.overlaps(y) for x,y in zip(boxes,boxes[1:]))
    finally:
        m[13].plt.close(fig)
print('All 29 dashboard grid lengths passed tick spacing checks on both date axes')
