from pathlib import Path
from fractions import Fraction as F
from math import comb,isclose
import re,hashlib
p=Path(__file__).resolve().parents[2]/"chapter-18/18.12-risk-simulation.md"
raw=p.read_bytes();print("source SHA256",hashlib.sha256(raw).hexdigest())
e={"__name__":"review"}
code=re.findall(r"~~~python\n(.*?)\n~~~",raw.decode(),re.S)[0]
exec(compile(code,str(p),"exec"),e)
nchecks=0
def ck(x,y):
    global nchecks
    assert isclose(float(x),float(y),rel_tol=1e-14,abs_tol=1e-14),(x,y)
    nchecks+=1
# Explicit hypothetical iid rare loss: loss100 with probability1/20, else0.
# Derive exact binomial count distribution, and conditional empirical tail functionals.
p_loss=F(1,20)
for n in (10,20,50,100):
    for alpha in (F(9,10),F(19,20),F(99,100)):
        rows=[]
        for k in range(n+1):
            mass=comb(n,k)*p_loss**k*(1-p_loss)**(n-k)
            sample=[0]*(n-k)+[100]*k
            # Quantile via empirical CDF at zero; ES via upper tail probability of positive atom.
            var=100 if F(n-k,n)<alpha else 0
            es=100*min(F(1),F(k,n)/(1-alpha))
            ck(e["nearest_rank_var"](sample,float(alpha)),var)
            ck(e["empirical_es"](sample,float(alpha)),es)
            ck(e["loss_frequency"](sample),F(k,n))
            rows.append((mass,var,es))
        ck(sum(r[0] for r in rows),1)
        zero_prob=sum(m for m,v,s in rows if v==0)
        es_mean=sum(m*s for m,v,s in rows)
        es_var=sum(m*(s-es_mean)**2 for m,v,s in rows)
        true_var=100 if 1-p_loss<alpha else 0
        true_es=100*min(F(1),p_loss/(1-alpha))
        print("n",n,"alpha",float(alpha),"population VaR",true_var,"population ES",float(true_es),"P(empirical VaR=0)",float(zero_prob),"mean empirical ES",float(es_mean),"ES sampling SD",float(es_var)**.5)
        # Exact all-zero sample probability and zero VaR CDF boundary.
        ck(rows[0][0],(1-p_loss)**n)
        ck(zero_prob,sum(comb(n,k)*p_loss**k*(1-p_loss)**(n-k) for k in range(n+1) if F(k,n)<=1-alpha))
print("PASS",nchecks,"predicates")
