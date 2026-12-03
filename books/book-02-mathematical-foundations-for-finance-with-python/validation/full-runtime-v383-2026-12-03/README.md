# V-383 — Full pinned runtime after V-380–V-382

Pinned executable source revision `7f17e881cd3374c2a4d000db277f125026cbc772`. The runner staged and Git-blob-verified every Book 2 Python source plus the required Section 1.14 fixture, compiled all 673 Python paths, executed all 429 discovered `check_*.py`/`test_*.py` scripts with a 60-second per-script timeout, and verified all 674 pinned blobs again after execution. Results: 673/673 compilations and 429/429 scripts passed; exact before/after hashes, manifest and path sets pass. Candidate Linux runtime was 452.09 seconds on Python 3.12.16.

`runtime.json.gz` retains each compile result and each script's exit status, timeout state, duration, output bytes and output hashes. `verify.py` independently reconstructed the manifest and exact path sets twice; both verifier logs are retained. V-383 supersedes V-379 as the latest complete full runtime and includes the executable/report changes through V-382.

The later Book 1-only validation commit does not change the pinned Book 2 subtree. This is one candidate Linux environment and does not establish supported-platform behavior, mathematical/editorial correctness, independent review, model acceptance, release acceptance or canonical approval. COV-90 and all 38 selected categories remain partial; none closed. Next: continue substantive report/manuscript obligations.
