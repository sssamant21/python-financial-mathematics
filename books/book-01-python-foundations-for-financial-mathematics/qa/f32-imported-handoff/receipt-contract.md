# Replaying the two retained decisions

Run `python -B asof_replay.py` from this directory to replay the [snapshot](replay-snapshot.json) against both [receipts](replay-receipts.json). The chapter listing takes a pair; the supplemental selector constructs that pair from the snapshot. At the first cutoff the eligible close is 101.50 on a base of 100; at the second it is 102.00. The expected simple returns are 3/200 and 1/50.

| Receipt field | What is checked |
|---|---|
| policy | Named first-base/latest-eligible-unique policy. |
| cutoff | Offset-aware instant used in selection and passed to the listing. |
| snapshot_sha256 | SHA-256 of original snapshot bytes, before decoding. |
| selector_sha256 | SHA-256 of the supplemental selector module. |
| listing_sha256 | SHA-256 of the UTF-8 source text extracted from the chapter fence and executed. |
| pair_sha256 | Manifest input_sha256: serialized selected pair, not the original snapshot. |
| output_sha256 | Manifest output_sha256: resulting output bytes. |
| record_count | Manifest record_count: strict integer count of selected records. |
| decision_utc | Manifest decision_utc: canonical UTC rendering of the cutoff. |
| schema_version | Manifest schema_version: integer data-contract revision, independent of code identity. |
| reported_environment | With match_environment=True, compare python_version, decimal_precision and rounding against the manifest. Default replay does not assert environment equality. |

Run `python -B replay_environment.py` for environment checks and `python -B receipt_fields.py` for field coverage. These checks establish consistency of the retained fixture, not provider authenticity, independent review or cross-platform acceptance.
