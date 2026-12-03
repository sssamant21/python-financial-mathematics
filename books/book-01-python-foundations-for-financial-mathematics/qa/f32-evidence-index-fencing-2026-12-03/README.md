# F32 — Evidence-index fencing metadata and abandoned-temp recovery

Source revision `6efa4adbcf89495ed8f1c37369aef9a419d6c629`. The retained advisory-lock wrapper passes 9/15 predicates: append, idempotence and stale-base rejection work, but lock metadata has no schema or fencing token, abandoned writer temporary files remain, and an exception leaves metadata marked `held`.

The corrected candidate-Linux wrapper passes 15/15 twice. Each serialized attempt receives a monotonically increasing local fencing token, including exact-duplicate and rejected stale-base attempts; release metadata is written from a `finally` block. Before invoking the atomic writer while holding the lock, it removes only index-specific `.<name>.*.tmp` remnants and preserves unrelated temporary files. Exact Sections 7.01/10.10 were rerun twice with 15/15 supplemental predicates and all 20 native tests passing per run.

This is same-host local-filesystem evidence. The counter is metadata for detecting local attempt order, not a distributed lease or proof that a remote writer is fenced. It does not establish hostile-directory safety, network-filesystem behavior, independent review, release acceptance or approval. Next: signed/tamper-evident lock metadata and bounded recovery audit history. F28, F32, F209 and F165 remain open.
