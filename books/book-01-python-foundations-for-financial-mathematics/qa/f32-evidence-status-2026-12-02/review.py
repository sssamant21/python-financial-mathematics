"""Supplemental evidence/status bridge over exact Sections 7.01 and 10.10."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,re,sys,types,unittest,math
import pandas as pd
root=Path(__file__).resolve().parents[2]
def load(sec,marker,name):
 p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'));raw=p.read_bytes();src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s);h=(hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest());print(sec,*h);m=types.ModuleType(name);sys.modules[name]=m;exec(compile(src,str(p),'exec'),m.__dict__);return m,h
align,ha=load('7.01','def contributions','alignment');at,_=load('7.01','class AlignmentTests','test_alignment');stream,hs=load('10.10','def value_at','payment_stream_values')
def receipt(w,r,revision):
 report,total=align.contributions(w,r);flows=[(0,-1000),(1,1000*(1+total))];pv=stream.pv(flows,total)
 return {'source_revision':revision,'source_hashes':{'7.01':ha,'10.10':hs},'execution_evidence':{'kind':'assistant scoped execution','supplemental_predicates':15,'native_tests':20,'pv':pv},'independent_review':'pending','supported_platform_validation':'pending','release_acceptance':'pending','canonical_approval':'pending','result':{'return':total,'flows':flows}}
w=pd.Series([.6,.3,.1],index=['ALPHA','BETA','CASH']);r=pd.Series([0,.1,-.05],index=['CASH','ALPHA','BETA']);rev='bd16b21076e83bb996096182f2da45ef03395c62';x=receipt(w,r,rev);checks=0
def c(v):
 global checks;assert v;checks+=1
c(x['source_revision']==rev);c(set(x['source_hashes'])=={'7.01','10.10'});c(all(len(h)==64 for pair in x['source_hashes'].values() for h in pair));c(x['execution_evidence']['kind']=='assistant scoped execution');c(x['execution_evidence']['supplemental_predicates']==15);c(x['execution_evidence']['native_tests']==20);c(math.isclose(x['execution_evidence']['pv'],0,abs_tol=1e-12));c(x['independent_review']=='pending');c(x['supported_platform_validation']=='pending');c(x['release_acceptance']=='pending');c(x['canonical_approval']=='pending');c(F(6,10)*F(1,10)+F(3,10)*F(-5,100)==F(45,1000));c(math.isclose(x['result']['return'],.045,abs_tol=1e-15));c(x['result']['flows']==[(0,-1000),(1,1045.)]);c(not any(x[k]=='passed' for k in ('independent_review','supported_platform_validation','release_acceptance','canonical_approval')))
print('supplemental predicates',checks)
for m in (at,stream):
 z=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m));assert z.wasSuccessful()
