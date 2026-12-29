"""Run from the Book 1 directory after reviewing the chapter listings."""
import audit as a
import math, sys, types, itertools, tempfile, random
from pathlib import Path
from fractions import Fraction
from decimal import Decimal, localcontext
import pandas as pd

if not __debug__:
    raise RuntimeError("Run without -O")
for p in Path("chapter-07").rglob("7.*.md"):
    for block in a.blocks(p.read_text()):
        compile(block,str(p),"exec")
for n,key in [(15,'returns'),(16,'panel'),(17,'analyzer')]:
    blocks = a.code(7,n)
    if n==17:
        assert blocks[0].split('def panel(')[1].strip()==a.code(7,16)[-2].split('def panel(')[1].split('def fixture(')[0].strip()
    module = types.ModuleType(key)
    sys.modules[key] = module
    exec(blocks[-2],module.__dict__)

import returns, analyzer

def close(value, expected):
    assert math.isclose(value,expected,rel_tol=2e-13,abs_tol=0), (value,expected)

grid = pd.date_range("2026-01-01",periods=5,tz="UTC")
randomizer = random.Random(717)
with tempfile.TemporaryDirectory() as folder, localcontext() as ctx:
    ctx.prec=70
    path=Path(folder)/"prices.csv"
    def analyze(prices):
        lines=['time,asset,currency,price']
        for stamp,price in zip(grid,prices):
            if price is not None:
                lines.append(f"{stamp:%Y-%m-%dT%H:%M:%SZ},A,USD,{price}")
        path.write_text("\n".join(lines)+"\n",encoding="utf-8")
        return analyzer.analyze(path,('A',),grid[:len(prices)])
    for k in range(100):
        prices=randomizer.sample(range(10,5000),5)
        result=analyze(prices)
        transformed=returns.transform(pd.Series(prices,index=grid))
        for j in range(1,5):
            ratio=Fraction(prices[j],prices[j-1])
            expected=float(ratio-1)
            close(result['returns'].iloc[j,0],expected)
            close(transformed.simple_return.iloc[j],expected)
            close(transformed.log_return.iloc[j],float((Decimal(prices[j])/Decimal(prices[j-1])).ln()))
        endpoint=float(Fraction(prices[-1],prices[0])-1)
        close(result['summary'].at['A','endpoint_return'],endpoint)
        assert math.isclose(result['summary'].at['A','linked_return'],endpoint,abs_tol=1e-13,rel_tol=2e-13)
    print("100 complete paths, 400 interval checks with rational and Decimal references passed")
    for mask in itertools.product((False,True),repeat=5):
        if not any(mask):
            continue
        values=[100+i if present else None for i,present in enumerate(mask)]
        result=analyze(values)
        known=[False]+[a0 and b for a0,b in zip(mask,mask[1:])]
        assert result['returns']['A'].notna().tolist()==known
        assert result['coverage']['complete_interval'].tolist()==known
        assert result['rolling_mean_2']['A'].notna().tolist()==[False]+[x and y for x,y in zip(known,known[1:])]
        assert pd.notna(result['summary'].at['A','linked_return'])==all(mask)
        assert pd.notna(result['summary'].at['A','endpoint_return'])==(mask[0] and mask[-1])
    print('31 nonempty observation masks passed')
    for start,end in [(10**16,10**16+2),(10**16+2,10**16)]:
        res=analyze([start,end])
        exact=float(Fraction(end,start)-1)
        close(res['summary'].at['A','linked_return'],exact)
        close(res['summary'].at['A','endpoint_return'],exact)
        transformed=returns.transform(pd.Series([start,end],index=grid[:2]))
        close(transformed.log_return.iloc[1],float((Decimal(end)/Decimal(start)).ln()))
    for digits in range(2,16):
        res=analyze(['1','0.'+'0'*(digits-1)+'1','1'])
        assert abs(res['summary'].at['A','linked_return'])<1e-13
    print('Two adjacent-price directions and 14 decline/recovery paths passed')
