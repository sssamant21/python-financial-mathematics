# F32 — Tamper-evident lock metadata and bounded recovery audit

Source revision `609b9a5343864b4fbc5d12f4342f15744dfeefef`. The retained fenced wrapper passes 11/18 predicates, including the existing append, idempotence, stale-base, token and release checks, but has no metadata seal or bounded audit journal.

The corrected candidate-Linux wrapper seals canonical lock metadata with SHA-256, rejects altered sealed metadata before invoking the index writer, and records every acquired attempt in a hash-chained audit journal. The journal retains four events and an explicit digest anchor for truncated history; the retained chain includes a rejected stale-base attempt. Corrected and repeat evidence passes all 18 predicates. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

This detects accidental or unauthenticated local modification; an unkeyed digest is not a digital signature and cannot resist an attacker who can rewrite both content and hashes. Bounded history deliberately omits older event bodies. This does not establish distributed fencing, hostile-filesystem safety, independent review, release acceptance or approval. Next: keyed/signature ownership policy or an external append-only audit sink. F28, F32, F209 and F165 remain open.
