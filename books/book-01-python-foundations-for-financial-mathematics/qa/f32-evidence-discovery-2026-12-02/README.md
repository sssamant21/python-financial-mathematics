# F32 — Multi-producer evidence discovery

Source revision `6b7e98b749fc126ce9b964a748447e8dd60003d4`. The retained one-producer index passes 13/15 predicates and fails the required producer/artifact counts. The corrected index discovers two distinct schema-conformant producers and passes 15/15 twice. It resolves eight unique repository-relative artifacts, verifies all byte sizes and SHA-256 digests, checks the complete four-role set for each producer, and keeps review and approval pending.

The second producer is the independently scoped V11 Decimal-context batch for Sections 12.16, 12.17, 13.03, 13.04, 13.05, 13.06 and 13.08. Its exact-source checker was rerun twice with 28/28 context cases and 84 native tests passing per run. This discovery index does not merge the producers' scopes or turn local execution into independent review, supported-platform validation, release acceptance or approval.

Run `python -B review.py index.json` to repeat discovery. Next: define append-only index update/conflict behavior and reject duplicate producer revisions. F28, F32, F209 and F165 remain open.
