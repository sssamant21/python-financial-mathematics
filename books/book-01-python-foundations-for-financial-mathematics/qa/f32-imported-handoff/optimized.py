"""Verify the adapter still checks both readers under optimization."""
from pathlib import Path
import contextlib,io,subprocess
from unittest.mock import patch
adapter=Path(__file__).with_name('dated-adapter.py')
real=subprocess.check_output
for level in (0,1,2):
    for fault in ('node','python',None):
        calls=[]
        def check(cmd,**kw):
            kind='node' if cmd[0]=='node' else 'python'
            calls.append(kind)
            result=real(cmd,**kw)
            if kind==fault:
                return '359' if kind=='node' else result.replace('-0.965000000','-0.964000000')
            return result
        with patch.object(subprocess,'check_output',check),contextlib.redirect_stdout(io.StringIO()) as out:
            try: exec(compile(adapter.read_bytes(),str(adapter),'exec',optimize=level),{'__file__':str(adapter)})
            except (ValueError,AssertionError):
                assert fault and fault in calls and not out.getvalue()
            else:
                assert not fault and calls==['node','python']*3 and len(out.getvalue().splitlines())==3,(level,fault,calls)
print('three optimization levels: six faults blocked, three complete reports')
