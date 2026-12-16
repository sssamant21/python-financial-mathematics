from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json,runpy
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
rows=json.loads(h['raw'])[:2]
rows[0]['close']=str(10**29)
for sign in (-1,1):
    for last in (2,3):
        k=10**27+last
        for digit in (4,5,6):
            rows[1]['close']=str(10**29+sign*(10*k+digit))
            raw=json.dumps(rows,sort_keys=True).encode()
            r=h['receipts'][0].copy()
            out,_=h['h']['p']['run_pipeline'](raw,r['cutoff'])
            r.update(snapshot_sha256=sha256(raw).hexdigest(),pair_sha256=sha256(raw).hexdigest(),output_sha256=sha256(out).hexdigest())
            expected=Fraction(sign*(k+int(digit>5 or (digit==5 and k%2))),10**28)
            assert h['replay'](raw,r)==expected
            print(sign,last,digit,'rounded coefficient',sign*(k+int(digit>5 or (digit==5 and k%2))))
