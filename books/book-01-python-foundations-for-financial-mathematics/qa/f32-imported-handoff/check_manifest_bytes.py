"""Replay the chapter's listing; compare its manifest with retained bytes."""
from pathlib import Path
import re, hashlib, tempfile, runpy
p = Path(__file__).resolve().parents[2] / 'chapter-19/19.14-chapter-project-financial-data-pipeline.md'
src = re.search(r'~~~python\n(.*?)~~~', p.read_text(), re.S)[1]
with tempfile.TemporaryDirectory() as d:
    module = Path(d, 'producer.py')
    module.write_text(src)
    ns = runpy.run_path(str(module))
    payload, manifest = ns['run_pipeline'](ns['example'](), '2026-01-07T12:00:00Z')
    retained = Path(d, 'output.json')
    retained.write_bytes(payload)
    assert hashlib.sha256(retained.read_bytes()).hexdigest() == manifest['output_sha256']
    assert hashlib.sha256(payload+b'\n').hexdigest() != manifest['output_sha256']
    print(len(payload), manifest['output_sha256'])
