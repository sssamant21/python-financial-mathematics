# F32 — Shared evidence path and role schema

Source revision `764078c92e34f4d22e309670d1fe80e5598b0023`. The retained pre-schema manifest passes 7/14 predicates and fails the seven schema/path-resolution predicates. The corrected manifest passes 14/14 twice. It identifies the `book-01-evidence-artifact-v1` schema, uses repository-root-relative POSIX paths, registers four distinct evidence roles, rejects absolute or parent-traversal paths, and verifies the referenced bytes, sizes and SHA-256 digests.

The underlying exact-source Sections 7.01 and 10.10 review was also rerun twice: 15/15 supplemental predicates and all 20 native tests passed on each run. The schema does not change the source calculations or turn local evidence into independent review, platform validation, release acceptance or approval; those states remain pending.

Run `python -B review.py manifest.json` from this directory to repeat the schema check. Next: integrate the schema with a second independent evidence producer and test cross-batch discovery. F28, F32, F209 and F165 remain open.
