"""A fixture for one price series cannot mix series, even in an unused revision."""
import hashlib,json,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for index in (1,2):
    for field,value in [('instrument','OTHER'),('currency','EUR'),('price_type','adjusted_close')]:
        rows=json.loads(h['raw'])
        rows[index][field]=value
        raw=json.dumps(rows).encode()
        # Pick the cutoff at which the changed revision is not selected.
        r={**h['receipts'][2-index],'snapshot_sha256':hashlib.sha256(raw).hexdigest()}
        try: h['replay'](raw,r)
        except ValueError as exc: assert str(exc)=='mixed price series'
        else: raise AssertionError((index,field,'unused foreign revision accepted'))
print('Six unused revisions with mismatched series keys rejected')
