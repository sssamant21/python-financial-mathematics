# V-402 — full Book 2 runtime after V-395–401

Executable source: `bec334a592ad6dfc73a85df4a9bf6356c8cd3041`. 697/697 Python files compiled, 429/429 check/test scripts passed; all 698 required blobs matched before and after execution. The separate [review replay](review-replay.log) covers the seven later Chapter 21 policy, allocation and account review scripts whose filenames do not match routine discovery. Those seven are excluded from the 429 count.

To reproduce in a checkout containing the source commit, run `OPENBLAS_NUM_THREADS=1 python runner.py`, then `python verify.py` from this directory. The compressed runtime record retains every path, compile result, script output, duration and status. The verifier reconstructs the manifest from Git. Run `sh replay-reviews.sh` against the pinned book source for the separate checks.

This is one candidate Linux environment. It does not establish supported-platform behavior, independent mathematical/editorial review, or release approval. All 38 selected coverage categories remain partial.

The two commands printed in Section 21.9 also ran verbatim from chapter-21/code. Both exited zero; the report wrote stdout only, while the reference checks wrote stderr only. These separate captures and worked-values.py check the five worked examples without importing the implementation; the conceptual exercises and manual review steps are not counted as executed tests.
