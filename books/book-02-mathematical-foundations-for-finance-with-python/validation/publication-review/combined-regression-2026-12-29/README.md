# Books 1 and 2 • Release regression on 29 December 2026

**Keep the current edition online.** No release-blocking defect surfaced in the checks below. The corrections concern Book 1 validation records and test expectations. No teaching content or deployed file changed in this review.

## Scope and reproducibility

The source trees matched the GitHub trees of [Book 1](https://github.com/sssamant21/python-financial-mathematics/commit/092653c7818d75ce2556479ebc9a5173648c2573), [Book 2](https://github.com/sssamant21/python-financial-mathematics/commit/76750a3b113ae4a95c8772e494270214cfadff64) and [Pages](https://github.com/sssamant21/python-financial-mathematics/commit/6e782103070a596a7535b93864a7e9e23535e79e). Local staging commits reconstructed from archives have different metadata. Use the links above for provenance.

## Regression results

- [Book 1 corrections and reruns](https://github.com/sssamant21/python-financial-mathematics/blob/d3262c1370ac16e51bdba8d8d0026e7968822a85/books/book-01-python-foundations-for-financial-mathematics/qa/book1-audit/REGRESSION-2026-12-29.md) account for stale hashes, the added two-root test in §17.14, refreshed Chapter 18 and 19 manifests and retries after timeouts. All 73 jobs passed after reconciliation. [Results](book1.csv) cover 322 sections and eight solution companions, 3,049 suite executions including repetitions and 7,038 benchmark records. Strict checks passed for 318 entries, seven produced expected teaching diagnostics and five had no code.
- [Book 2 replay](../final/replay.py) on Linux Python 3.12.16 met expectations for [658 jobs](book2.csv) including 215 section checkers. Section 1.14 deliberately demonstrates four passes, two failures and two invalid inputs. Its expected nonzero exit was checked. [Benchmarks](book2_benchmarks.json) passed 386 comparisons across 32 modules and 21 chapters. Strict mypy 2.5.0 covered [411 files](book2_types.json) plus 15 additional distinct checkers from the [Chapter 1 run](ch1_types.txt).
- Linux Python 3.12.16 and 3.13.5 compiled 1,192 Book 1 listings and 903 Book 2 Python files without warnings. Two §2.10 loop fragments used their supplied contexts. [Supplementary suites](supplement.csv) passed 936 checks per interpreter across reference passes 3–10 and coverage tests. Python 3.13.5 also passed [215 Book 2 checkers](check313.csv) and [271 Book 1 tests across 23 selected sections](book1_313.csv). The latter is a sample.
- [Cross-book comparisons](crossbook.py) exercised seven Book 1 suites and four Book 2 modules against independent calculations including 70-digit decimal arithmetic. All 513 cases agreed on [3.12](math12.txt) and [3.13](math13.txt) at absolute tolerance 1e-10 and relative tolerance 2e-12. Cases include rate conversion, discrete and continuous present and future values, annuities, NPV, two distinct roots and portfolio variance. These cases do not establish every theorem or input domain.

## Published pages and citations

[Live responses](live.csv) matched the deployed SHA-256 values for 602 HTML files, four assets and two directory URLs, all HTTP 200. [Static checks](site_results.txt) found no failures among 14,086 internal references including 5,026 fragments. Checks included language, viewport, title, main heading, main landmark, author, image alt text and duplicate IDs. Counts of 18,516 math elements, 922 tables and 2,222 preformatted blocks measure inventory only.

[Chromium results](browser.jsonl) on the matching local copy showed no horizontal page overflow at 320 pixels across 602 pages. Navigation round trips passed at 320 and 1280 pixels. Manual equation and table inspection, assistive technology testing, independent mathematical and editorial review, rights clearance and Windows regression remain outside this evidence. No formal accessibility certification is implied.

The [register](../claim-support/register.csv) matched 2,219 citation occurrences across 543 pages and 678 distinct URLs, excluding repository credits. Prior classifications comprise 1,404 scoped comparisons, 403 focused runtime checks, 349 lab contracts, 55 background references and eight bibliographic entries. This reconciliation carries forward those judgments. It does not independently re-prove every claim or validate every external fragment.

[Publisher requests](publishers.csv) stripped fragments and returned 568 HTTP 200 responses out of 571 destinations. Three HTTP 403 responses were separately readable through a web reader, so the original links were retained. They point to [SIAM GAIMME](https://www.siam.org/publications/reports/guidelines-for-assessment-and-instruction-in-mathematical-modeling-education/), [Johns Hopkins financial mathematics](https://engineering.jhu.edu/ams/research/financial-mathematics/) and [Goldberg on floating point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html).

## Repeat the checks

Run from this directory with A and B set to the absolute book roots and SITE set to the Pages root. Use disposable checkouts for the linked book runners. The environment included NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, pandas 2.2.3, openpyxl 3.1.5, SymPy 1.14.0 and statsmodels 0.14.6. The browser check uses Playwright and a Chromium executable (tested with 158.0.8127.0). The first command reconciles saved results offline.

~~~sh
python evidence.py
python compat.py "$A" "$B"
python crossbook.py "$A" "$B"
python check_sections.py "$B"
python check_samples.py "$A" ../claim-support/pass10_sections.csv
python site_audit.py "$SITE" ../claim-support/register.csv
python browser.py "$SITE" "$CHROMIUM"
python fetch_refs.py ../claim-support/register.csv /tmp/publisher-recheck.csv
~~~
