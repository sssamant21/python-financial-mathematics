"""Copy the two manuscript listings into an empty directory, then run the bridge."""
import re,sys,subprocess,tempfile
from pathlib import Path
book=Path(__file__).resolve().parents[2]
with tempfile.TemporaryDirectory() as folder:
    tmp=Path(folder)
    for pattern,fence,marker,name in [('chapter-19/19.14*','~~~','def run_pipeline','pipeline'),('chapter-21/21.09*',chr(96)*3,'def linked_return','returns')]:
        doc,=book.glob(pattern)
        listing,=[x for x in re.findall('^'+fence+'python\n(.*?)^'+fence,doc.read_text(),re.M|re.S) if marker in x]
        (tmp/(name+'.py')).write_text(listing)
    bridge,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
    (tmp/'exercise.py').write_text(bridge)
    subprocess.run([sys.executable,'-E','-s','exercise.py'],cwd=tmp,check=True)
