# Executed after the manuscript bridge in the installed-wheel process.
rows=json.loads(example())
rows[0]['close']='1000000000000000000'
rows[1]['close']='1'
payload,_=run_pipeline(json.dumps(rows).encode(),rows[1]['available_at'])
loss=json.loads(payload)['simple_return']
assert Fraction(loss)==Fraction(1,10**18)-1
assert linked_return([float(loss)])==-1  # previous unguarded path
try: positive_price_rate(loss)
except ValueError as exc: assert 'lost in conversion' in str(exc)
else: raise AssertionError('false total loss accepted')
print('Positive ending close 1: previous conversion linked to -1; revised bridge rejected it.')

# Same positive base; ±1 changes disappear on binary64 conversion.
for delta in (-1,0,1,5,-5):
    base=10**324
    rows[0]['close'],rows[1]['close']=str(base),str(base+delta)
    payload,_=run_pipeline(json.dumps(rows).encode(),rows[1]['available_at'])
    text=json.loads(payload)['simple_return']
    assert Fraction(text)==Fraction(delta,base)
    if abs(delta)==1:
        try: positive_price_rate(text)
        except ValueError as exc: assert 'lost in conversion' in str(exc)
        else: raise AssertionError('nonzero return silently erased')
    else:
        expected=(1 if delta>0 else -1 if delta<0 else 0)*float.fromhex('0x1p-1074')
        assert linked_return([positive_price_rate(text)])==expected
print('Rejected both signed underflows; true zero and both minimum-subnormal controls linked correctly.')

# Exact halfway is 1/2**1075. Adjacent integer price changes straddle it.
n=10**32
base=n*2**1075
for sign in (-1,1):
    reports=[]
    for offset in (-1,0,1):
        change=sign*(n+offset)
        rows[0]['close'],rows[1]['close']=str(base),str(base+change)
        payload,_=run_pipeline(json.dumps(rows).encode(),rows[1]['available_at'])
        t=json.loads(payload)['simple_return']
        reports.append(t)
        ideal=0.0 if offset<=0 else sign*float.fromhex('0x1p-1074')
        assert float(Fraction(change,base))==ideal
        try: actual=positive_price_rate(t)
        except ValueError as exc:
            assert "lost in conversion" in str(exc)
            actual=0.
        assert actual==float(Fraction(t))
        print('sign',sign,'offset',offset,'price oracle',ideal,'guard rejected' if actual==0 else 'accepted',actual)
    assert len(set(reports))==1
