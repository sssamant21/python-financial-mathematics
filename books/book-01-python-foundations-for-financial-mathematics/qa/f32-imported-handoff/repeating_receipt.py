from decimal import localcontext, Inexact, ROUND_CEILING, ROUND_FLOOR
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json, runpy
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
rows=json.loads(h['raw'])[:2]
rows[0]['close']='3'
for price, rounded in [('4',(10**28-1)//3),('5',(2*10**28+1)//3)]:
    rows[1]['close']=price
    raw=json.dumps(rows,sort_keys=True).encode()
    receipt=h['receipts'][0].copy()
    output,_=h['h']['p']['run_pipeline'](raw,receipt['cutoff'])
    receipt.update(snapshot_sha256=sha256(raw).hexdigest(),pair_sha256=sha256(raw).hexdigest(),output_sha256=sha256(output).hexdigest())
    for mode in (ROUND_CEILING,ROUND_FLOOR):
        with localcontext() as ctx:
            ctx.prec=1; ctx.rounding=mode; ctx.traps[Inexact]=True; ctx.clear_flags()
            got=h['replay'](raw,receipt)
            assert got==Fraction(rounded,10**28) and not any(ctx.flags.values())
            print(price,mode,got)
