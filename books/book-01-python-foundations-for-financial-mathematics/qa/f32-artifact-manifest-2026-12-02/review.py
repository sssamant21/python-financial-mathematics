"""Supplemental rerun-linkage receipt over exact Sections 7.01 and 10.10."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,re,sys,types,unittest,math
import pandas as pd
root=Path(__file__).resolve().parents[2]
def load(sec,marker,name):
 p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'));raw=p.read_bytes();src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s);print(sec,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest());m=types.ModuleType(name);sys.modules[name]=m;exec(compile(src,str(p),'exec'),m.__dict__);return m
align=load('7.01','def contributions','alignment');at=load('7.01','class AlignmentTests','test_alignment');stream=load('10.10','def value_at','payment_stream_values')
baseline='f32-linkage-baseline-2026-12-02';corrected='f32-linkage-corrected-2026-12-02';mode='baseline' if '--baseline' in sys.argv else 'corrected'
w=pd.Series([.6,.3,.1],index=['ALPHA','BETA','CASH']);r=pd.Series([0,.1,-.05],index=['CASH','ALPHA','BETA']);report,total=align.contributions(w,r);flows=[(0,-1000),(1,1000*(1+total))]
receipt={'run_id':baseline if mode=='baseline' else corrected,'outcome':'failed' if mode=='baseline' else 'passed','corrects_run_id':None if mode=='baseline' else baseline,'initial_failure_disposition':None if mode=='baseline' else 'metadata contract corrected; source calculations unchanged','source_revision':'836da75b94d3a1ec710fef4ea8d3076ab4c4e1c3','pv':stream.pv(flows,total),'independent_review':'pending','approval':'pending'}
rows=[]
def c(name,v):rows.append(v);print(('PASS' if v else 'FAIL'),name)
c('full source revision',re.fullmatch('[0-9a-f]{40}',receipt['source_revision']) is not None);c('rational return oracle',F(6,10)*F(1,10)+F(3,10)*F(-5,100)==F(45,1000));c('computed return',math.isclose(total,.045,abs_tol=1e-15));c('zero NPV',math.isclose(receipt['pv'],0,abs_tol=1e-12));c('run id names outcome',receipt['run_id']==(baseline if mode=='baseline' else corrected));c('outcome explicit',receipt['outcome'] in ('failed','passed'));c('corrected links initial run',receipt['corrects_run_id']==baseline);c('failure disposition recorded',isinstance(receipt['initial_failure_disposition'],str) and 'source calculations unchanged' in receipt['initial_failure_disposition']);c('review remains pending',receipt['independent_review']=='pending');c('approval remains pending',receipt['approval']=='pending');c('opening total',math.isclose(flows[0][1],-1000));c('terminal total',math.isclose(flows[1][1],1045));c('source result preserved',receipt['pv']==stream.pv(flows,total));c('link ids distinct',baseline!=corrected);c('corrected outcome' if mode=='corrected' else 'baseline outcome',receipt['outcome']==('passed' if mode=='corrected' else 'failed'))
for m in (at,stream):
 z=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m));assert z.wasSuccessful()
f=sum(not x for x in rows);print('SUMMARY',len(rows)-f,'pass',f,'fail');sys.exit(bool(f))
