# F32 — Evidence-index key rotation and revocation semantics

Source revision `9e7c8eababb8dfa81700b0d9095e30aaf69aeb8c`. The retained single-key wrapper passes 7/16 predicates; it authenticates one key identity but cannot rotate metadata or distinguish revoked and unknown historical keys.

The corrected candidate-Linux wrapper verifies current metadata with its recorded key, then signs new metadata and audit events with the selected active key. A rotation from `qa-key-01` to `qa-key-02` preserves index bytes and advances the fencing token. Revoked active keys, metadata signed by a now-revoked key, and unknown historical keys reject before mutation; the mixed-key audit chain verifies with the supplied keyring. Corrected and repeat evidence passes all 16 predicates. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

The policy requires rotation before revoking the current metadata key. Test keys are in-memory fixtures, not credentials. This does not define secure storage, authority for rotation, compromise recovery, multi-host distribution, independent review, release acceptance or approval. Next: rotation authorization/compromise-recovery policy or an external append-only audit sink. F28, F32, F209 and F165 remain open.
