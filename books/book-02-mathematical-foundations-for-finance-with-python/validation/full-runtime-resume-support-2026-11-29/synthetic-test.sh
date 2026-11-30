#!/bin/sh
set -eu
d=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT
git -C "$t" init -q
p="$t/books/book-02-mathematical-foundations-for-finance-with-python/chapter-01"
mkdir -p "$p/data"
printf 'assert 2+2==4\n' > "$p/check_pass.py"
printf 'assert False\n' > "$p/check_fail.py"
printf '{}\n' > "$p/data/section-1.14-cases.json"
git -C "$t" add .
git -C "$t" -c user.name=QA -c user.email=qa@example.invalid commit -qm fixture
rc=0
python -B "$d/review.txt" "$t" "$(git -C "$t" rev-parse HEAD)" "$t/out" || rc=$?
test "$rc" = 1
python - "$t/out" <<'PY'
import json,sys
from pathlib import Path
p=Path(sys.argv[1])
a=json.loads((p/'partial.json').read_text());b=json.loads((p/'runtime.json').read_text())
assert len(a['scripts'])==len(b['scripts'])==2
assert sum(x['passed'] for x in a['scripts'])==1
assert not a['complete'] and not a['hashes_verified_after']
assert b['hashes_verified_after']
print('PASS partial retains 2 script results and correctly withholds final hash status')
PY
