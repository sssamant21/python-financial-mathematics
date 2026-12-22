"""Additional primary-answer checks, executed by check_validation.py."""
def ans(index,overrides=None,inputs=None,scope=None):
    s,o,e=execute("answers",index,inputs,overrides,scope)
    check("answer exception",e,None)
    return s,o
s,o=ans(35)
keys=("investment_valid","contribution_valid","period_valid","finite_rates","stable_growth_valid","return_valid")
check("33–37, 48–49 guard fixture",tuple(s[k] for k in keys),(True,True,True,[True,False,False,False],True,False))
for field,code,key,want in [
    ("initial_investment","Decimal('NaN')","investment_valid",False),
    ("initial_investment","Decimal('0')","investment_valid",False),
    ("initial_investment","'25000'","investment_valid",False),
    ("contribution","Decimal('-1')","contribution_valid",False),
    ("contribution","None","contribution_valid",False),
    ("years","True","period_valid",False),("years","100","period_valid",True),
    ("years","101","period_valid",False),("years","0","period_valid",False),
    ("discount_rate","Decimal('NaN')","stable_growth_valid",False),
    ("annual_return","Decimal('0')","return_valid",True),
    ("annual_return","Decimal('sNaN')","return_valid",False),
    ("annual_return","Decimal('-1')","return_valid",False),
    ("annual_return","'0.05'","return_valid",False),
]:
    s,_=ans(35,{field:code});check(field+" "+code,s[key],want)
# Use the exact companion input fences as the source of controlled project overrides.
def project_inputs(scope):
    def expr(v):
        if isinstance(v,D):return f"Decimal({str(v)!r})"
        if isinstance(v,list):return "["+",".join(map(expr,v))+"]"
        return repr(v)
    return {k:expr(scope[k]) for k in ("initial_investment","annual_contribution","target_balance","maximum_years","return_scenarios")}
s,_=ans(36)
single=project(project_inputs(s));check("39 stated first year",single["results"][0]["target_year"],8)
check("39 stated exact balance",single["results"][0]["ending_balance"],D("75813.8933168701440000"))
s,_=ans(37,scope=s)
multi=project(project_inputs(s))
check("40 stated table",[(row["target_year"],f'{row["ending_balance"]:,.2f}') for row in multi["results"]],[(9,"76,454.16"),(8,"75,813.89"),(8,"83,292.53"),(7,"79,244.18")])
# Code exercises 41, 51: classification and accounting.
s,_=ans(38)
check("41/51 counts",tuple(s[k] for k in ("processed","missing","rejected","positive","negative","zero")),(4,2,1,2,1,1))
s,_=ans(38,{"cash_flows":"[None,True,Decimal('0'),Decimal('sNaN'),Decimal('-1')]"})
check("41/51 mixed counts",tuple(s[k] for k in ("processed","missing","rejected","positive","negative","zero")),(2,1,2,0,1,1))
s,o=ans(39)
check("42 displayed PVs",o.strip().splitlines(),["4.0%: 34,045.00","6.0%: 32,708.21","8.0%: 31,454.81"])
for r,pv in s["results"]:
    approx("42 rational PV",pv,sum(F(cf)/(1+F(r))**i for i,cf in enumerate((10000,12000,15000),1)))
s,_=ans(39,{"rates":"[None,Decimal('NaN'),Decimal('-1'),Decimal('0')]"})
check("42 rejected rates",len(s["rejections"]),3);check("42 zero rate",s["results"],[(D(0),D(37000))])
s,o=ans(40)
a=closed(10000,2000,".05",5)
b=closed(10000,0,".05",5)+(a-closed(10000,0,".05",5))*F(21,20)
approx("43 end",s["end_balance"],a);approx("43 beginning",s["beginning_balance"],b)
check("43 stated balances",o.strip(),"23,814.08 24,366.64")
s,o=ans(41);check("44/50 precision distinction",(s["internal_reached"],s["business_reached"],s["display"]),(False,True,"100,000.00"))
s,_=ans(42)
for r,y,v in s["results"]:
    check("46 inclusive horizon",y,5);approx("47 independent reset",v,closed(10000,0,r,5))
# The existing integrated inputs are an original fence; do not substitute a parallel implementation.
matches=[i for i,b in enumerate(blocks(docs["answers"]),1) if 'initial_investment = Decimal("30000.00")' in b]
check("59 input fence exactly one",len(matches),1)
s,_=ans(matches[0])
integrated=project(project_inputs(s))
check("59 stated table",[(r["target_year"],f'{r["ending_balance"]:,.2f}') for r in integrated["results"]],[(16,"153,019.28"),(14,"161,701.76"),(12,"161,585.54"),(10,"151,687.12")])
check("59 rejections",[r["reason"] for r in integrated["rejections"]],["Return must be finite.","Return must exceed -100% for this model."])
for rows,expected in [
    (multi["results"],(7,[4])),
    (integrated["results"],(10,[4])),
    ([{"target_year":10,"scenario_number":3},{"target_year":7,"scenario_number":2},{"target_year":7,"scenario_number":5},{"target_year":None,"scenario_number":1}],(7,[2,5])),
    ([{"target_year":None,"scenario_number":1}],(None,[])),
    ([{"target_year":0,"scenario_number":1},{"target_year":0,"scenario_number":2}],(0,[1,2])),
    ([],(None,[])),
]:
    s,_=ans(43,inputs={"results":rows});check("45/59 all earliest ties",(s["earliest_year"],s["earliest_scenarios"]),expected)
# Exercise 59 report extension against actual project rows, not a manufactured result.
tied=project({"return_scenarios":"[Decimal('.08'),Decimal('NaN'),Decimal('.08')]"})
s,_=ans(43,inputs={"results":tied["results"]})
check("actual project duplicate-rate tie retains positions",(s["earliest_year"],s["earliest_scenarios"]),(tied["results"][0]["target_year"],[1,3]))
