"""Selected exact Chapter 2 listings with declared AST input replacements.
Independent Fraction expectations; no replacement of model/control-flow logic.
"""
from decimal import Decimal as D, localcontext, ROUND_DOWN, Inexact
from fractions import Fraction as F
from pathlib import Path
import ast, re, sys, io, contextlib

root=Path(sys.argv[1])
def listing(n,i):
    p=next(root.glob(f"2.{n:02}-*.md"))
    return re.findall(r"(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1\s*$",p.read_text())[i][1]
class DecimalChild(D): pass
class BadNegative(D):
    def __lt__(self,other): return False
    def __le__(self,other): return False
class IntChild(int): pass
class BadText:
    def __str__(self): raise RuntimeError("unexpected string conversion")
    def __repr__(self): raise RuntimeError("unexpected repr")
def run(n,i=0,**overrides):
    source=listing(n,i); tree=ast.parse(source); seen=set()
    for node in tree.body:
        if isinstance(node,ast.Assign) and len(node.targets)==1 and isinstance(node.targets[0],ast.Name):
            key=node.targets[0].id
            if key in overrides:
                node.value=ast.Name(id="_fixture_"+key,ctx=ast.Load());seen.add(key)
    assert seen==set(overrides)
    state={f"_fixture_{k}":v for k,v in overrides.items()}
    out=io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(ast.fix_missing_locations(tree),f"section {n} fence {i}","exec"),state)
    return state,out.getvalue()

results=[]
def check(label,f):
    try: f()
    except Exception as exc:
        results.append(False); print(f"FAIL {label}: {type(exc).__name__}: {exc}")
    else: results.append(True);print("PASS",label)
def shared(field,value,diagnostic):
    s,_=run(12,**{field:value})
    assert diagnostic in s["errors"] and "results" not in s,s.get("errors")
for field,label in (("initial_investment","Initial investment"),("annual_contribution","Annual contribution"),("target_balance","Target balance")):
    for val,kind in [(DecimalChild("100"),"subclass"),(BadNegative("-100"),"overridden negative"),("100","string"),(True,"bool")]:
        check(f"project {field} {kind}",lambda:shared(field,val,f"{label} must be Decimal."))
for val,kind in ((IntChild(2),"subclass"),(True,"bool"),(101,"over limit"),(0,"zero")):
    diagnostic={"subclass":"Maximum years must be an integer.","bool":"Maximum years must be an integer.","over limit":"Maximum years exceeds the supported model horizon.","zero":"Maximum years must be greater than zero."}[kind]
    check(f"project horizon {kind}",lambda:shared("maximum_years",val,diagnostic))
def reject_rate(val,reason,marker=None):
    s,out=run(12,return_scenarios=[val,D(".05")])
    assert s["evaluated_scenarios"]==1 and s["rejected_scenarios"]==1
    assert s["rejections"][0]["reason"]==reason
    if marker is not None:
        assert s["rejections"][0]["annual_return"]==marker
        assert len(out)<1000
    assert s["results"][0]["annual_return"]==D(".05")
for val,label in ((DecimalChild(".05"),"subclass"),(BadNegative("-1.5"),"overridden negative"),(BadText(),"hostile display"),("x"*2000,"large text"),("fake\nScenario Summary","multiline text")):
    check("project rejected rate "+label,lambda:reject_rate(val,"Return must be Decimal.","<unsupported representation>"))
check("project finite envelope",lambda:reject_rate(D("1E101"),"Return exceeds the teaching Decimal resource envelope.","<outside resource envelope>"))
check("project nonfinite bounded diagnostic",lambda:reject_rate(D("NaN"+"1"*1000),"Return must be finite.","<non-finite Decimal>"))
def rejection_positions():
    s,out=run(12,return_scenarios=[D(".03"),"invalid",D("-1"),D("0"),D("NaN")])
    assert [r["scenario_number"] for r in s["rejections"]]==[2,3,5]
    assert [r["annual_return"] for r in s["results"]]==[D(".03"),D("0")]
    assert all(f"Scenario: {n}" in out for n in (2,3,5))
check("project rejection positions",rejection_positions)
def rejected_11(i,field,val,msg):
    s,_=run(11,i,**{field:val})
    assert msg in s["errors"] and ("balance" if i==13 else "terminal_value") not in s,s.get("errors")
for i,fields in ((13,[("initial_investment","Initial investment"),("annual_return","Annual return")]),(14,[("terminal_year_cash_flow","Terminal-year cash flow"),("growth_rate","Growth rate"),("discount_rate","Discount rate")])):
    for field,label in fields:
        for val,kind in (("0.05","string"),(DecimalChild(".05"),"subclass"),(D("sNaN"),"sNaN")):
            msg=f"{label} must be finite." if kind=="sNaN" else f"{label} must be Decimal."
            check(f"2.11/{i} {field} {kind}",lambda:rejected_11(i,field,val,msg))
check("2.11 projection int subclass",lambda:rejected_11(13,"years",IntChild(2),"Years must be an integer."))
check("2.11 stable growth below -1",lambda:rejected_11(14,"growth_rate",D("-1.5"),"Growth rate must exceed -100% for this example."))
check("2.11 stable growth -1",lambda:rejected_11(14,"growth_rate",D("-1"),"Growth rate must exceed -100% for this example."))
check("2.11 r equals g",lambda:rejected_11(14,"discount_rate",D(".03"),"Discount rate must exceed growth rate."))
def mixed():
    s,_=run(11,15,cash_flows=[D("-5"),None,D(0),D("sNaN"),"1",DecimalChild(4),True])
    assert [s[k] for k in ("processed","missing","non_finite","wrong_representation")]==[2,1,1,3]
check("2.11 mixed dataset reconciliation",mixed)
def wrong_container(value):
    s,out=run(11,15,cash_flows=value)
    assert "Cash flows must be a list or tuple." in out and s["processed"]==0
for v in ({}, "", iter([D(1)])):
    check("2.11 dataset wrong container "+type(v).__name__,lambda:wrong_container(v))
def answer59():
    s,_=run(12,initial_investment=D(30000),annual_contribution=D(6000),target_balance=D(150000),maximum_years=25,return_scenarios=[D(".02"),D(".04"),D(".06"),D(".08"),D("NaN"),D("-1.10")])
    assert s["evaluated_scenarios"]==4 and s["rejected_scenarios"]==2
    assert [r["target_year"] for r in s["results"]]==[16,14,12,10]
    assert [str(r["ending_balance"].quantize(D(".01"))) for r in s["results"]]==["153019.28","161701.76","161585.54","151687.12"]
check("answer59 published table and counts",answer59)
def approx(val,want):
    with localcontext() as c:
        c.prec=100;c.traps[Inexact]=False
        expected=D(want.numerator)/D(want.denominator)
        assert abs(val-expected)<=max(D(1),abs(expected))*D("1e-25"),(val,expected)
def oracle(p,c,t,h,rates):
    with localcontext() as ctx:
        ctx.prec=4;ctx.rounding=ROUND_DOWN;ctx.traps[Inexact]=True
        before=(ctx.prec,ctx.rounding,dict(ctx.flags),dict(ctx.traps))
        s,_=run(12,initial_investment=D(p),annual_contribution=D(c),target_balance=D(t),maximum_years=h,return_scenarios=[D(x) for x in rates])
        assert before==(ctx.prec,ctx.rounding,dict(ctx.flags),dict(ctx.traps))
        assert not s["errors"] and len(s["results"])==len(rates)
        for row,r in zip(s["results"],rates):
            r=F(r)
            def exact(n):
                g=(1+r)**n
                return F(p)*g+F(c)*n if not r else F(p)*g+F(c)*(g-1)/r
            first=next((n for n in range(h+1) if exact(n)>=F(t)),None)
            assert row["target_year"]==first,(row,first)
            approx(row["ending_balance"],exact(h if first is None else first))
        assert s["target_reached_scenarios"]+s["target_not_reached_scenarios"]==len(rates)
for label,p,c,t,h,r in [
    ("baseline","25000","5000","100000",20,[".03",".05",".07",".09"]),
    ("mixed order","10000","2000","25000",8,["-.5","0",".2","-.1",".2"]),
    ("period zero","100","0","100",1,["0","-.999",".05"]),
    ("final crossing","25","5","40",3,["0"]),
    ("display miss","25","5","40.001",3,["0"]),
    ("empty","100","0","101",10,[]),
    ("no contribution","100","0","101",100,["0","-.5",".002"]),
    ("answer 59","30000","6000","150000",25,[".02",".04",".06",".08"]),
]:
    check("Fraction oracle "+label,lambda:oracle(p,c,t,h,r))
def pv():
    s,_=run(11,14)
    approx(s["terminal_value"],F(100000)*F("1.03")/(F(".08")-F(".03")))
check("2.11 terminal value independent",pv)
def fv():
    s,_=run(11,13);approx(s["balance"],F(50000)*F("1.07")**20)
check("2.11 FV independent",fv)
print(f"TOTAL {sum(results)}/{len(results)} passed; {len(results)-sum(results)} failed")
sys.exit(not all(results))
