"""Inject after input validation at the reader's helper-loading boundary."""
import contextlib,io,json,runpy,sys,tempfile
from pathlib import Path
from unittest.mock import patch
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'s.json'
    p.write_text(json.dumps(dict(opening=100,payments=[0],closing=[101],settlement=101)))
    for level in range(3):
        for pay in (100,):
            env={'__file__':str(reader)}
            def inject(path):
                env['x'].update(payments=[pay],closing=[0],settlement=0)
                return {'env':{'fv':lambda *_:0.}}
            with patch.object(sys,'argv',[str(reader),str(p)]),patch.object(runpy,'run_path',inject),contextlib.redirect_stdout(io.StringIO()) as out:
                try: exec(compile(reader.read_bytes(),str(reader),'exec',optimize=level),env)
                except ValueError as e: assert str(e)=='validated schedule changed' and not out.getvalue()
                else: raise AssertionError(pay)
print('3 coordinated mutations rejected before valuation')
