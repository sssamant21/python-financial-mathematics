import json, subprocess, sys, tempfile
from pathlib import Path
from fractions import Fraction
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'input.json'
    q=Fraction(101,100)
    for n in (12,60,120,360):
        m=n//2
        for rem in (51,):
            a=8000000000000000+rem
            b=3000000000000000+100-rem
            i=80000000000000+(rem==51)
            old=30000000000000
            payments=[0]+[i]*(m-1)+[a+i-b-2]+[old]*(m-1)
            balance=a
            closing=[]
            for pay in payments:
                balance-=pay
                units,cents=divmod(balance,100)
                balance+=units+int(cents>50 or (cents==50 and units%2))
                closing.append(balance)
            assert all(x<y for x,y in zip(closing[m:],closing[m+1:]))
            for k in (m+1,n-4):
                # Restore pre-interest principal b; subsequent interest-only payments keep it flat.
                catch=closing[k-1]-b
                assert catch>old+2
                first=old+(catch-old)//2
                principal=closing[k-1]-first
                interim=principal+round(Fraction(principal,100))
                delayed=[interim]
                for extra in (1, 0):
                    net=delayed[-1]-old-extra
                    delayed.append(net+round(Fraction(net,100)))
                catch=delayed[-1]-b
                assert catch != interim-b
                for payment in (catch,interim-b,catch+1):
                    flows=payments[:k]+[first,old+1,old,payment]+[old]*(n-k-4)+[b+old]
                    closes=closing[:k]+delayed+[b+old]*(n-k-3)+[0]
                    path.write_text(json.dumps(dict(opening=a,payments=flows,closing=closes,settlement=0)))
                    r=subprocess.run([sys.executable,'-B',str(reader),str(path)],capture_output=True,text=True)
                    if payment!=catch:
                        assert r.returncode and not r.stdout and 'invalid schedule close' in r.stderr
                    else:
                        assert not r.returncode,r.stderr
                        want=a*q**(n+1)-sum(v*q**(n+1-i) for i,v in enumerate(flows))
                        assert [float(x.split()[3]) for x in r.stdout.splitlines() if x.startswith(f'month {n+1}: residual ')]==[round(float(want),9),0]
print('eight prepaid delayed catch-ups and sixteen incorrect payments passed')
