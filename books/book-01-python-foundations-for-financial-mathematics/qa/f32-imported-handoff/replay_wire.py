"""The supplemental handoff takes original UTF-8 JSON array bytes before selection."""
from pathlib import Path
import runpy
from unittest.mock import patch
s=runpy.run_path(str(Path(__file__).with_name('revision_replay.py')))
raw=s['raw']
for bad in (raw.decode().encode('utf-16'),raw.decode().encode('utf-32'),raw.decode(),b'{}',b'null',b'1',b'"text"',b'\xff'):
    with patch.dict(s['ctx'],select=lambda *_: (_ for _ in ()).throw(AssertionError('selection attempted'))):
        try: s['replay'](bad,s['ctx']['cutoff'])
        except ValueError: pass
        else: raise AssertionError('unsupported wire input accepted')
assert s['replay'](raw,s['ctx']['cutoff'])==s['early']
print('Eight invalid wire inputs rejected before selection; original bytes replayed')
