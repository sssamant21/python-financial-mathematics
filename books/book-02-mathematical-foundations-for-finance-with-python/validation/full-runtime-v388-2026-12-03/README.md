# V-388 — Full pinned runtime after V-384–V-387

Pinned executable source revision `377c6a08183ed174c84604a6fb37e78ce35395e1`. The runner staged and Git-blob-verified every Book 2 Python source plus the required Section 1.14 fixture, compiled all 681 Python paths, executed all 429 discovered `check_*.py`/`test_*.py` scripts with a 60-second per-script timeout, and verified all 682 pinned blobs again after execution. Results: 681/681 compilations and 429/429 scripts passed; exact before/after hashes, manifest and path sets pass. Candidate Linux runtime was 453.78 seconds on Python 3.12.16.

`runtime.json.gz` retains each compile result and each script's exit status, timeout state, duration, output byte hashes and captured text. `verify.py` independently reconstructed the manifest and exact path sets twice; both verifier logs are retained. V-388 supersedes V-383 as the latest complete full runtime and includes the executable/report changes through V-387.

The concurrent Book 1 receipt commit does not change the pinned Book 2 subtree. This is one candidate Linux environment and does not establish supported-platform behavior, mathematical/editorial correctness, independent review, model acceptance, release acceptance or canonical approval. COV-90 and all 38 selected categories remain partial; none closed. Next: continue substantive numerical/report/manuscript obligations.
