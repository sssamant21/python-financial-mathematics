# F32 — Evidence artifact-manifest linkage

Source revision `836da75b94d3a1ec710fef4ea8d3076ab4c4e1c3`. The copied exact-source review retains a 13/15 baseline, a 15/15 corrected run and a 15/15 repeat; each run also passes all 20 native Section 7.01/10.10 tests. Run `python -B manifest.py` to verify the artifact manifest.

`manifest.json` assigns distinct roles to the initial failure, corrected rerun, repeat rerun and runnable checker; records byte sizes and SHA-256 digests; links the stable initial/corrected run IDs; and keeps independent review and approval pending. The manifest checker passes 10/10 twice and verifies every recorded file against current bytes.

This is local integrity/linkage evidence, not a signed manifest, timestamp authority, immutable storage or external acceptance. Sources are unchanged. Next: shared evidence path/role schema integration. F28, F32, F209 and F165 remain open.
