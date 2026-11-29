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
def risk(prob,alpha):
    return 100 if prob>1-alpha else 0,100*min(F(1),prob/(1-alpha))
p1,p2=F(1,100),F(9,100);pm=(p1+p2)/2
for alpha in (F(9,10),F(19,20),F(99,100)):
    for prob in (p1,p2,pm):
        k=int(100*prob);sample=[100]*k+[0]*(100-k);v,s=risk(prob,alpha)
        ck(e["nearest_rank_var"](sample,float(alpha)),v);ck(e["empirical_es"](sample,float(alpha)),s);ck(e["loss_frequency"](sample),prob)
    vm,sm=risk(pm,alpha);v1,s1=risk(p1,alpha);v2,s2=risk(p2,alpha)
    print("alpha",float(alpha),"mixture VaR/ES",vm,float(sm),"average conditional VaR/ES",(v1+v2)/2,float((s1+s2)/2))
    if alpha==F(19,20):
        ck(vm,0);ck(sm,100);ck((v1+v2)/2,50);ck((s1+s2)/2,60)
    for n in (20,100):
        # Either redraw model independently per path (binomial pm), or choose once for whole sample (mixture of binomials).
        rows=[]
        for k in range(n+1):
            def mass(prob):return comb(n,k)*prob**k*(1-prob)**(n-k)
            indep=mass(pm);shared=(mass(p1)+mass(p2))/2
            freq=F(k,n);v,s=risk(freq,alpha)
            sample=[100]*k+[0]*(n-k)
            ck(e["nearest_rank_var"](sample,float(alpha)),v);ck(e["empirical_es"](sample,float(alpha)),s)
            rows.append((indep,shared,freq,v,s))
        for j in (0,1):
            ck(sum(row[j] for row in rows),1)
            mean=sum(row[j]*row[2] for row in rows);ck(mean,pm)
            variance=sum(row[j]*(row[2]-mean)**2 for row in rows)
            target=pm*(1-pm)/n if j==0 else (p1*(1-p1)+p2*(1-p2))/(2*n)+((p1-pm)**2+(p2-pm)**2)/2
            ck(variance,target)
            print(" n",n,"shared regime",bool(j),"frequency variance",float(variance),"P(VaR=0)",float(sum(row[j] for row in rows if row[3]==0)),"mean empirical ES",float(sum(row[j]*row[4] for row in rows)))
print("PASS",count,"predicates")
