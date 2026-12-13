"""From x=1 on f=x², steps 2,1,1/2 visit -3,-1,0; only 0 decreases f."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_05 import armijo_step
for budget in range(4):
    calls=[]
    def f(x):
        calls.append(x)
        return x*x
    r=armijo_step(1,f,lambda x:2*x,initial_step=2,max_backtracks=budget)
    assert calls==[1,-3,-1,0][:min(budget+2,4)]
    expected=('line_search_failed',0,1,1,budget) if budget<2 else ('accepted',.5,0,0,2)
    assert tuple(r[k] for k in ('status','step','new_x','new_objective','backtracks'))==expected
r=armijo_step(0,f,lambda x:2*x)
assert r['status']=='stationary' and r['backtracks']==0
print('Four backtrack budgets and stationary zero-reduction report passed')
