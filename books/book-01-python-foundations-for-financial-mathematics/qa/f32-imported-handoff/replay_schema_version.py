"""The manifest schema revision is a strict integer independent of source identity."""
from pathlib import Path
import runpy
h=runpy.run_path(str(Path(__file__).with_name('asof_replay.py')))
for receipt in h['receipts']:
    for version in (None,True,1.0,'1',2):
        r=dict(receipt)
        if version is None: r.pop('schema_version',None)
        else: r['schema_version']=version
        try: h['replay'](h['raw'],r)
        except ValueError as exc: assert str(exc)=='manifest schema mismatch'
        else: raise AssertionError(('unverified version',version))
print('Ten absent, wrong-type or unknown schema versions rejected')
