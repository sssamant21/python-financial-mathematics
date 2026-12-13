"""Duplicate names must not disappear during snapshot reconstruction."""
import hashlib,json,runpy
from pathlib import Path
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
rows=json.loads(h['raw'])
for index in range(3):
    objects=[json.dumps(r) for r in rows]
    objects[index]=objects[index].replace('{','{"close":"999",',1)
    raw=('['+','.join(objects)+']').encode()
    receipt={**h['receipts'][0],'snapshot_sha256':hashlib.sha256(raw).hexdigest()}
    pair=('['+','.join(objects[i] for i in ((0,2) if index==2 else (0,1)))+']').encode()
    for call in (lambda:h['h']['p']['run_pipeline'](pair,receipt['cutoff']),lambda:h['replay'](raw,receipt)):
        try: call()
        except ValueError as e: assert str(e)=='duplicate JSON key'
        else: raise AssertionError(('duplicate accepted',index))
print('Base, eligible and future duplicate keys rejected by source and replay')
