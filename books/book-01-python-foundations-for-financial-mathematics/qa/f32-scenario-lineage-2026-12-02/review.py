"""Supplemental lineage bridge over exact Sections 7.01 and 10.10."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json,re,sys,types,unittest,math
import pandas as pd
root=Path(__file__).resolve().parents[2]
def load(sec,marker,name):
 p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'));raw=p.read_bytes();src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s)
 print(sec,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest());m=types.ModuleType(name);sys.modules[name]=m;exec(compile(src,str(p),'exec'),m.__dict__);return m
align=load('7.01','def contributions','alignment');at=load('7.01','class AlignmentTests','test_alignment');stream=load('10.10','def value_at','payment_stream_values')
def scenario(opening,w,r,scenario_id,version,source_revision,parent=None):
 if not isinstance(scenario_id,str) or not scenario_id.strip() or scenario_id!=scenario_id.strip():raise ValueError('scenario identity required')
 if isinstance(version,bool) or not isinstance(version,int) or version<1:raise ValueError('positive integer version required')
 if not re.fullmatch('[0-9a-f]{40}',source_revision):raise ValueError('full source revision required')
 if parent is not None and (not isinstance(parent,str) or not parent.strip()):raise ValueError('valid parent identity required')
 report,total=align.contributions(w,r);payload={'opening':opening,'weights':dict(w.sort_index()),'returns':dict(r.sort_index())}
 fingerprint=hashlib.sha256(json.dumps(payload,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 flows=[]
 for asset,row in report.iterrows():flows.extend([(0,-opening*row['weight']),(1,opening*row['weight']*(1+row['return']))])
 return {'scenario_id':scenario_id,'scenario_version':version,'parent_scenario_id':parent,'source_revision':source_revision,'input_fingerprint':fingerprint,'flows':flows,'return':total}
w=pd.Series([.6,.3,.1],index=['ALPHA','BETA','CASH']);r=pd.Series([0,.1,-.05],index=['CASH','ALPHA','BETA']);rev='5798f5820baacaa7ff55bac3378a1e6dddbf7e2d';a=scenario(1000,w,r,'PORT-1-BASE',1,rev);b=scenario(1000,w,r.iloc[::-1],'PORT-1-BASE',1,rev);checks=0
def c(v):
 global checks;assert v;checks+=1
c(a['scenario_id']=='PORT-1-BASE');c(a['scenario_version']==1);c(a['parent_scenario_id'] is None);c(a['source_revision']==rev);c(len(a['input_fingerprint'])==64);c(a['input_fingerprint']==b['input_fingerprint']);c(a['flows']==b['flows']);c(F(6,10)*F(1,10)+F(3,10)*F(-5,100)==F(45,1000));c(math.isclose(a['return'],.045,abs_tol=1e-15));c(math.isclose(stream.pv(a['flows'],.045),0,abs_tol=1e-12));c(math.isclose(sum(x for p,x in a['flows'] if p==0),-1000));c(math.isclose(sum(x for p,x in a['flows'] if p==1),1045))
for args in [('',1,rev),( 'X',0,rev),('X',1,'short')]:
 try:scenario(1000,w,r,*args)
 except ValueError:checks+=1
 else:raise AssertionError('invalid lineage accepted')
print('supplemental predicates',checks)
for m in (at,stream):
 z=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m));assert z.wasSuccessful()
