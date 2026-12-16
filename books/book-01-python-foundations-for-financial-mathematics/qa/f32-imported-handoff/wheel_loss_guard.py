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
