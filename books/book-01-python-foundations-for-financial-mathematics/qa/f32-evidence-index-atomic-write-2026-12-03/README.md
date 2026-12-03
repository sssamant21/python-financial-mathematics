# F32 — Atomic evidence-index write and stale-base detection

Source revision `ddfb407a892e39be267accadf911eb12da65da46`. The retained direct writer passes 10/12 predicates but fails to reject a stale expected digest and corrupts the target during a simulated interrupted write. The corrected writer passes 12/12 twice: it verifies the expected SHA-256 before update, preserves append-only conflict rules, writes and `fsync`s a same-directory temporary file, atomically replaces the index, and removes the temporary file on both success and failure.

The exact Sections 7.01/10.10 producer review was rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run. Exact duplicate updates remain byte-for-byte idempotent. This local filesystem evidence does not establish behavior on every filesystem, multi-host locking, signed history, independent review, release acceptance or approval.

Run `python -B review.py atomic_write.py` to repeat the contract. Next: multi-writer serialization/lock ownership and crash-recovery policy. F28, F32, F209 and F165 remain open.
