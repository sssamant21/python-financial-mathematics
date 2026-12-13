"""Check key presence, type and nonblank contents independently of series equality."""
import hashlib,json,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for idx in (0,1,2):
    for field in ('instrument','currency','price_type'):
        for value in (None,False,'  '):
            rows=json.loads(h['raw'])
            if value is None: del rows[idx][field]
            else: rows[idx][field]=value
            raw=json.dumps(rows).encode()
            receipt={**h['receipts'][0],'snapshot_sha256':hashlib.sha256(raw).hexdigest()}
            try: h['replay'](raw,receipt)
            except ValueError as e: assert str(e)=='invalid price series key'
            else: raise AssertionError((idx,field,value))
print('27 malformed identity cases rejected at schema check')
