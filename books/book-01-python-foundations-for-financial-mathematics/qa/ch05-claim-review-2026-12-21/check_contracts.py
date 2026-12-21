"""Independent selected contracts on the exact modules reconstructed by run_native."""
import copy, hashlib, importlib, json, random, sys
from datetime import date
from decimal import Decimal, Inexact, localcontext
from pathlib import Path
from tempfile import TemporaryDirectory

root = Path(sys.argv[1]).resolve()
def load(section, module, suffix=''):
    sys.path.insert(0, str(next(root.glob(f'5.{section:02d}-*')) / suffix))
    try:
        return importlib.import_module(module)
    finally:
        sys.path.pop(0)

results = []
def check(label, actual, expected):
    ok = actual == expected
    results.append(ok)
    print(label, 'PASS' if ok else f'FAIL actual={actual!r} expected={expected!r}')
def reject(label, fn):
    try:
        fn()
    except (ValueError, TypeError):
        check(label, True, True)
    else:
        check(label, False, True)

hold = load(1, 'holdings_core')
pkg = load(5, 'finance_lab')
wire = load(9, 'financial_layout.quantities')
qty = load(2, 'quantity_rules')
for k in range(8):
    rows=[{'security_id': f'ID{i}', 'quantity': Decimal((i+k)%4)} for i in (5,2,4,0,1)]
    expected=tuple(r['security_id'] for r in rows if int(r['quantity']) != 0)
    before=copy.deepcopy(rows)
    check(f'holdings-{k}', hold.active_ids(rows), expected)
    check(f'package-{k}', pkg.active_ids(rows), expected)
    check(f'wire-{k}', wire.active_ids([{**r,'quantity':str(r['quantity'])} for r in rows]), expected)
    check(f'untouched-{k}', rows, before)
for x in (True, 0, 1.5, '1', Decimal('-1'), Decimal('NaN'), Decimal('Infinity')):
    reject(f'quantity-{x!r}', lambda x=x: qty.checked_quantity(x))

parser=load(3,'standard_library_lab')
schedule=load(4,'schedule_utils')
raw={'schedule_id':'S','currency':'EUR','events':[
    {'event_id':'C','payment_date':'2032-02-29','amount':'10.005'},
    {'event_id':'B','payment_date':'2031-01-01','amount':'-5.00'},
    {'event_id':'A','payment_date':'2032-02-29','amount':'0'}]}
p=parser.parse_schedule(json.dumps(raw))
check('wire-order', [r['event_id'] for r in p['events']], ['C','B','A'])
check('signed-units', [r['amount'] for r in p['events']], [Decimal('10.005'),Decimal('-5.00'),Decimal('0')])
check('normalized-order',[r['event_id'] for r in schedule.normalize_schedule(p)['events']],['B','A','C'])
for cutoff, expected in [(date(2030,1,1),['B','A','C']), (date(2032,2,29),['A','C']), (date(2032,3,1),[])]:
    check(f'cutoff-{cutoff}',[r['event_id'] for r in schedule.events_on_or_after(p,cutoff)['events']],expected)
reject('duplicate-json',lambda:parser.parse_schedule('{"schedule_id":"S","schedule_id":"T","currency":"USD","events":[]}'))
bad=copy.deepcopy(raw);bad['events'][0]['payment_date']='2031-02-29'
reject('invalid-calendar',lambda:parser.parse_schedule(json.dumps(bad)))

conf=load(10,'configuration')
with TemporaryDirectory() as td:
    f=Path(td)/'settings.json'
    # Exhaust all eight combinations of nondefault presence for each key.
    for mask in range(8):
        f.write_text(json.dumps({'currency':'EUR'} if mask&1 else {}))
        env={'FINLAB_CURRENCY':'USD'} if mask&2 else {}
        cli={'currency':'EUR'} if mask&4 else {}
        expected=('EUR','cli') if mask&4 else ('USD','environment') if mask&2 else ('EUR','file') if mask&1 else ('USD','default')
        got=conf.resolve(f,env,cli)
        check(f'precedence-{mask}',(got.currency,dict(got.sources)['currency']),expected)
    f.write_text('{"currency": "BAD"}')
    reject('shadowed-file',lambda:conf.resolve(f,{}, {'currency':'USD'}))
    f.write_text('{}')
    reject('shadowed-env',lambda:conf.resolve(f,{'FINLAB_CURRENCY':'BAD'},{'currency':'USD'}))

research=load(11,'research')
core=load(12,'financial_inflows.core','src')
cfg=json.dumps({'currency':'USD','rounding':'ROUND_HALF_EVEN','scale':'0.01'}).encode()
def amount(n):
    return f'{n//10000}.{n%10000:04d}'
def oracle(ns):
    cents, rem=divmod(sum(ns),100)
    cents += rem>50 or (rem==50 and cents%2==1)
    return f'{cents//100}.{cents%100:02d}'
def dataset(ns):
    return json.dumps([{'id':str(i),'currency':'USD','amount':amount(n)} for i,n in enumerate(ns)]).encode()
rng=random.Random(512)
cases=[[0],[50],[150],[250],[100050,200050],[10000000000]*1000]
cases += [[rng.randrange(1_000_000) for _ in range(k)] for k in range(1,25)]
with localcontext() as ctx:
    ctx.prec=2
    ctx.traps[Inexact]=True
    for index,ns in enumerate(cases):
        expected={'currency':'USD','count':len(ns),'total':oracle(ns),'method':'sum_then_round','rounding':'ROUND_HALF_EVEN'}
        for label,mod in [('research',research),('core',core)]:
            check(f'{label}-integer-units-{index}',mod.analyze(dataset(ns),cfg),expected)
    check('caller-context-unchanged',(ctx.prec,ctx.traps[Inexact],ctx.flags[Inexact]),(2,True,False))
for label,mod in [('research',research),('core',core)]:
    for name,raw in [('empty',b'[]'),('oversized',dataset([0]*1001)),('negative',b'[{"id":"A","currency":"USD","amount":"-1"}]'),('mixed',b'[{"id":"A","currency":"EUR","amount":"1"}]'),('duplicate',b'[{"id":"A","id":"B","currency":"USD","amount":"1"}]'),('number',b'[{"id":"A","currency":"USD","amount":1}]')]:
        reject(f'{label}-{name}',lambda raw=raw:mod.analyze(raw,cfg))
data=dataset([100050,200050])
source=Path(research.__file__).read_bytes()
got=research.bundle(data,cfg,source)
for field,raw in [('input_sha256',data),('config_sha256',cfg),('source_sha256',source)]:
    check(field,got['evidence'][field],hashlib.sha256(raw).hexdigest())
print('TOTAL',sum(results),'PASS',len(results)-sum(results),'FAIL')
sys.exit(not all(results))
