"""Inject a faulty FV result into the supplemental reader, not the manuscript."""
import contextlib,io,json,runpy,sys,tempfile
from pathlib import Path
from unittest.mock import patch
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'s.json'
    p.write_text(json.dumps(dict(opening=100,payments=[0],closing=[101],settlement=101)))
    for error in (.5,-.5,1.,float('nan'),float('inf')):
        results=iter((0.,error))
        with patch.object(sys,'argv',[str(reader),str(p)]),patch.object(runpy,'run_path',return_value={'env':{'fv':lambda *_:next(results)}}),contextlib.redirect_stdout(io.StringIO()) as out:
            try: exec(compile(reader.read_bytes(),str(reader),'exec'),{'__file__':str(reader)})
            except ValueError as exc: assert 'material' in str(exc) and not out.getvalue()
            else: raise AssertionError(error)
print('five second-pass errors blocked')
