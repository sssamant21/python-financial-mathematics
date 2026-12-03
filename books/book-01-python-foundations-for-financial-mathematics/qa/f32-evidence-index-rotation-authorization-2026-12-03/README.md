# F32 — Rotation authorization and compromise recovery

Source revision `2b51745f3b6a751388f96f2b9ef9a4a1fa1c7d17`. The retained rotation wrapper passes 8/16 predicates: it can change active keys but has no dual-key authorization record or dedicated compromise-recovery authority.

The corrected candidate-Linux wrapper requires old-key and new-key HMAC authorization for a normal rotation. If current metadata uses a revoked key, it instead requires a compromise-scoped record authenticated by the new key and a distinct recovery authority. Missing or one-sided authorization rejects before mutation; successful normal and recovery transitions preserve index bytes and record their authorization identifiers in sealed metadata and audit events. Corrected and repeat evidence passes all 16 predicates. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

Keys and recovery authority are in-memory test fixtures. This does not define human authorization, secure key custody, quorum policy, replay prevention across hosts, independent review, release acceptance or approval. Next: authorization replay/expiry controls or an external append-only audit sink. F28, F32, F209 and F165 remain open.
