"""Probe the unmodified manuscript listings with and without a fixture argument."""
from pathlib import Path
import re, subprocess, sys, tempfile
root = Path(__file__).resolve().parents[2]
fixture = Path(__file__).with_name('tied-schedule.json').resolve()
assert fixture.is_file()
with tempfile.TemporaryDirectory() as tmp:
    for section in ('chapter-02/2.12-', 'chapter-10/10.10-'):
        document, = root.glob(section+'*.md')
        code, = re.findall(r'^```python\n(.*?)^```', document.read_text(), re.M|re.S)
        script = Path(tmp)/'listing.py'
        script.write_text(code)
        def run(*args):
            return subprocess.run([sys.executable,'-B',str(script),*args],cwd=tmp,capture_output=True,text=True)
        base, probe = run(), run(str(fixture))
        assert base.returncode == 0 and base.stdout
        if section.startswith('chapter-02'):
            assert probe.returncode == 0 and probe.stdout == base.stdout
        else:
            assert probe.returncode != 0 and 'unittest.loader._FailedTest' in probe.stderr
        print(section, 'baseline', base.returncode, 'fixture', probe.returncode)
