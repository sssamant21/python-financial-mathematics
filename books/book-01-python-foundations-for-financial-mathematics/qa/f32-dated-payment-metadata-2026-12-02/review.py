"""Supplemental dated-metadata bridge over exact 7.09 and 10.10 listings."""
from pathlib import Path
import hashlib, re, sys, types, unittest, math
import pandas as pd
root=Path(__file__).resolve().parents[2]
def load(sec,marker,name):
    p=next(root.glob('chapter-'+sec.split('.')[0].zfill(2)+'/'+sec+'-*.md'))
    raw=p.read_bytes()
    src=next(s for s in re.findall(r'(?:```|~~~)python\n(.*?)\n(?:```|~~~)',raw.decode(),re.S) if marker in s)
    print(sec,hashlib.sha256(raw).hexdigest(),hashlib.sha256(src.encode()).hexdigest())
    m=types.ModuleType(name);sys.modules[name]=m
    exec(compile(src,str(p),'exec'),m.__dict__);return m
clock=load('7.09','def price_series','time_index')
clock_tests=load('7.09','class TimeTests','test_time_index')
stream=load('10.10','def value_at','payment_stream_values')

def dated_period_flows(raw, signs, origin):
    """Bounded adapter: price column is the signed payment amount.

    UTC validation/sorting is delegated to 7.09. This selected contract maps
    only exact elapsed 365-day multiples to the integer-year periods of 10.10.
    It is not a general day-count convention.
    """
    series=clock.price_series(raw)
    origin=pd.Timestamp(origin)
    if origin.tz is None:
        raise ValueError('aware UTC-normalizable origin required')
    origin=origin.tz_convert('UTC')
    flows=[]
    for stamp, amount in series.items():
        delta=stamp-origin
        if delta < pd.Timedelta(0) or delta % pd.Timedelta(days=365):
            raise ValueError('timestamp is not an exact nonnegative 365-day period')
        try: sign=signs[stamp]
        except KeyError as exc: raise ValueError('sign metadata missing for payment instant') from exc
        if sign not in (-1,1): raise ValueError('payment sign must be -1 or 1')
        flows.append((delta.days//365,sign*float(amount)))
    return flows

def frame(stamps,amounts):
    return pd.DataFrame({'timestamp':stamps,'price':amounts})

base=frame(['2025-01-01T00:00:00Z','2026-01-01T01:00:00+01:00','2027-01-01T00:00:00Z'],[210.,121.,121.])
signs={pd.Timestamp('2025-01-01T00:00:00Z'):-1,pd.Timestamp('2026-01-01T00:00:00Z'):1,pd.Timestamp('2027-01-01T00:00:00Z'):1}
expected=[(0,-210.),(1,121.),(2,121.)]
checks=0
def check(value):
    global checks; assert value; checks+=1
flows=dated_period_flows(base,signs,'2025-01-01T00:00:00Z')
check(flows==expected)
check(math.isclose(stream.pv(flows,.1),0,abs_tol=1e-12))
check(math.isclose(stream.fv(flows,.1,2),0,abs_tol=1e-12))
check(dated_period_flows(base.iloc[::-1],signs,'2024-12-31T19:00:00-05:00')==expected)
check(base['timestamp'].tolist()==['2025-01-01T00:00:00Z','2026-01-01T01:00:00+01:00','2027-01-01T00:00:00Z'])
zero=frame(['2025-01-01T00:00:00Z','2026-01-01T00:00:00Z'],[3.,3.])
zero_signs={pd.Timestamp('2025-01-01T00:00:00Z'):-1,pd.Timestamp('2026-01-01T00:00:00Z'):1}
check(stream.pv(dated_period_flows(zero,zero_signs,'2025-01-01T00:00:00Z'),0)==0)
for bad in [
    frame(['2025-01-01T00:00:00Z','2025-07-02T12:00:00Z'],[-1.,1.]),
    frame(['2025-01-01T00:00:00Z','2025-01-01T01:00:00+01:00'],[-1.,1.])]:
    try: dated_period_flows(bad,{pd.Timestamp(x):1 for x in pd.to_datetime(bad['timestamp'],utc=True)},'2025-01-01T00:00:00Z')
    except ValueError: checks+=1
    else: raise AssertionError('invalid metadata accepted')
try: dated_period_flows(base,signs,'2025-01-01')
except ValueError: checks+=1
else: raise AssertionError('naive origin accepted')
check([p for p,_ in flows]==[0,1,2])
check([a for _,a in flows]==[-210.,121.,121.])
check(sum(a for _,a in flows)==32.)
print('supplemental predicates',checks)
for m in (clock_tests,stream):
    result=unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromModule(m))
    assert result.wasSuccessful()
