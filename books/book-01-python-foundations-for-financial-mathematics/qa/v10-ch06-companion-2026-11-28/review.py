from pathlib import Path
import subprocess,sys,hashlib,json,re,tempfile,platform
import numpy as np
from fractions import Fraction as F
here=Path(__file__).resolve().parent;root=here.parents[3];pin="2697956331ffd4121b4a84486597213301ba1272";base="books/book-01-python-foundations-for-financial-mathematics/chapter-06/"
paths=[base+"6.17-"+x+".md" for x in ["exercises-and-applied-problems","solutions-and-reference-implementations"]]
raw=[subprocess.check_output(["git","show",pin+":"+p],cwd=root) for p in paths]
listing=re.findall(r"^```python\n(.*?)^```",raw[1].decode(),re.M|re.S)[0];commands=[];rows=[]
def ck(name,ok):rows.append(dict(name=name,passed=bool(ok)))
with tempfile.TemporaryDirectory() as t:
 p=Path(t)/"chapter06_solutions.py";p.write_text(listing)
 for cmd in [[sys.executable,p.name],[sys.executable,"-m","compileall","-q",p.name]]:
  z=subprocess.run(cmd,cwd=t,capture_output=True,text=True);commands.append(dict(argv=cmd,returncode=z.returncode,stdout=z.stdout,stderr=z.stderr));assert z.returncode==0
 # Supplemental protocol probes; not calls to a reusable companion RNG helper.
 for seed in [42,0,99]:
  a=np.random.Generator(np.random.PCG64(seed));b=np.random.Generator(np.random.PCG64(seed));x=a.standard_normal(5);y=a.standard_normal(5)
  ck(f"fresh {seed}",np.array_equal(x,b.standard_normal(5)));ck(f"continued {seed}",np.array_equal(y,b.standard_normal(5)))
  ck(f"fixed distinct fixture {seed}",not np.array_equal(x,y))
 # Exact scenario weights and return law, independent of numpy.
 w=[F(6,10),F(3,10),F(1,10)];returns=[[F(1,10),-F(5,100),F(0)],[-F(2,10),F(5,100),F(0)]]
 ck("aligned first",sum(x*y for x,y in zip(w,returns[0]))==F(45,1000))
 ck("aligned second",sum(x*y for x,y in zip(w,returns[1]))==-F(105,1000))
 ck("reversed weights",sum(x*y for x,y in zip(w[::-1],returns[0]))==-F(5,1000))
 ck("independent scenarios not time series",sum([F(45,1000),-F(105,1000)])/2==-F(3,100))
r=dict(pin=pin,source_hashes=dict(zip(paths,[hashlib.sha256(x).hexdigest() for x in raw])),listing_sha256=hashlib.sha256(listing.encode()).hexdigest(),python=platform.python_version(),numpy=np.__version__,rows=rows,commands=commands,passed=sum(x["passed"] for x in rows),failed=sum(not x["passed"] for x in rows))
(here/(sys.argv[1]+".json")).write_text(json.dumps(r,indent=2)+"\n");print(r["passed"],r["failed"]);assert not r["failed"]
