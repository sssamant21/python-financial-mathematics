# Candidate Linux runtime • 930684b31345664c7c29ca0e1bf43f40e86753dc

From a clean detached checkout at that pin run
`python -B books/book-02*/validation/full-runtime-v415/replay.py /tmp/runtime.json.gz`.
[Recorded outputs and environment](runtime.json.gz): 737 required blobs matched before and after, clean exit tree. Run python -B on [verify.py](verify.py) here with pin available to compare against git ls-tree: [736 compiled, 431/431 passed](verification.txt).
Separately run python -B on quadratic-cancellation/{energy-underflow,energy-overflow,tied-directions}.py under validation at the pin ([outputs](supplemental.log)). These probes do not increase discovery totals. No platform matrix, manuscript acceptance or independent approval.
