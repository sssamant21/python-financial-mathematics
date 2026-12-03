# F32 — Multi-writer index lock ownership and crash recovery

Source revision `a1600f73948720731ecf83b19ed5cdfe24661959`. The retained metadata-only lock passes 10/12 predicates but allows a live contender to enter and change index bytes. The corrected Linux advisory-lock wrapper passes 12/12 twice: it records the current owner, times out a competing process without mutation, preserves the expected-digest check, and releases the kernel lock when a holder exits without running cleanup.

The crash case deliberately terminates a child while its metadata says `held`; a recovery owner then acquires the kernel-released lock, appends atomically, and records `released`. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

This is same-host candidate-Linux `flock` evidence. It does not establish network-filesystem semantics, distributed locking, lease fencing, signed ownership, external review, release acceptance or approval. Run `python -B review.py locked_write.py` to repeat it. Next: lock metadata integrity/fencing token and abandoned temporary-file recovery. F28, F32, F209 and F165 remain open.
