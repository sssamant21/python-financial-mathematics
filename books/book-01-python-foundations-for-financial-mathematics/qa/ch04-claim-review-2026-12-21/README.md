# Chapter 4 — selected source claims, scalar ownership and rendering review

Date: 2026-12-21. Starting main: `98d1e2f0441b18f6379abecc6bb6bbfc3101bc09`. [Baseline blob manifest](baseline-blobs.tsv) records 22 Git-verified files, including all 16 Chapter 4 Markdown inputs (14 sections, index, companion), the trackers, release scope, historical runner/evidence README and preceding chapter link target. This is a scoped assistant review.

## Finding F233 — scalar subclass acceptance violated the teaching ownership and domain contracts

Severity: medium (misleading validation and shared-state guarantees in instructional finance code). Owner: Book 1 QA/editorial workflow. Affected revision: starting main above. Disposition: resolved for the specified exact scalar contract.

The old Section 4.1–4.10 reference guards used subclass-inclusive isinstance checks for str, Decimal and, in two places, int. In otherwise valid synthetic inputs, a subclass could retain mutable attributes through returned records, supply overridden validation or comparison methods, or introduce nonstandard identity behavior. For example, editing a returned payment identifier's attached list mutated the input identifier's attached list; a Decimal subclass claiming finiteness let NaN through; a negative Decimal with overridden comparisons could pass a nonnegative quantity check. These are local object-contract examples, not an external security exploit.

[Initial check log](contracts-before.log): 61/104 passed, 43 failed (42 scalar rejection checks and one observed output-to-input mutation). The early examples already promised immutable scalar ownership or validated identity/domain behavior. The corrected listings check exact scalar types before value operations. The lab prose now explains this explicit policy and the fact that it excludes subclasses, including bool where an int is required. Existing accepted values (including signed amounts and zeros where appropriate), field schemas, nonblank versus unpadded ID policies, date-only policy, ordering and all normal-input expected outputs are unchanged. Sections 4.11–4.13 and the companion already used exact types and their listings are unchanged.

[Corrected contract log](contracts-after.log) and [final exact manuscript log](contracts-final.log): all 104 predicates passed. This is a small teaching contract for trusted Python objects. Container subclasses, custom key objects, hostile in-process code and upstream coercion are outside this claim; no arbitrary-object sandbox or broader F32 closure is asserted.

## Executed verification

Environment: Python 3.12.16, Linux, standard-library source; Pandoc 3.1.11.1 and lxml for static rendering. No production or external data; no new third-party runtime dependency.

| Evidence | Baseline | Corrected and final |
|---|---:|---:|
| Chapter 4 Python fences compiled | 64/64 | 64/64 |
| Native reference suites | 14/14 | 14/14 |
| Existing native method invocations | 101/101 | 101/101 |
| Holdings-manager demonstrations | 1/1 | 1/1 |
| Extracted directory compilation | 14/14 | 14/14 |
| Supplemental source predicates | 61/104 | 104/104 |

The [native runner](run_native.py) is the hash-verified historical Chapter 4 extraction driver (unchanged). It copies the exact unittest fences, supplies the exact project module to the companion, checks exit/status/count and rejects skips. The [fence compiler](check_fences.py) compiles every Python fence separately (it does not claim all fragments executed); ten complete reference fences changed, other fence hashes including the companion/project are identical.

- Starting: [native summary](native-before-summary.log), [raw output](native-before-all-checks.log), [operation JSON](native-before-results.json), [Python fence hashes](fences-before.json).
- Corrected implementation: [native summary](native-after-summary.log), [raw output](native-after-all-checks.log), [operation JSON](native-after-results.json).
- Final exact manuscript after prose edits: [native summary](native-final-summary.log), [raw output](native-final-all-checks.log), [operation JSON](native-final-results.json), [Python fence hashes](fences-after.json).

The [independent check driver](check_contracts.py) exercises exact modules produced by the native runner. Its 61 baseline passing checks include known signed Decimal values, order and duplicate preservation, independent hand-enumerated list/tuple results, reconciliation set differences, 24 permutations of tied value/ranking input with inclusive minimum and mixed currency exclusion, six cash-flow event permutations with shared leap-day dates, invalid excluded rows and datetime rejection, enrichment and an independently specified add/replace/remove final state. Four later-scope strict-scalar controls and companion threshold/grouping checks are included. The 43 initial failures are distinct scoped predicates, not 43 separate findings or native methods. All expected values are explicit fixtures or small enumerated results; no source function generates its own expected output. Reproduced method invocations do not add new historical unique methods or exercise/workflow records.

## Selected claims and answer alignment

Official documents retrieved 2026-12-21 support the Python language behavior; the finance schema and illustrative constraints are original instructional decisions, not standards imposed by Python.

| Section | Reviewed concept and supporting reference |
|---|---|
| 4.1–4.3 | Schema, signed Decimal amounts, date-only values and sequence ordering/multiplicity; [data structures](https://docs.python.org/3.12/tutorial/datastructures.html), [decimal](https://docs.python.org/3.12/library/decimal.html), [datetime](https://docs.python.org/3.12/library/datetime.html), [built-in functions](https://docs.python.org/3.12/library/functions.html#type). Exact scalar policy added; date-only existing checks retained. |
| 4.4–4.5 | Dictionary insertion order and duplicate-key loss, set membership and duplicate observations; [built-in types](https://docs.python.org/3.12/library/stdtypes.html). IDs remain case-sensitive and unnormalized. |
| 4.6–4.7 | Nested records, new containers, comprehensions and filtering; [copy](https://docs.python.org/3.12/library/copy.html) and [data structures](https://docs.python.org/3.12/tutorial/datastructures.html). Fresh containers alone do not imply deep immutable ownership. |
| 4.8 | Stable multi-key sort, in-place versus new list, inclusive threshold; [sorting techniques](https://docs.python.org/3.12/howto/sorting.html). Supplied values only, not a computed market valuation. |
| 4.9 | Exact calendar-day type, chronological and grouped views, repeated dates versus unique events; [datetime](https://docs.python.org/3.12/library/datetime.html). Dates are not contractual schedule generators or timestamps. |
| 4.10–4.12 | Catalog references, exact immutable scalar pairs, independent lookup/membership and copy semantics; [data model](https://docs.python.org/3.12/reference/datamodel.html), [copy](https://docs.python.org/3.12/library/copy.html), [built-in types](https://docs.python.org/3.12/library/stdtypes.html). |
| 4.13–4.14 | Holdings project and programming companion; [data structures](https://docs.python.org/3.12/tutorial/datastructures.html), [unittest](https://docs.python.org/3.12/library/unittest.html). Absolute replacement, immediate parent revision comparison and local-only operation remain explicitly scoped. |

Read the numbered companion's answer map alongside its prompts: the worked fixtures for duplicate-key loss, active IDs, inclusive minimum, repeated dates, snapshot and scenario sequence remain aligned with the strict scalar contract; project/companion source unchanged, with 10 and 13 native methods replayed. Conceptual time/ownership and production design answers are reviewed as explanations, not production implementations. Prior exercise and workflow reviews remain separate and intact.

## Static GFM rendering

All 16 Markdown inputs rendered to HTML5 using Pandoc GFM; source fence text and rendered DOM structure, headings, IDs, tables and local links checked. The initial local baseline lacked the Chapter 3 previous-section target ([incomplete fetch log](render-before-incomplete.log)); after verifying the actual Git blob this was resolved without a manuscript link correction. [Baseline](render-before.log), [final](render-after.log), and [candidate linked-target digest manifest](candidate-render-blobs.tsv). Final counts and structural findings are recorded in the final log. This is static checking, not browser, Kindle/print or accessibility certification or exhaustive external URL verification.

## Reproduction

From a checkout of the relevant source revision (new output directory required):

```bash
book=books/book-01-python-foundations-for-financial-mathematics
qa=$book/qa/ch04-claim-review-2026-12-21
python "$qa/run_native.py" "$book/chapter-04" /tmp/b1-ch04-current
python "$qa/check_contracts.py" /tmp/b1-ch04-current
python "$qa/check_fences.py" "$book/chapter-04"
python "$qa/check_render.py" "$book" "$qa/candidate-render-blobs.tsv"
```

For baseline reproduction check out the starting revision and use the baseline manifest; the supplemental checker is expected to fail on that source. Pandoc and lxml are required for rendering. The final candidate manifest includes the newly linked review README and other fetched targets.

## Remaining scope

Chapter 3 then Chapter 2 and Chapter 1 selected source and rendering reviews; remaining book-wide attribution, resolved dependency, integration and release reconciliation under V14 and related gates. Platform execution and external review remain deferred per [release scope](../RELEASE-SCOPE.md); broader F32 remains open. Historical mypy claims not re-executed here. No independent acceptance, publication approval, platform certification, production operation or copyright clearance is asserted.
