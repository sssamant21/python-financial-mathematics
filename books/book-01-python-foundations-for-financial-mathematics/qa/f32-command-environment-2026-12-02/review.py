"""Supplemental command/environment receipt over exact Sections 7.01 and 10.10."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,platform,re,subprocess,sys,types,unittest,math
import numpy as np,pandas as pd
root=Path(__file__).resolve().parents[2];repo=root.parents[1]
def load(sec,marker,name):
 p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'));raw=p.read_bytes();src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s);h=(hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest());print(sec,*h);m=types.ModuleType(name);sys.modules[name]=m;exec(compile(src,str(p),'exec'),m.__dict__);return m,h,p
align,ha,pa=load('7.01','def contributions','alignment');at,_,_=load('7.01','class AlignmentTests','test_alignment');stream,hs,ps=load('10.10','def value_at','payment_stream_values')
def receipt(w,r):
 report,total=align.contributions(w,r);flows=[(0,-1000),(1,1000*(1+total))]
 revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=repo,text=True).strip();modified=subprocess.run(['git','diff','--quiet','HEAD','--',str(pa.relative_to(repo)),str(ps.relative_to(repo))],cwd=repo).returncode!=0
 return {'command':[sys.executable,'-B',str(Path(__file__).resolve())],'environment':{'python':platform.python_version(),'implementation':platform.python_implementation(),'platform':platform.platform(),'pandas':pd.__version__,'numpy':np.__version__},'source_revision':revision,'source_paths_modified':modified,'source_hashes':{'7.01':ha,'10.10':hs},'execution_scope':'supplemental plus exact native listings','independent_review':'pending','approval':'pending','pv':stream.pv(flows,total)}
w=pd.Series([.6,.3,.1],index=['ALPHA','BETA','CASH']);r=pd.Series([0,.1,-.05],index=['CASH','ALPHA','BETA']);x=receipt(w,r);checks=0
def c(v):
 global checks;assert v;checks+=1
c(x['command'][1]=='-B');c(x['command'][2].endswith('/review.py'));c(x['environment']['python']==platform.python_version());c(x['environment']['implementation']=='CPython');c(x['environment']['platform']==platform.platform());c(x['environment']['pandas']==pd.__version__);c(x['environment']['numpy']==np.__version__);c(re.fullmatch('[0-9a-f]{40}',x['source_revision']) is not None);c(x['source_paths_modified'] is False);c(set(x['source_hashes'])=={'7.01','10.10'});c(all(len(h)==64 for pair in x['source_hashes'].values() for h in pair));c(x['execution_scope']=='supplemental plus exact native listings');c(x['independent_review']=='pending');c(x['approval']=='pending');c(F(6,10)*F(1,10)+F(3,10)*F(-5,100)==F(45,1000));c(math.isclose(x['pv'],0,abs_tol=1e-12));print('supplemental predicates',checks)
for m in (at,stream):
 z=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m));assert z.wasSuccessful()
