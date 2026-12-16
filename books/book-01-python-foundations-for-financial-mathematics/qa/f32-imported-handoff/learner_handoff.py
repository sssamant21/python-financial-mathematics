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
    (tmp/'exercise.py').write_text("""import json
from fractions import Fraction
from pipeline import example,run_pipeline
from returns import linked_return
output,manifest=run_pipeline(example(),'2026-01-06T22:00:00Z')
text=json.loads(output)['simple_return']
assert Fraction(text)==Fraction(3,200)
rate=float(text)
assert linked_return([rate])==float(Fraction(3,200))
print('100 to 101.50: producer JSON and linked consumer both report 1.5%.')
""")
    subprocess.run([sys.executable,'-E','-s','exercise.py'],cwd=tmp,check=True)
