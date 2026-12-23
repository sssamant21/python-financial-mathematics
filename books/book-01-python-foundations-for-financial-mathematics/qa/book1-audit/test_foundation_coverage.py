"""Selected external contracts for trusted Book 1 listings. Run from Book 1."""
import ast, csv, io, re, sys, types, unittest
from contextlib import redirect_stdout
from decimal import Decimal as D, Context, ROUND_HALF_UP, localcontext
from pathlib import Path
from unittest.mock import patch
import audit as a

with (a.q/'sections.csv').open() as stream:
    rows = {r['section']:r for r in csv.DictReader(stream)}


def text(key):
    p = Path(rows[key]['path'])
    if a.blob(p) != rows[key]['blob']:
        raise ValueError(f"Revalidate changed listing {p}")
    return p.read_text()


def listing(key, block=1, answers='', **context):
    body = a.blocks(text(key))[block-1]
    ns = dict(__name__='lesson', Decimal=D, ROUND_HALF_UP=ROUND_HALF_UP)
    ns.update(context)
    with localcontext(Context(prec=28)), redirect_stdout(io.StringIO()) as out, \
            patch('builtins.input', side_effect=answers.split()):
        exec(compile(body, f'{key} block {block}', 'exec'), ns)
    ns['output'] = out.getvalue().strip()
    return ns


class Coverage(unittest.TestCase):
    def test_1_1(self):
        self.assertAlmostEqual(listing('1.1')['future_value'], 1157.625)

    def test_1_2(self):
        fn = listing('1.2',2)['future_value']
        self.assertEqual(fn(250.,-.5,2),62.5)
        self.assertEqual(fn(250.,.5,0),250.)

    def test_1_3(self):
        fn = listing('1.3',2)['future_value']
        self.assertEqual(fn(512.,.25,3),1000.)

    def test_1_4(self):
        self.assertAlmostEqual(listing('1.4')['portfolio_return'],.0245)

    def test_1_5(self):
        self.assertEqual(listing('1.5',4)['cash_flows'].sum(),370)
        self.assertAlmostEqual(listing('1.5',3)['future_value'],1157.625)

    def test_1_6(self):
        self.assertIn('$1,157.63',listing('1.6',15)['output'])

    def test_1_7(self):
        self.assertEqual(listing('1.7',8)['tax'],D('1.3993'))
        self.assertEqual(sum(listing('1.7',18)['cash_flows']),700)

    def test_1_8(self):
        self.assertAlmostEqual(listing('1.8',28)['value'],99)
        self.assertAlmostEqual(listing('1.8',30)['portfolio_return'],.06)

    def test_1_9(self):
        for amount in (100,10000):
            ns = listing('1.9',34,initial_value=amount,final_value=amount*3//4)
            self.assertEqual(ns['return_rate'],-.25)

    def test_1_10(self):
        for args,end in [('200 -50 2','$50.00'),('1 5 -1','Years cannot be negative for this model.'),
                         ('1 NaN 2','Principal and rate must be finite.')]:
            self.assertTrue(listing('1.10',25,args)['output'].endswith(end))

    def test_1_11(self):
        self.assertEqual(listing('1.11',31)['monthly_interest'],D('43.75'))

    def test_1_12(self):
        self.assertTrue(listing('1.12',15,'2 100 10 1 2')['output'].endswith('$110.25'))

    def test_1_13(self):
        self.assertEqual(listing('1.13',3,principal=D(200),rate=D('0.05'),years=3)['result'],230)
        data = listing('1.13',2)
        self.assertEqual(data['account_balance']+data['deposit']-data['withdrawal'],10800)

    def test_1_13_solutions(self):
        for args,end in [('7 121 10 2','$100.00'),('3 200 150','-25.00%'),('1 NaN','Invalid financial input.')]:
            self.assertTrue(listing('1.13-solutions',23,args)['output'].endswith(end))

    def test_2_1(self):
        self.assertIs(listing('2.1',17)['is_valid_balance'],False)

    def test_2_2(self):
        for amount,ok in [('1.01',True),('1.011',False)]:
            ns = listing('2.2',14,system_a=D(1),system_b=D(amount))
            self.assertIs(ns['is_reconciled'],ok)

    def test_2_3(self):
        ns = listing('2.3',8)
        r = ns['return_rate']
        self.assertEqual(ns['classification'],'Below Target' if r<D('.05') else 'Target' if r<D('.10') else 'High')

    def test_2_4(self):
        ns = listing('2.4',25)
        r = listing('2.4',26,**{k:v for k,v in ns.items() if not k.startswith('_') and k!='Decimal'})['return_rate']
        self.assertEqual(r,D('.12'))

    def test_2_5(self):
        ns = listing('2.5',12)
        self.assertEqual((ns['positive_total'],ns['negative_total']),(1150,-1000))

    def test_2_6(self):
        ns = listing('2.6',7)
        self.assertEqual((ns['periods'],ns['balance']),(4,D('12155.0625')))

    def test_2_7(self):
        self.assertEqual(listing('2.7',14)['balance'],1450)

    def test_2_8(self):
        pv = listing('2.8',24)['present_value']
        self.assertAlmostEqual(float(pv),200/1.05+300/1.05**2+500/1.05**3,places=10)

    def test_2_9(self):
        months = [int(line.split()[-1]) for line in listing('2.9',10)['output'].splitlines()]
        self.assertEqual(months,list(range(1,37)))

    def test_2_10(self):
        ns = listing('2.10',6)
        self.assertEqual(ns['month'],12)
        self.assertTrue(0<ns['payment']<900)

    def test_2_11(self):
        self.assertEqual(listing('2.11',17)['annual_rate'],D('0.075'))

    def test_2_12(self):
        ns = listing('2.12')
        self.assertEqual(ns['evaluated_scenarios'],4)
        self.assertEqual(ns['target_reached_scenarios']+ns['target_not_reached_scenarios'],4)

    def test_2_13(self):
        # Evaluate the actual condition in the intentionally empty exercise branch.
        node = ast.parse(a.blocks(text('2.13'))[0]).body[0]
        self.assertIsInstance(node,ast.If)
        predicate = compile(ast.Expression(node.test),'2.13','eval')
        for x,ok in [(None,False),('1',False),(D('NaN'),False),(D('Infinity'),False),(D(0),True)]:
            self.assertIs(eval(predicate,dict(Decimal=D,annual_return=x)),ok)

    def test_2_13_solutions(self):
        self.assertEqual(listing('2.13-solutions',35)['finite_rates'],[True,False,False,False])
        ns = listing('2.13-solutions',41)
        self.assertEqual((ns['internal_reached'],ns['business_reached']),(False,True))

    def test_3_1(self):
        # This listing rounds the reciprocal before multiplying.
        self.assertAlmostEqual(listing('3.1',5)['present_value'](D(144),D('.20'),2),D(100),delta=D('1e-25'))

    def test_3_2(self):
        fn = listing('3.2',20)['classify_cash_flow']
        self.assertEqual(fn(D('-0')),'zero')
        with self.assertRaises(ValueError):
            fn(D('Infinity'))

    def test_3_3(self):
        self.assertEqual(listing('3.3',16)['calculate_net_cash_flow'](D(230),D(250)),-20)

    def test_3_4(self):
        fn = listing('3.4',15)['first_target_period']
        self.assertEqual(fn([D(80),D(90)],D(80)),0)
        self.assertIsNone(fn([D(80),D(90)],D(91)))

    def test_3_5(self):
        fn = listing('3.5',14)['advance_balance']
        for timing,answer in [('beginning',132),('end',130)]:
            self.assertEqual(fn(D(100),D('.1'),contribution=D(20),contribution_timing=timing),answer)

    def test_3_6(self):
        make = listing('3.6',19)['make_projector']
        a1,a2 = make(D('.25')),make(D('-.25'))
        self.assertEqual([f(D(64),2) for f in (a1,a2,a1)],[100,36,100])

    def test_3_7(self):
        with self.assertRaises(TypeError):
            listing('3.7',10)['future_value'](D(50),periodic_rate=D(0),periods=True)

    def test_3_8(self):
        fn = listing('3.8',4)['future_value']
        self.assertTrue(fn.__doc__)
        self.assertEqual(fn(D(200),periodic_rate=D('-.5'),periods=2),50)

    def test_3_9(self):
        fn = listing('3.9')['future_value']
        self.assertEqual(fn(D(150),periodic_rate=D('.25'),periods=0),150)

    def test_3_10(self):
        fn = listing('3.10')['periodic_rate_from_nominal']
        self.assertEqual(fn(D('.06'),periods_per_year=12),D('.005'))

    def test_3_11(self):
        fn = listing('3.11',4)['present_value_from_nominal']
        self.assertEqual(fn(D('110.25'),nominal_annual_rate=D('.10'),periods_per_year=2,periods=2),100)

    def test_3_12(self):
        fn = listing('3.12',2)['fixed_present_value']
        with localcontext() as ctx:
            ctx.prec = 3
            self.assertEqual(fn(D('1234.50'),periodic_rate=D('.25'),periods=1),D('987.6'))
            self.assertEqual(ctx.prec,3)

    def test_3_15(self):
        problems = re.findall(r'^### Exercise (\d+) —',text('3.15'),re.M)
        solutions = re.findall(r'^\*\*(\d+)\.\*\*',text('3.15-solutions'),re.M)
        self.assertEqual(problems,list(map(str,range(1,21))))
        self.assertEqual(solutions,problems)

    def test_4_14(self):
        self.assertEqual(listing('4.14',2)['original'],[{'security_id':'A','quantity':2}])
        rows = listing('4.14')['holdings']
        self.assertEqual(sum(x['quantity'] for x in rows),D('15.5'))
        questions = re.findall(r'^### Exercise (\d+) — (.+)$',text('4.14'),re.M)
        answers = re.findall(r'^### (\d+) — (.+)$',text('4.14-solutions'),re.M)
        self.assertEqual(len(questions),20)
        self.assertEqual([n for n,_ in questions[:6]+questions[13:]],[n for n,_ in answers])
        mapped = re.findall(r'^\| (\d+) \| (\w+) \|',text('4.14-solutions'),re.M)
        self.assertEqual([int(i) for i,_ in mapped],list(range(7,14)))
        for _,name in mapped:
            self.assertIn('def '+name+'(',text('4.14-solutions'))

    def test_5_6(self):
        args = listing('5.6')['pip_args']('install','--no-index')
        self.assertEqual(args,['-m','pip','--isolated','--disable-pip-version-check','install','--no-index'])

    def test_5_7(self):
        fn = listing('5.7')['path_field']
        self.assertEqual(fn({'prefix':'.'},'prefix'),Path.cwd())
        with self.assertRaises(AssertionError):
            fn({'prefix':None},'prefix')

    def test_5_8(self):
        dependency = types.ModuleType('pip_dependency_lab')
        dependency.__dict__.update(listing('5.6'))
        with patch.dict(sys.modules,pip_dependency_lab=dependency):
            args = listing('5.8')['install_arguments'](Path('local'),Path('pins.txt'))
        self.assertIn('--require-hashes',args)
        self.assertIn('--no-index',args)
        self.assertIn('--only-binary=:all:',args)
        self.assertEqual(args[-4:],['--find-links','local','-r','pins.txt'])


if __name__ == '__main__':
    unittest.main(verbosity=2)
