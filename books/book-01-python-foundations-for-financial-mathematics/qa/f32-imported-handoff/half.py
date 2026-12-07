"""Inject a faulty FV result into the supplemental reader, not the manuscript."""
import contextlib,io,json,runpy,sys,tempfile
from pathlib import Path
from unittest.mock import patch
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'s.json'
    p.write_text(json.dumps(dict(opening=100,payments=[0],closing=[101],settlement=101)))
    import math
    for error in (s*x for s in (-1,1) for x in (math.nextafter(.5,0),.5,math.nextafter(.5,1))):
        for first in (True,False):
            results=iter((error,0.) if first else (0.,error))
            with patch.object(sys,'argv',[str(reader),str(p)]),patch.object(runpy,'run_path',return_value={'env':{'fv':lambda *_:next(results)}}),contextlib.redirect_stdout(io.StringIO()) as out,contextlib.redirect_stderr(io.StringIO()) as err:
                try:
                    exec(compile(reader.read_bytes(),str(reader),'exec'),{'__file__':str(reader)})
                except ValueError as exc:
                    assert abs(error)>=.5 and 'material FV' in str(exc) and not out.getvalue()
                else:
                    assert abs(error)<.5 and 'using exact cents' in err.getvalue()
                    assert out.getvalue().count('residual 0.000000000 cents')==2
print('12 half-cent cases passed')
