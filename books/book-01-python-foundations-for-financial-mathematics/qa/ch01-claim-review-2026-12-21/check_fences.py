"""Compile each exact Python fence and record its identity, without executing fragments."""
import hashlib
import json
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()
fences=[]
for p in sorted(root.rglob('*.md')):
    for index, m in enumerate(re.finditer(r'(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1[ \t]*$',p.read_text()),1):
        code=m.group(2)
        compile(code,f'{p.name}:{index}','exec')
        fences.append({'path':str(p.relative_to(root)), 'index':index, 'sha256':hashlib.sha256(code.encode()).hexdigest()})
print(json.dumps(fences,indent=2))
