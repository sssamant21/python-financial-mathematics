"""Independent Decimal schedule checks. Run at the Book 1 root."""
import math
import types
from decimal import Decimal as D, getcontext
import audit as a

getcontext().prec = 80
m = types.ModuleType("analyzer")
exec(a.code(11, 13)[0], m.__dict__)
count = runs = tests = 0
for principal in [1000, 240000]:
    for rate in [0., 1e-14, .005, .015625]:
        for n in [1, 12, 60, 360]:
            for extra, start in [(0,1),(200,1),(125,6),(500000,2)]:
                rows = m.schedule(principal, rate, n, extra, start)
                if not m.audit(rows, principal):
                    raise AssertionError((principal,rate,n,extra,start))
                r = D.from_float(rate)
                balance = D(principal)
                payment = balance/sum((1+r)**-k for k in range(1,n+1))
                for k in range(1,n+1):
                    interest = balance*r
                    due = balance+interest
                    regular = min(payment,due) if k<n else due
                    addition = min(D(extra),due-regular) if k>=start else D(0)
                    paid = regular+addition
                    closing = due-paid
                    row = rows[k-1]
                    for key, val in dict(opening=balance,interest=interest,scheduled=regular,
                                         extra=addition,payment=paid,principal=paid-interest,
                                         closing=closing).items():
                        if not math.isclose(row[key],float(val),rel_tol=1e-12,abs_tol=1e-9):
                            raise AssertionError((k,key,row[key],val))
                        count += 1
                    balance = closing
                    if balance == 0:
                        break
                if len(rows)!=k or balance!=0:
                    raise AssertionError("payoff mismatch")
                runs += 1
for p in [100, 10000, 240000]:
    for r in [.01,.05,.1]:
        rows = m.schedule(p,r,1)
        row = rows[0]
        row["scheduled"] = row["interest"]/2
        row["extra"] = row["payment"]-row["scheduled"]
        if m.audit(rows,p):
            raise AssertionError("impossible principal allocation accepted")
        tests += 1
print(runs,"schedules passed including payoff period and allocation audit")
print(count,"Decimal row comparisons passed")
print(tests,"invalid allocations rejected")
