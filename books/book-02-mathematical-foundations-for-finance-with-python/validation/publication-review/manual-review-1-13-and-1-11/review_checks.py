"""Run from the review directory with Python 3.10+ and assertions enabled."""
from pathlib import Path
root = Path(__file__).resolve().parents[5]
paths = [root / p for p in ['books/book-01-python-foundations-for-financial-mathematics/chapter-01/1.13-exercises-and-applied-problems.md', 'books/book-01-python-foundations-for-financial-mathematics/chapter-01/solutions/1.13-solutions-and-reference-implementations.md', 'books/book-02-mathematical-foundations-for-finance-with-python/chapter-01/1.11-translating-financial-questions-into-mathematics.md']]
import re, io, contextlib, sys
from unittest.mock import patch
from decimal import Decimal as D, ROUND_HALF_UP, ROUND_HALF_EVEN
from fractions import Fraction as F

def blocks(i):
    return re.findall(chr(96) * 3 + 'python\n(.*?)\n' + chr(96) * 3, paths[i].read_text(encoding="utf-8"), re.S)
s = paths[0].read_text(encoding="utf-8")
t = paths[1].read_text(encoding="utf-8")
for a, b, n in [('Exercise', 'Solution', 48), ('Applied Problem', 'Applied Problem', 4), ('Challenge', 'Challenge', 3)]:
    for key, txt in [(a, s), (b, t)]:
        assert re.findall('^### .*?' + key + ' (\\d+) ', txt, re.M) == [str(j) for j in range(1, n + 1)], key
env = {}
exec(re.search('from decimal import [^' + chr(96) + ']+', s)[0], env)
env.update(principal=D(25000), rate=D('.06'), years=4)
for c in blocks(0):
    exec(c, env)
assert env['result'] == 31000
cs = [None] + blocks(1)
assert len(cs) == 24

def run(i, args='', expect='', env=None):
    if env is None:
        env = {}
    with patch('builtins.input', side_effect=args.split()), contextlib.redirect_stdout(io.StringIO()) as out:
        exec(cs[i], env)
    assert expect in out.getvalue(), (i, args, out.getvalue(), expect)
    return env
env = {}
for i in range(1, 18):
    run(i, '100 5 3' if i == 10 else '', env=env)
    if i == 9:
        assert env['amount'] == D('6842.845252026368') and env['display_amount'] == D('6842.85')
assert env['result'] == D('125.67') and env['new_balance'] == 10800 and (env['transaction_value'] == D('5343.75')) and (env['display_amount'] == D('24433.42'))
for inp, expected in [(' 125.75 ', '125.75'), ('abc', 'Enter a decimal number.'), ('NaN', 'Enter a finite amount.'), ('Infinity', 'Enter a finite amount.')]:
    with patch('builtins.input', return_value=inp), contextlib.redirect_stdout(io.StringIO()) as o:
        env['demonstrate_input']()
    assert o.getvalue().strip() == expected
for x, a, b in [('125.665', '125.67', '125.66'), ('125.675', '125.68', '125.68')]:
    assert [D(x).quantize(D('.01'), rounding=m) for m in (ROUND_HALF_UP, ROUND_HALF_EVEN)] == [D(a), D(b)]
assert list(map(env['round_money'], map(D, ['12.345', '99.999', '1000.005', '.004']))) == list(map(D, ['12.35', '100', '1000.01', '0']))
for x, y in [('15000 5 10 12', '24,705.14'), ('15000 5 10 1', '24,433.42'), ('1.004999999999999999999999999999999 0 1 1', 'Future value: $1.00'), ('100 5 1.1 12', 'Invalid'), ('100 5 1 0', 'Invalid'), ('100 5 1 ' + '0' * 256 + '1', 'Invalid'), ('100 5 1 367', 'Invalid')]:
    run(18, x, y)
assert run(18, '100 5 1.5 12')['total_periods'] == 18
assert run(19, '100 120 2 1')['raw_net_profit_loss'] == D('35.6')
for x, y in [('0', 'RECONCILED'), ('.006', 'RECONCILED'), ('.010', 'RECONCILED'), ('.011', 'RECONCILIATION EXCEPTION'), ('-.01', 'RECONCILED')]:
    run(20, '0 ' + x + ' 0.01', y)
run(20, '0 0 -0.1', 'Invalid')
for y in ('14,802.44', '16,288.95', '17,908.48'):
    run(21, '', y)
run(22, '', '$1,687.50')
for x, y in [('1 125 4 3', '140.00'), ('2 750 4 4', '877.39'), ('1 125 0 3', '125.00'), ('1 xyz', 'Invalid'), ('1 NaN', 'Invalid'), ('3 0 3', 'Invalid'), ('5 100.04 12.5', '112.55'), ('6 100 100.006 .01', 'RECONCILED'), ('6 100 100.010 .01', 'RECONCILED'), ('6 100 100.011 .01', 'EXCEPTION'), ('3 80 92', '15.00%'), ('3 120 102', '-15.00%'), ('4 125.40 132.10 2.75', '18.43'), ('7 110.25 5 2', '100.00'), ('8 80 68.50', '11.50'), ('9 -25', '-0.0025')]:
    run(23, x, y)
sys.path.insert(0, str(paths[2].parent / 'code'))
from section_1_11 import minimum_transfer
p = dict(source=800, destination=100, reserve=200, target=500, fixed_fee=4, fee_rate='0.02')
for delta, expected in [({}, 400), ({'target': 700}, None), ({'source': 200, 'target': 100}, 0), ({'source': 199, 'target': 100}, None)]:
    assert minimum_transfer(**p | delta)['transfer'] == expected
assert F(50500, 99) * F(99, 100) - 5 == 500
print('PASS', sys.version)
