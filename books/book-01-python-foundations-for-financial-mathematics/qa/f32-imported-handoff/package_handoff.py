"""Run the published bridge with the teaching package's public export."""
import re,sys,tempfile,subprocess
from pathlib import Path
book=Path(__file__).resolve().parents[2]
def blocks(pattern,fence):
    doc,=book.glob(pattern)
    return re.findall('^'+fence+'python\n(.*?)^'+fence,doc.read_text(),re.M|re.S)
with tempfile.TemporaryDirectory() as folder:
    root=Path(folder); pkg=root/'src/financial_toolkit';pkg.mkdir(parents=True)
    for n,name in enumerate(('time_value','cashflows','loans','bonds','returns'),5):
        code=blocks(f'chapter-21/21.{n:02}*',chr(96)*3)
        (pkg/(name+'.py')).write_text(code[0])
    (pkg/'__init__.py').write_text(code[1])
    source,=blocks('chapter-19/19.14*','~~~')
    (root/'pipeline.py').write_text(source)
    bridge,=blocks('chapter-21/21.09*','~~~')
    assert bridge.count('from returns import linked_return')==1
    bridge=bridge.replace('from returns import linked_return','from financial_toolkit import linked_return')
    boot="import sys;sys.path[:0]=['src','.']\n"
    subprocess.run([sys.executable,'-I','-c',boot+bridge],cwd=root,check=True)
