"""Inject a faulty FV result into the supplemental reader, not the manuscript."""
import contextlib,io,json,runpy,sys,tempfile
from pathlib import Path
from unittest.mock import patch
reader=Path(__file__).with_name('file-settlement.py')
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'s.json'
    p.write_text(json.dumps(dict(opening=175,payments=[0],closing=[177],settlement=177)))
    import math
    for error in (math.nextafter(-.75,0),-.75,math.nextafter(-.75,-1),math.nextafter(.25,0),.25,math.nextafter(.25,1)):
        for first in (True,):
            results=iter((error,0.) if first else (0.,error))
            with patch.object(sys,'argv',[str(reader),str(p)]),patch.object(runpy,'run_path',return_value={'env':{'fv':lambda *_:next(results)}}),contextlib.redirect_stdout(io.StringIO()) as out,contextlib.redirect_stderr(io.StringIO()) as err:
                try:
                    exec(compile(reader.read_bytes(),str(reader),'exec'),{'__file__':str(reader)})
                except ValueError as exc:
                    assert (error<=-.75 or error>=.25) and 'material FV' in str(exc) and not out.getvalue()
                else:
                    assert -.75<error<.25 and 'using exact cents' in err.getvalue()
                    assert "residual -0.250000000 cents" in out.getvalue()
print('6 half-cent cases passed')
