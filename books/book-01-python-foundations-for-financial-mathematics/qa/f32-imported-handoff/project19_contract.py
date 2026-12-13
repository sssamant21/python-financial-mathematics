"""Execute §19.14 verbatim and independently reconcile its exported bytes."""
import hashlib,json,re,subprocess,sys,tempfile
from fractions import Fraction
from pathlib import Path
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.14-*.md')
code,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
with tempfile.TemporaryDirectory() as tmp:
    script=Path(tmp)/'pipeline.py'
    script.write_text(code)
    run=subprocess.run([sys.executable,'-B',str(script)],check=True,capture_output=True,text=True)
    assert 'Ran 12 tests' in run.stderr
ns={'__name__':'listing'}
exec(compile(code,str(doc),'exec'),ns)
ns['__listing_sha256__']=hashlib.sha256(code.encode('utf-8')).hexdigest()
raw=ns['example']()
cutoff='2026-01-06T22:00:00Z'
out,manifest=ns['run_pipeline'](raw,cutoff)
assert Fraction(json.loads(out)['simple_return'])==Fraction(3,200)
for key,data in [('input',raw),('output',out)]:
    assert manifest[key+'_sha256']==hashlib.sha256(data).hexdigest()
# Two otherwise valid §19.3 price records lack the project availability timestamp.
rows=json.loads(raw)
for row in rows: del row['available_at']
try: ns['run_pipeline'](json.dumps(rows).encode(),cutoff)
except ValueError: pass
else: raise AssertionError('missing availability accepted')
print('12 source tests; return, hashes and availability requirement verified')
