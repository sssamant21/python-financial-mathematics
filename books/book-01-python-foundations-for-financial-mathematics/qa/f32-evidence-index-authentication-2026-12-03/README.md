# F32 — Keyed ownership authentication and bounded audit

Source revision `7f17e881cd3374c2a4d000db277f125026cbc772`. The retained unkeyed-integrity wrapper passes 9/18 predicates: it detects altered bytes but cannot authenticate an owner key or reject the wrong key identity.

The corrected candidate-Linux wrapper uses HMAC-SHA256 over canonical lock metadata and each bounded audit event. It records only a key identifier, never key material; wrong keys, mismatched key identifiers and altered ownership metadata reject before index mutation. The four retained audit events preserve an authenticated truncation anchor and include the stale-base failure. Corrected and repeat evidence passes all 18 predicates. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

The test key is an in-memory fixture, not a production credential. This evidence does not define key generation, secure storage, rotation, revocation, multi-host distribution, independent review, release acceptance or approval. Next: explicit key-rotation/revocation semantics or an external append-only audit sink. F28, F32, F209 and F165 remain open.
