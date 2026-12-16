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
    scaffold,=book.glob('chapter-21/21.03*')
    for lang,file in [('toml','pyproject.toml'),('markdown','README.md')]:
        content,=re.findall(chr(96)*3+lang+r'\n(.*?)^'+chr(96)*3,scaffold.read_text(),re.S|re.M)
        (root/file).write_text(content)
    out=root/'outside'; out.mkdir()
    subprocess.run([sys.executable,'-m','pip','wheel','--no-index','--no-deps','--no-build-isolation','-w',str(out),'.'],cwd=root,check=True)
    wheel,=out.glob('*.whl')
    subprocess.run([sys.executable,'-m','venv',str(root/'env')],check=True)
    py=root/'env/bin/python'
    subprocess.run([py,'-m','pip','install','--no-index','--no-deps',wheel],cwd=out,check=True)
    (root/'src').rename(root/'hidden-source')
    (root/'pipeline.py').rename(out/'pipeline.py')
    boot="import sys,financial_toolkit;from pathlib import Path;assert Path(financial_toolkit.__file__).resolve().is_relative_to(Path(sys.prefix));sys.path.insert(0,'.')\n"
    subprocess.run([py,'-I','-c',boot+bridge],cwd=out,check=True)
    guard=Path(__file__).with_name("wheel_loss_guard.py").read_text()
    subprocess.run([py,"-I","-c",boot+bridge+guard],cwd=out,check=True)
    supplemental=Path(__file__).with_name("wheel_two_intervals.py").read_text()
    subprocess.run([py,"-I","-c",boot+supplemental],cwd=out,check=True)
