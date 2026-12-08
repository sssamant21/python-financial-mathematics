import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for n in (12,60,120,360):
        m=n//2
        for rem in (49,):
            a=8000000000000000+rem
            b=3000000000000000+100-rem
            i=80000000000000+(rem==51)
            old=30000000000001
            payments=[0]+[i]*(m-1)+[a+i-b+1]+[old]*(m-1)
            balance=a
            closing=[]
            for pay in payments:
                balance-=pay
                units,cents=divmod(balance,100)
                balance+=units+int(cents>50 or (cents==50 and units%2))
                closing.append(balance)
            assert all(x>y for x,y in zip(closing[m:],closing[m+1:]))
            for payoff in (balance,b+old):
                path.write_text(json.dumps(dict(opening=a,payments=payments+[payoff],closing=closing+[0],settlement=0)))
                r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                if payoff!=balance:
                    assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
                else:
                    assert not r.returncode,r.stderr
                    want=a*q**(n+1)-sum(v*q**(n+1-k) for k,v in enumerate(payments+[payoff]))
                    assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith(f'month {n+1}: residual ')]==[round(float(want),9),0]
print('four declining schedules and four stale payoffs passed')
