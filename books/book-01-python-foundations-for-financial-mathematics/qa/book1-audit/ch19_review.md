# Chapter 19 · Financial data engineering foundations · 23 December 2026

**Scoped review based on a020c01. Release on hold.** The [manifest](ch19_manifest.txt) pins all 15 reviewed sections. This pass covers selected claims, 18 executable listings and synthetic data. It leaves independent acceptance, live-provider integration, platform and accessibility verification open. It does not establish real feed accuracy, market calendar coverage or suitability for trading.

## Findings and corrections

In 19.4, saving an Excel error in A2 of the example workbook yielded a parsed record with instrument "#N/A". The old reader rejected formulas but accepted this nonempty error string. The revised reader checks the cell type before extracting identifiers. A regression test uses a saved workbook. Across seven spreadsheet error codes and five positions, the reader rejected all 35 cases. A plain text identifier can still be invalid. Verifying instrument identity requires reference data.

In 19.13, the delay exercise now distinguishes ingestion after the decision from ingestion exactly at the decision. The code includes equality. In 54 comparisons, both publication and ingestion varied by −1, 0 or +1 microsecond relative to the cutoff. The tests also varied input order and the UTC offset (−04:00, UTC or +05:30). Only a revision satisfying both cutoffs displaced the original 100 with 105. These tests isolate eligibility. They do not enforce publication before ingestion or validate vendor timestamps.

In 19.15, the demonstration now has six tests and a reusable function. For prices 100 and 101.50 the simple return is 0.015. An increase of 10⁻⁴⁰ from 100 has return 10⁻⁴². Rounding the gross ratio at 28 digits before subtracting one loses that change. Both 19.14 and 19.15 agreed with a 160-digit ratio rounded after subtraction for all 64 ordered price pairs, even with caller precision set to three. This finite grid does not establish correct rounding for arbitrary inputs. Both examples require positive closes and modest input sizes.

## Section evidence

| Section | Selected checks and boundaries |
|---|---|
| 19.1 | Source and format distinctions, record identity, return comparison with 13.2. |
| 19.2 | Synthetic CSV input, writer round trip, schema and price validation. |
| 19.3 | JSON types, duplicate keys and nonfinite constants. |
| 19.4 | Workbook dimensions, date-only contract, formulas and Excel error types. |
| 19.5 | Mock page order, cursor failures and page limit. No external provider requests. |
| 19.6 | Accepted and rejected row reconciliation, including duplicate and invalid rows. |
| 19.7 | Schema, key uniqueness and monetary fields. A valid schema alone cannot establish price comparability. |
| 19.8 | Missing key, null, empty, source sentinel, malformed, nonfinite and nonpositive values. |
| 19.9 | Fall-back offsets, invalid calendars and comparison with 15.13. |
| 19.10 | Exact unit divisors, USD half-even rounding, FX direction and inverse quote. |
| 19.11 | Missingness uses submitted rows. Empty input has no defined missing rate. |
| 19.12 | Digest replay, caller precision and tiny returns. Byte identity alone cannot establish data quality. |
| 19.13 | Delayed releases, revision order and equal publication times. |
| 19.14 | Two-record USD pipeline, hashes, duplicate JSON keys, date order and one-microsecond delay. |
| 19.15 | Positive-price contract, gain, loss, flat, tiny movement, invalid inputs and caller precision. |

## Reproduction

Run on trusted text from the Book 1 root. Environment used Python 3.12.16, mypy 2.5.0, openpyxl 3.1.5, types-openpyxl 3.1.5.20261220 and Pandoc 3.1.11.1.

~~~sh
export PYTHONUSERBASE=$(python -m site --user-base)
q=qa/book1-audit
python "$q/financial_data_review.py"
python "$q/financial_data_checks.py"
python "$q/ch19_record.py"
python "$q/ch19_replay.py"
python "$q/ch19_edges.py"
~~~

The [execution log](financial_data.log) records 165 passing tests and 15 strict type checks. The [replay](ch19_replay.json) records all 18 Python blocks with synthetic CSV and workbook fixtures where needed. The [254 benchmarks](financial_data_checks.csv) and [217 additional checks](ch19_edges.csv) are separate from the embedded tests. See the [additional check code](ch19_edges.py).

The [source map](ch19_sources.tsv) groups 16 retrieved pages by section. Selected comparisons covered Python CSV newline handling, JSON pair hooks, zoneinfo fold, openpyxl timezone limits, read-only dimensions and error cell types, and scikit-learn's training-only preprocessing guidance. The openpyxl documentation displayed 3.1.3. The workbook tests ran on 3.1.5. Retrieval does not establish every citation or exercise claim.
