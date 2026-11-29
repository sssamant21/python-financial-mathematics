from pathlib import Path
from fractions import Fraction as F
from math import comb,isclose
import re,hashlib
p=Path(__file__).resolve().parents[2]/"chapter-18/18.12-risk-simulation.md"
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"};exec(compile(re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0],str(p),"exec"),e)
count=0
def ck(a,b):
    global count
    assert isclose(float(a),float(b),rel_tol=1e-14,abs_tol=1e-14),(a,b)
    count+=1
# Marginal loss law identical, cluster shock repeated within each block.
p_loss=F(1,20)
for n in (20,100):
    for alpha in (F(9,10),F(19,20),F(99,100)):
        results={}
        for block in (1,2,5,10,n):
            m=n//block;rows=[]
            for k in range(m+1):
                positive=k*block
                mass=comb(m,k)*p_loss**k*(1-p_loss)**(m-k)
                sample=[100]*positive+[0]*(n-positive)
                var=100 if F(positive,n)>1-alpha else 0
                es=100*min(F(1),F(positive,n)/(1-alpha))
                ck(e["nearest_rank_var"](sample,float(alpha)),var)
                ck(e["empirical_es"](sample,float(alpha)),es)
                ck(e["loss_frequency"](sample),F(positive,n))
                rows.append((mass,var,es,F(positive,n)))
            ck(sum(mass for mass,_,_,_ in rows),1)
            mean=sum(mass*freq for mass,_,_,freq in rows)
            variance=sum(mass*(freq-mean)**2 for mass,_,_,freq in rows)
            ck(mean,p_loss);ck(variance,p_loss*(1-p_loss)/m)
            zero_var=sum(mass for mass,var,_,_ in rows if var==0)
            mean_es=sum(mass*es for mass,_,es,_ in rows)
            sd_es=float(sum(mass*(es-mean_es)**2 for mass,_,es,_ in rows))**.5
            ck(rows[0][0],(1-p_loss)**m)
            results[block]=(zero_var,mean_es,sd_es)
            print("n",n,"alpha",float(alpha),"block",block,"independent blocks",m,"P(VaR=0)",float(zero_var),"mean ES",float(mean_es),"SD ES",sd_es)
        # Perfect dependence gives all zero or all 100, independent of nominal n/alpha.
        ck(results[n][0],1-p_loss);ck(results[n][1],100*p_loss)
        ck(results[n][2],(10000*float(p_loss*(1-p_loss)))**.5)
        assert results[n]!=results[1]
        count+=1
print("PASS",count,"predicates")
