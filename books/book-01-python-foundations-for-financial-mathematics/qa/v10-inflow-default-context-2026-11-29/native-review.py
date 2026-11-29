from pathlib import Path
import re,tempfile,subprocess,sys
book=Path(__file__).resolve().parents[2]
def extract(n):
    p=next((book/'chapter-05').glob(f'5.{n}-*'));s=p.read_text()
    return re.findall(r'^\x60\x60\x60python\n(.*?)^\x60\x60\x60',s,re.M|re.S),re.findall(r'^\x60\x60\x60json\n(.*?)^\x60\x60\x60',s,re.M|re.S)
with tempfile.TemporaryDirectory() as t:
    root=Path(t);p,j=extract(11)
    for name,contents in [('research.py',p[0]),('test_research.py',p[1]),('inflows.json',j[0]),('settings.json',j[1])]:
        (root/name).write_text(contents)
    subprocess.run([sys.executable,'-B','-m','unittest','-v','test_research'],cwd=root,check=True)
with tempfile.TemporaryDirectory() as t:
    root=Path(t);p,j=extract(12);pkg=root/'financial_inflows';pkg.mkdir()
    for name,contents in [('__init__.py',p[0]),('core.py',p[1]),('cli.py',p[2]),('__main__.py',p[3])]:
        (pkg/name).write_text(contents)
    # Source API test suite, excluding installed-distribution metadata only.
    (root/'test_inflows.py').write_text(p[4])
    code='import unittest,test_inflows; s=unittest.TestSuite(test_inflows.InflowTests(n) for n in unittest.defaultTestLoader.getTestCaseNames(test_inflows.InflowTests) if n!="test_metadata"); r=unittest.TextTestRunner(verbosity=2).run(s); raise SystemExit(not r.wasSuccessful())'
    subprocess.run([sys.executable,'-B','-c',code],cwd=root,check=True)
