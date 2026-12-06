import contextlib,io,runpy,subprocess,sys
from pathlib import Path
from unittest.mock import patch
real=subprocess.check_output
for stop in (3,4,5,6):
    calls=[]
    def inject(cmd,**kw):
        calls.append(cmd)
        if len(calls)==stop: raise subprocess.CalledProcessError(7,cmd)
        return real(cmd,**kw)
    with patch.object(subprocess,'check_output',inject),contextlib.redirect_stdout(io.StringIO()) as out:
        try: runpy.run_path(str(Path(__file__).with_name('dated-adapter.py')))
        except subprocess.CalledProcessError as e:
            assert e.returncode==7 and not out.getvalue(),out.getvalue()
        else: raise AssertionError(stop)
print('four late failures blocked')
