"""Synthetic local scheduled cash-flow ingestion, with pinned caller manifest/schema.
No real provider, authentication, general date/FX policy or arbitrary iterator deadline.
"""
from pathlib import Path
from datetime import date, datetime
from fractions import Fraction as F
from itertools import permutations
import copy, hashlib, json, math, re, tempfile, sys, stat

root=Path(__file__).resolve().parent
book=root.parents[1]
MAX_BYTES, MAX_PERIOD, MAX_AMOUNT = 4096, 11, 100_000_000
raw=(root/'schedule.json').read_bytes()
trusted=json.loads((root/'trusted-fixture-manifest.json').read_text())
def source(relative, pattern, function):
    p=book/relative; b=p.read_bytes()
    fences=re.findall(pattern,b.decode(),re.S)
    code=next(c for c in fences if 'def '+function+'(' in c)
    print('source',relative,hashlib.sha256(b).hexdigest(),'listing',hashlib.sha256(code.encode()).hexdigest())
    env={'__name__':'source'};exec(compile(code,str(p),'exec'),env)
    return env
s20=source('chapter-20/20.08-input-validation.md',r'~~~python\n(.*?)\n~~~','npv')
s21=source('chapter-21/21.06-cash-flow-module.md',r'```python\n(.*?)\n```','net_present_value')
calls=[]
def both(flows,rate):
    calls.append('20.8');a=s20['npv'](iter(flows),rate)
    calls.append('21.6');b=s21['net_present_value'](tuple(float(x) for x in flows),rate)
    return a,b
def require(ok,message):
    if not ok: raise ValueError(message)
def object_pairs(items):
    result={}
    for k,v in items:
        require(k not in result,'duplicate JSON field')
        result[k]=v
    return result
def reject_token(value):
    raise ValueError('non-integer JSON number not accepted')
def timestamp(value):
    require(type(value) is str and bool(re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z',value)),'UTC timestamp')
    return datetime.strptime(value,'%Y-%m-%dT%H:%M:%SZ')
fields=set(trusted)-{'sha256','retrieved_at','decision_at'}
def load_local(path,manifest):
    # Only controlled local regular-file fixtures used; byte bound is pre-parse.
    with path.open('rb') as stream:
        import os
        require(stat.S_ISREG(os.fstat(stream.fileno()).st_mode),'regular local fixture required')
        data=stream.read(MAX_BYTES+1)
    require(len(data)<=MAX_BYTES,'byte limit')
    require(hashlib.sha256(data).hexdigest()==manifest['sha256'],'raw identity mismatch')
    try:
        doc=json.loads(data.decode('utf-8'),object_pairs_hook=object_pairs,parse_float=reject_token,parse_constant=reject_token)
    except (UnicodeError,RecursionError) as exc:
        raise ValueError('wire encoding or nesting') from exc
    require(type(doc) is dict and set(doc)==fields|{'rows'},'envelope schema')
    for k in fields:
        require(type(doc[k]) is type(manifest[k]) and doc[k]==manifest[k],'manifest mismatch: '+k)
    require(doc['source']=='SYNTHETIC-SCHEDULE' and doc['release']=='r1','source/release policy')
    require(doc['currency']=='USD' and doc['amount_unit']=='minor_unit','currency/unit policy')
    require(doc['period_unit']=='annual_jan_01' and doc['rate_convention']=='annual_effective_bps','timeline/rate convention')
    rate=doc['rate_bps'];last=doc['last_period']
    require(type(rate) is int and -10000<rate<=10000,'rate domain')
    require(type(last) is int and 0<=last<=MAX_PERIOD,'period bound')
    origin=date.fromisoformat(doc['origin'])
    require(origin.isoformat()==doc['origin'] and origin.month==1 and origin.day==1 and origin.year+last<=9999,'annual origin')
    require(timestamp(doc['published_at'])<=timestamp(manifest['retrieved_at'])<=timestamp(manifest['decision_at']),'availability order')
    rows=doc['rows']; require(type(rows) is list and len(rows)==last+1,'declared horizon/count')
    indexed={}
    for row in rows:
        require(type(row) is dict and set(row)=={'period','due','amount_minor'},'row schema')
        t,c=row['period'],row['amount_minor']
        require(type(t) is int and 0<=t<=last and t not in indexed,'period identity')
        require(row['due']==date(origin.year+t,1,1).isoformat(),'due date / period mismatch')
        require(type(c) is int and abs(c)<=MAX_AMOUNT,'bounded integral minor amount')
        indexed[t]=c
    require(set(indexed)==set(range(last+1)),'missing period, including explicit zero')
    flows=[indexed[t] for t in range(last+1)]
    return flows,rate/10000

cases=[]
def case(name,fn):
    try:fn()
    except Exception as exc: cases.append(False);print('FAIL',name,repr(exc))
    else:cases.append(True);print('PASS',name)
with tempfile.TemporaryDirectory(prefix='ordered-fixture-') as tmp:
    p=Path(tmp)/'schedule.json'
    def payload(doc):return json.dumps(doc,separators=(',',':')).encode()
    doc=json.loads(raw)
    def anchored(data,meta=None):
        # For schema probes only, simulate a caller-pinned new byte identity;
        # actual committed fixture is verified against independent retained manifest.
        m=copy.deepcopy(trusted if meta is None else meta)
        m['sha256']=hashlib.sha256(data).hexdigest()
        return m
    def execute(data,manifest):
        p.write_bytes(data)
        flows,rate=load_local(p,manifest)
        return flows,rate,both(flows,rate)
    def accepted(data,manifest,expected_flows,expected_bps):
        mark=len(calls); flows,rate,values=execute(data,manifest)
        assert flows==expected_flows and rate==expected_bps/10000
        exact=sum(F(c)/(1+F(rate))**t for t,c in enumerate(expected_flows))
        ideal=sum(F(c)/(1+F(expected_bps,10000))**t for t,c in enumerate(expected_flows))
        assert calls[mark:]==['20.8','21.6']
        assert math.isclose(values[0],float(exact),abs_tol=1e-7,rel_tol=2e-12),values
        assert values[1]==float(exact),values
        assert math.isclose(values[1],float(ideal),abs_tol=1e-7,rel_tol=2e-12),values
        print('  ordered',flows,'exact ideal minor-unit NPV',str(ideal),'observed',values)
    def denied(data,manifest,expected):
        mark=len(calls)
        try:execute(data,manifest)
        except ValueError as exc: assert expected in str(exc),str(exc)
        else:raise AssertionError('invalid handoff accepted')
        assert len(calls)==mark,'consumer called on invalid handoff'
    case('actual pinned local fixture',lambda:accepted(raw,trusted,[-10000,0,12100],1000))
    # The same semantic rows can be separately pinned in every order; raw identity differs.
    for i,ordered in enumerate(permutations(doc['rows'])):
        candidate=dict(doc,rows=list(ordered));data=payload(candidate)
        case(f'authorized wire order {i+1}',lambda data=data:accepted(data,anchored(data),[-10000,0,12100],1000))
    # A nonzero NPV control and negative/zero effective-rate controls.
    for bp in (-500,0,1000):
        candidate=copy.deepcopy(doc);candidate['rate_bps']=bp;candidate['rows'][0]['amount_minor']=11000
        meta=dict(trusted,rate_bps=bp);data=payload(candidate)
        case(f'nonzero oracle rate {bp} bps',lambda data=data,meta=meta,bp=bp:accepted(data,anchored(data,meta),[-10000,0,11000],bp))
    case('changed bytes with original trusted digest',lambda:denied(raw+b' ',trusted,'raw identity'))
    case('byte bound before digest or parsing',lambda:denied(raw+b' '*(MAX_BYTES+1),trusted,'byte limit'))
    exact=raw+b' '*(MAX_BYTES-len(raw))
    case('inclusive byte limit explicitly pinned',lambda:accepted(exact,anchored(exact),[-10000,0,12100],1000))
    duplicate=raw.replace(b'"source":',b'"source":"other","source":',1)
    case('duplicate field before consumer',lambda:denied(duplicate,anchored(duplicate),'duplicate JSON field'))
    for label,change,error in [
        ('missing zero period',lambda d:d['rows'].pop(),'declared horizon'),
        ('missing final period',lambda d:d['rows'].pop(0),'declared horizon'),
        ('duplicate period',lambda d:d['rows'].__setitem__(2,copy.deepcopy(d['rows'][0])),'period identity'),
        ('wrong due date',lambda d:d['rows'][0].__setitem__('due','2028-01-01'),'due date'),
        ('bool period',lambda d:d['rows'][1].__setitem__('period',False),'period identity'),
        ('bool amount',lambda d:d['rows'][0].__setitem__('amount_minor',True),'integral minor'),
        ('oversize amount',lambda d:d['rows'][0].__setitem__('amount_minor',MAX_AMOUNT+1),'integral minor'),
        ('fractional amount',lambda d:d['rows'][0].__setitem__('amount_minor',1.5),'non-integer JSON'),
        ('additional row key',lambda d:d['rows'][0].__setitem__('other',0),'row schema'),
        ('wrong currency',lambda d:d.__setitem__('currency','EUR'),'manifest mismatch'),
        ('changed release',lambda d:d.__setitem__('release','r2'),'manifest mismatch'),
        ('wrong unit',lambda d:d.__setitem__('amount_unit','major_unit'),'manifest mismatch'),
        ('wrong rate convention',lambda d:d.__setitem__('rate_convention','annual_nominal_bps'),'manifest mismatch'),
        ('missing identity',lambda d:d.pop('source'),'envelope schema'),
        ('wrong period unit',lambda d:d.__setitem__('period_unit','monthly'),'manifest mismatch'),
    ]:
        candidate=copy.deepcopy(doc);change(candidate);data=payload(candidate)
        case(label,lambda data=data,error=error:denied(data,anchored(data),error))
    for label,field,value,error in [
        ('invalid scalar rate even with trusted metadata','rate_bps',-10000,'rate domain'),
        ('excess horizon even with trusted metadata','last_period',MAX_PERIOD+1,'period bound'),
        ('unsupported policy even with trusted metadata','currency','EUR','currency/unit'),
        ('wrong source even with trusted metadata','release','r2','source/release'),
    ]:
        candidate=dict(doc,**{field:value});data=payload(candidate);meta=dict(trusted,**{field:value})
        case(label,lambda data=data,meta=meta,error=error:denied(data,anchored(data,meta),error))
    for label,meta in [
        ('retrieved before release',dict(trusted,retrieved_at='2026-12-21T11:59:59Z')),
        ('retrieved after decision',dict(trusted,retrieved_at='2026-12-21T12:10:01Z')),
    ]:case(label,lambda meta=meta:denied(raw,meta,'availability order'))
    for label,meta in [
        ('retrieval exactly release',dict(trusted,retrieved_at=trusted['published_at'])),
        ('retrieval exactly decision',dict(trusted,retrieved_at=trusted['decision_at'])),
    ]:case(label,lambda meta=meta:accepted(raw,meta,[-10000,0,12100],1000))
print('SUMMARY',sum(cases),'/',len(cases),'passed; actual source consumer calls',len(calls))
sys.exit(not all(cases))
