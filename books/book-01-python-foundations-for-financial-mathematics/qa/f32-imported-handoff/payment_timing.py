"""Compare equal nominal outlays at distinct dates on a common month-12 basis."""
from fractions import Fraction as F
from pathlib import Path
import math,runpy

ctx=runpy.run_path(str(Path(__file__).with_name("loan_bond_basis.py")))
fv=ctx["account"]["env"]["fv"]
loan=ctx["models"]["loan"]
schedule=ctx["models"]["schedule"]
for r in (F(0),F(1,100)):
    g=1+r
    # Select principal so each of 12 end-of-month installments is exactly $100.
    principal=sum(F(100)/g**k for k in range(1,13))
    rows=schedule.amortization(float(principal),float(r),12)
    assert [row["period"] for row in rows]==list(range(1,13))
    assert all(math.isclose(row["payment"],100,rel_tol=0,abs_tol=1e-10) for row in rows)
    flows=[(row["period"],row["payment"]) for row in rows]
    monthly=fv(flows,float(r),12)
    annual=fv([(1,1200)],float(g**12-1),1)
    want=sum(100*g**k for k in range(12))
    assert math.isclose(monthly,float(want),rel_tol=0,abs_tol=1e-9)
    assert annual==1200 and (monthly>annual if r else monthly==annual)
    assert math.isclose(rows[-1]["balance"],0,abs_tol=1e-10)
    print(f"monthly rate {float(r):.2%}: month-12 value {monthly:.6f}; annual deposit {annual:.2f}")
    # Borrower receives principal at time 0; repayments are negative.
    borrower=[(0,float(principal))]+[(t,-p) for t,p in flows]
    for t in (0,6,12):
        assert abs(fv(borrower,float(r),t)) < 1e-9
    # A period-0 origination fee changes the net PV by exactly its amount.
    fee=25
    assert math.isclose(fv(borrower+[(0,-fee)],float(r),0),-fee,abs_tol=1e-9,rel_tol=0)
    # Only the cash flows actually received/paid through month six are included.
    outstanding=fv([(t,p) for t,p in borrower if t<=6],float(r),6)
    remaining=sum(F(100)/g**k for k in range(1,7))
    assert math.isclose(outstanding,float(remaining),abs_tol=1e-9,rel_tol=0)
    print(f"signed no-fee PV zero; upfront-fee PV -25; month-six balance {outstanding:.6f}")
    # Move repayments from months 1..12 to 0..11, keeping the same principal.
    advance=[(0,float(principal))]+[(t-1,-p) for t,p in flows]
    # Months 1..11 cancel in the difference; only months 0 and 12 remain.
    delta=100/g**12-100
    assert math.isclose(fv(advance,float(r),0),float(delta),rel_tol=0,abs_tol=1e-9)
    # Each earlier dollar is worth g times as much at inception.
    repriced=[(0,float(principal))]+[(t-1,-p/float(g)) for t,p in flows]
    assert abs(fv(repriced,float(r),0))<1e-9
    print(f"advance borrower PV {float(delta):.6f}; neutral advance installment {float(100/g):.6f}")
    # Round payments only (nearest cent, ties to even); no interim interest rounding.
    regular=F(round(100*(100/g)),100)
    balance=principal
    for k in range(11):
        balance=(balance-regular)*g
    final_exact=principal*g**11-sum(regular*g**(11-k) for k in range(11))
    assert balance==final_exact
    final_cent=F(round(100*final_exact),100)
    residual=final_exact-final_cent
    assert abs(residual)<=F(1,200)
    stream=[(0,float(principal))]+[(k,-float(regular)) for k in range(11)]
    for last,want_residual in ((final_exact,0),(final_cent,residual)):
        assert math.isclose(fv(stream+[(11,-float(last))],float(r),11),
                            float(want_residual),abs_tol=1e-9,rel_tol=0)
    print(f"advance installments {float(regular):.2f} x 11; exact last {float(final_exact):.9f}; cent last {float(final_cent):.2f}; residual {float(residual):.9f}")
    # Separate ledger policy: disburse whole cents; pay first, then post interest
    # rounded to nearest cent (ties to even). Last payment clears posted balance.
    opening=round(100*principal)
    owed=opening
    payment_cents=round(100*regular)
    postings=[]
    for k in range(11):
        owed-=payment_cents
        interest=round(owed*r)
        postings.append(interest)
        owed+=interest
    assert owed==opening-11*payment_cents+sum(postings)
    # Compare policies holding even the opening disbursement fixed.
    unrounded=F(opening,100)*g**11-sum(regular*g**(11-k) for k in range(11))
    if r:
        # Independent quotient/remainder ledger, inclusive half-even midpoint.
        ref=opening
        for actual in postings:
            ref-=payment_cents
            q,rem=divmod(ref,100)
            credit=q+int(rem>50 or (rem==50 and q%2==1))
            assert actual==credit
            ref+=credit
        assert ref==owed==9901 and round(100*unrounded)==9901,(owed,unrounded)
    else:
        assert owed==10000 and unrounded==100
    print(f"opening {opening/100:.2f}; posted interest {sum(postings)/100:.2f}; final ledger payment {owed/100:.2f}; payment-only {float(unrounded):.8f}")

# At 1% the next cent changes just above a half, except odd ties go up.
for cents, expected in [(249,2),(250,2),(251,3),(349,3),(350,4),(351,4)]:
    posted=round(cents*F(1,100))
    assert posted==expected
    print(f"principal cents {cents}; posted interest cents {posted}")

# Integer cents, advance payments. Hand ledger: 350+4=354, 250+2=252.
due=450
adjustments=[]
for month,(pay,want) in enumerate([(100,354),(104,252)],1):
    base=due-pay
    exact=F(base,100)
    posted=round(exact)
    adjustments.append((month,float(posted-exact)))
    due=base+posted
    assert due==want
# Reconcile source valuation in cents. Posting adjustments occur at period end.
flows=[(0,450),(0,-100),(1,-104),(2,-due)]
assert math.isclose(fv(flows,.01,2),-.005,abs_tol=1e-12)
assert abs(fv(flows+adjustments,.01,2))<1e-12
print("settlement 252 cents; month-end adjustments +0.5 and -0.5 cents; adjusted residual zero")
