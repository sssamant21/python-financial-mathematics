Full Book 2 runtime snapshot for source commit b78d1543fb98a564850f02d361c54018546a3f8a.

From a clean detached checkout of that commit, run the [runtime runner](../full-runtime-v415/replay.py) from the repository root with an absolute output gzip path outside the checkout. It compiles all discovered Book 2 Python sources and runs check_/test_ scripts, saving process output, environment and the source/fixture manifest. From the evidence checkout run [verify.py](verify.py) to reconcile the [record](runtime.json.gz) with the pinned Git tree. See [verified counts](verification.txt).

Seven additional scripts (optimum161, residual161, weighted161, quadratic161, saddle162, coupled162, calibration162 in validation/) were run explicitly with python -B from the same pinned checkout; [output](supplemental.log). These seven are separate from discovery counts. One local environment, not independent review, exhaustive manuscript execution or cross-platform acceptance.
