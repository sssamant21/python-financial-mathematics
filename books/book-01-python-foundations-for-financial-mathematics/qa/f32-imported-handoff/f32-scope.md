# F32 integration handoff audit

Source reviewed: 184c3c4b80b16843f350c368c25f9c44348c2e6a. The [original F32 review](../shared-input-f32-review/README.md) separates typed scenario inputs from external parsing, units, Decimal settings and resource limits.

| Criterion | Evidence and remaining limit |
|---|---|
| External parsing and provenance | The [receipt contract](receipt-contract.md) covers a particular JSON snapshot and two decisions. It does not define a parser for arbitrary scenario inputs. |
| Currency and units | The §19.14 listing admits USD unadjusted closes; the §21.9 consumer takes numeric returns. Instrument, dates and units must be checked before dropping the metadata. No currency conversion is established. |
| Numeric context and integration | The [range probe](handoff_range.py) executes both listings through the supplemental interval adapter. The producer preserved 1e-330 while the adapter originally delivered zero. It now rejects that transfer; 1e-300 passes. Ordinary rounding is still possible. |
| Resource and platform limits | Neither these finite fixtures nor the earlier typed-input tests establish arbitrary coefficient size, input size, notebook compatibility or independent acceptance. |

Run the range probe with python -B. F32 remains open beyond these specific interfaces; F28 remains separate.
