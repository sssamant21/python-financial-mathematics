"""Check the full trace using x_k=(1-2 alpha)^k for f(x)=x², x0=1."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
from section_16_05 import gradient_descent
for alpha,tol,n,status in [(.25,.25,3,'gradient_tolerance'),(.5,0,1,'gradient_tolerance'),(1,0,3,'max_iterations'),(.25,2,0,'gradient_tolerance')]:
    r=gradient_descent(1,lambda x:x*x,lambda x:2*x,alpha,tol,3)
    assert (r['iterations'],r['status'])==(n,status)
    for k,h in enumerate(r['history']):
        x=(1-2*alpha)**k
        assert (h['iteration'],h['x'],h['gradient'],h['objective'])==(k,x,2*x,x*x)
        assert h['step_norm']==(abs(x-(1-2*alpha)**(k-1)) if k else 0)
print('Four closed-form histories including tolerance equality, oscillation and zero updates passed')
