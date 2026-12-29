# Book 1 regression · 23 December 2026

**Passed the automated checks on all 21 chapters. Release remains on hold.** The [reviewed revision](https://github.com/sssamant21/python-financial-mathematics/commit/3d5ff98c67752705f8f6250184fa32239fa1e076) is the manuscript baseline. This checkpoint changes only Book 1 QA files.

## Unit coverage

All 45 [assessments](unit_coverage_queue.csv) have a named [test](test_foundation_coverage.py), source blob, scope and [result](foundation_coverage.log).

| Chapter | Selected code checks | Exercise mapping | Pending |
|---|---:|---:|---:|
| 1 | 14 | 0 | 0 |
| 2 | 14 | 0 | 0 |
| 3 | 12 | 1 | 0 |
| 4 | 1 | 0 | 0 |
| 5 | 3 | 0 | 0 |

Section 3.15 contains no Python. Its 20 exercise numbers match the solution headings. Seven tests in the companion passed within Chapter 3's 31 executions. Matching numbers alone cannot establish solution correctness. Section 4.14 also exercises executable examples, including nested mutation and the 15.5-unit holdings total. Sections 5.6–5.8 have argument or path checks plus separate offline lab runs.

In 3.1, discounting 144 at 20% for two periods gives 100 exactly by division. The listing rounds a repeating reciprocal at 28 significant digits. The check permits an absolute difference of 1e-25 for this input, covering the observed 1e-26 rounding difference.

The [tracker](sections.csv) now records 281 suite passes, 44 external passes and five companion pointers. External checks stay separate from tests_run. Each covers selected behavior. No percentage of lines or branches is implied.

## Clean regression

All 73 jobs exited successfully on Linux with Python 3.12.16. The first staging attempt omitted chapter manifests needed by supplementary checks in Chapters 18 and 19. After copying the manifests, the complete run started again in a new directory. See [chapter totals](regression_by_chapter.csv) and [environment, script hashes and exits](regression_results.json).

| Evidence | Reconciliation |
|---|---|
| 322 numbered sections and eight companions | All 330 source hashes matched. The tracker lists 1,192 Python blocks. |
| 3,048 suite executions | Chapter totals matched. Repeated tests count as executions. The 45 new checks and six Chapter 2 report tests are separate. |
| 7,038 benchmark records | Matched by section, including 13 testing cases plus 26 input checks for 20.8. Another 254 cross-chapter cases are separate. |
| 641 foundation listings | 636 normal exits and five intentional exceptions. Strict results agreed with the seven expected diagnostic sections. |
| Scoped type checks | 318 passes, seven expected diagnostic sections and five entries without code. |
| Chapter 14 source replay | All 17 sections passed the additional source check. |
| Chapter 21 installed wheel | 171 tests passed in each of normal and optimized modes. These repeat a subset. |
| [Static HTML proof](regression_proof.json) | Rebuilt 358 documents plus index. All 2,223 offline link occurrences passed. The 2,115 external occurrences were inventoried without live requests. |

## Reproduction

Use a trusted checkout of the QA checkpoint with the versions in the results file and the chapter lab prerequisites installed. Run from the Book 1 directory with assertions enabled. Use a fresh output path. The runner copies each group into a separate directory. The verifier checks the evidence before rewriting the local trackers.

```sh
python qa/book1-audit/regress_book1.py /tmp/book1-clean-regression
python qa/book1-audit/verify_regression.py /tmp/book1-clean-regression
python qa/book1-audit/editorial_queue.py
```

For the proof, use a separate clean checkout of the reviewed revision as REPO. Run from the Book 1 directory with Pandoc 3.1.11.1 and lxml. This run supplied the pinned GitHub tree and commit directly in place of the builder's two local Git queries. The document hash checks and rendering code were unchanged.

```sh
python qa/publication-proof-2026-12-21/build_html_proof.py "$REPO" 3d5ff98c67752705f8f6250184fa32239fa1e076 /tmp/book1-proof
python qa/book1-audit/proof_checks.py /tmp/book1-proof
(cd "$REPO" && python tools/chapter14_source_qa.py --output /tmp/book1-ch14.json)
```

## Release decision

Keep all 330 holds. Reconcile F32, F185 and F209 across consumers, complete F256 navigation, keyboard, assistive technology and layout review, and retain platform deferrals, independent financial and technical review, reference and rights clearance and explicit approval. Recheck affected evidence and rerun regression if the candidate changes. Book 2 is excluded.
