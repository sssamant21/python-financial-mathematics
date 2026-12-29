import json
from pathlib import Path

folder=Path(__file__).resolve().parent
rows=[json.loads(line) for line in (folder/'layout.jsonl').read_text().splitlines()]
pages=(folder/'paths').read_text().splitlines()
if len(pages)!=199 or len(rows)!=398 or {(r['file'],r['width']) for r in rows}!={(p,w) for p in pages for w in [320,1280]}:
    raise ValueError('incomplete layout check')
for row in rows:
    if row['errors'] or row['issues']:
        raise ValueError(row)
print('199 pages at 320 and 1280 CSS pixels passed')
