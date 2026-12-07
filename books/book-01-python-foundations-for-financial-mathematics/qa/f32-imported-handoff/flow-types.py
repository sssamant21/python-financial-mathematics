"""Mutate the FV list inside either FV call."""
import contextlib,io,json,runpy,sys,tempfile
from pathlib import Path
from unittest.mock import patch
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'s.json'
    p.write_text(json.dumps(dict(opening=100,payments=[0],closing=[101],settlement=101)))
    for level in range(3):
        for stop in (1,2):
            env={'__file__':str(reader)}
            calls=[]
            def fv(*args):
                calls.append(args)
                if len(calls)==stop: args[0][0]=(False,100.0)
                return 0.
            def inject(path): return {"env":{"fv":fv}}
            with patch.object(sys,'argv',[str(reader),str(p)]),patch.object(runpy,'run_path',inject),contextlib.redirect_stdout(io.StringIO()) as out:
                try: exec(compile(reader.read_bytes(),str(reader),'exec',optimize=level),env)
                except ValueError as e: assert str(e)=='FV arguments changed' and not out.getvalue()
                else: raise AssertionError(stop)
print('6 type substitutions rejected during valuation')
