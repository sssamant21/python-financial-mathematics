"""Supplemental source-level checks; never claims the installed package gate passed."""
import os
from pathlib import Path
import sys
import unittest
folder=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(folder/'src'))
sys.path.insert(0,str(folder/'tests'))
os.environ['PYTHONPATH']=str(folder/'src')
os.environ['PYTHONDONTWRITEBYTECODE']='1'
import test_inflows
def flatten(s):
    for x in s:
        if isinstance(x,unittest.TestSuite): yield from flatten(x)
        else: yield x
tests=list(flatten(unittest.defaultTestLoader.loadTestsFromModule(test_inflows)))
installed_only={'test_metadata','test_quiet_import','test_invalid_cli_has_no_report','test_absolute_external_cli_paths'}
omitted=[t.id() for t in tests if t.id().rsplit('.',1)[-1] in installed_only]
assert len(tests)==12 and len(omitted)==4
print('Source imports only; omitted installed-metadata and isolated interpreter tests:',omitted,flush=True)
r=unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(t for t in tests if t.id() not in omitted))
sys.exit(not r.wasSuccessful())
