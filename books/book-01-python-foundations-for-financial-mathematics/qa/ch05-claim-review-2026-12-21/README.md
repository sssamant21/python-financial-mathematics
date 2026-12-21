# Chapter 5 — selected source, package acceptance and static rendering review

Date: 2026-12-21. Pinned starting main: `b9b81d7fbe01175e61faf2ae895b246c840c869c`. The [baseline blob manifest](baseline-blobs.tsv) covers 23 fetched files checked against Git's blob SHA-1, including all 15 Chapter 5 Markdown files and seven book-specific linked/tracker/evidence files plus the release scope. This is a scoped assistant review, not independent acceptance.

## F232 — false installed-suite acceptance

The original 5.12 verifier checked the subprocess return code and printed a hard-coded success count. In disposable copies of the actual package project, the following test-suite mutations all caused false acceptance: no discovered tests, seven tests, eight tests with one skip, and eight tests with one expected failure. In each case the exact verifier built and installed a wheel, ran the altered suite, returned zero, and printed its eight-test PASS marker. [Initial failure log](verifier-before.log).

Severity: medium (misleading educational validation acceptance). Owner: Book 1 QA/editorial workflow. Affected revision: the pinned starting tree above. Disposition: resolved within the installed-suite count/status contract.

The corrected verifier executes discovery through the standard-library runner and checks `TestResult.testsRun`, `wasSuccessful()`, and absence of skips, expected failures and unexpected successes before the CLI checks and final PASS. The intended size is a constant (8 for the base, 12 for the companion); the output derives from that constant. The 5.13 solution now instructs readers to change the count, not edit a success string. Four corrected negative probes ran and were rejected at the intended gate ([rerun](verifier-after.log)); both genuine installed suites passed after the correction. This ensures the selected count/status contract, not that arbitrary substituted tests implement the intended assertions.

## Executed evidence

Linux, Python 3.12.16, builder pip 26.3 and setuptools 84.2.1; Pandoc 3.1.11.1. The existing builder was used without downloading dependencies or altering its installation. Wheel builds and installs used local paths and no index; temporary runtime environments and synthetic fixtures only.

| Check | Baseline | Corrected |
|---|---:|---:|
| Python fences compiled | 38 | 38 |
| Section 5.1–5.11 native suites / methods | 8 / 68 | 8 / 68 |
| Base / extended installed-suite methods | 8 / 12 | 8 / 12 |
| Demonstrations (including local research CLI) | 7 | 7 |
| Offline dependency/environment/repeatability workflows | 3 | 3 |
| Directory compilations | 13 | 13 |
| Deliberately incomplete-suite rejection checks | 0/4 | 4/4 |
| Independent selected source predicates | 133/133 | 133/133 |

There are 10 suite invocations totaling 88 method invocations per full scoped run, including the eight-method base contained in the twelve-method extension. The historical distinct count remains 80. Synthetic negative-suite methods, independent predicates, suite invocations, workflows and exercise records are not additional historical unique methods. The first replay used the older driver's local filename `repeatability_lab.py` for Section 5.8's unchanged body; the corrected driver uses the manuscript's actual name `reproducibility_lab.py`. The 5.12 gate is the only changed Python listing; the companion test listing is unchanged.

- Baseline: [summary](native-before-summary.log), [raw output](native-before-all-checks.log), [operation results](native-before-results.json), [fence digest map](native-before-fences.json).
- Corrected implementation: [summary](native-after-summary.log), [raw output](native-after-all-checks.log), [operation results](native-after-results.json), [fence digest map](native-after-fences.json). Final exact manuscript (after reference/navigation edits): [summary](native-final-summary.log), [raw output](native-final-all-checks.log), [operation results](native-final-results.json), [fence digest map](native-final-fences.json). The final fence digests match the corrected implementation.
- Independent check: [runner](check_contracts.py), [initial](contracts-before.log), [final](contracts-after.log). Checks include ordered active IDs across module/package/wire APIs, exact Decimal quantity types, signed and leap-day schedule values, inclusive cutoff, all eight currency-layer combinations and shadowed invalid configuration. Both the research and package source functions were compared against integer ten-thousandth units, integer division and even-cent tie resolution (including maximum 1,000-row input and an intentionally low-precision caller context); no call to the source rounding routine generated the expected values. Hashes compare the exact three input byte sets. The checks use reconstructed source modules; installed-wheel behavior is separately covered by the native verifier.

## Selected claim-to-source review

The existing section-specific references remain useful. The following selected claims were checked against official Python 3.12, pip and PyPA documents retrieved on 2026-12-21. Lab calculations and local policy choices are original teaching material rather than claims of an external financial standard.

| Section | Claim and review source |
|---|---|
| 5.1–5.2 | Module namespaces, imports, guarded entry and identity: [Python modules tutorial](https://docs.python.org/3.12/tutorial/modules.html). Execution and reference tests replayed. |
| 5.3–5.4 | [JSON](https://docs.python.org/3.12/library/json.html) hooks and [datetime](https://docs.python.org/3.12/library/datetime.html) date contract, [decimal](https://docs.python.org/3.12/library/decimal.html) exact construction; original sorting and selection rules checked. |
| 5.5 | Regular package and relative import behavior: [packages](https://docs.python.org/3.12/tutorial/modules.html#packages); module invocation replayed. |
| 5.6 | Interpreter-specific pip, constraints versus requirements: [pip user guide](https://pip.pypa.io/en/stable/user_guide/); offline dependency fixture executed. |
| 5.7 | [venv](https://docs.python.org/3.12/library/venv.html): interpreter-bound isolated environments, recreate rather than move; local workflow replay only. |
| 5.8 | [Repeatable installs](https://pip.pypa.io/en/stable/topics/repeatable-installs/) and [secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/): pins and hashes narrow artifact selection but do not imply universal cross-platform or bit-for-bit builds. |
| 5.9 | [src versus flat layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/): install/import separation; discovery evidence and layout tests. |
| 5.10 | [os.environ](https://docs.python.org/3.12/library/os.html#os.environ) and [argparse](https://docs.python.org/3.12/library/argparse.html): inputs are explicit; precedence is the lab's policy rather than Python's default behavior. |
| 5.11 | [decimal](https://docs.python.org/3.12/library/decimal.html) and [hashlib](https://docs.python.org/3.12/library/hashlib.html): local arithmetic context and byte-digest provenance; distinct source/input/config bytes rather than proof of trusted origin. |
| 5.12–5.13 | [Packaging Python Projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/) and [unittest TestResult](https://docs.python.org/3.12/library/unittest.html#unittest.TestResult): verify regular wheel outside the checkout; explicit result-count acceptance closes F232. The extension's four additional methods and documented setting change were executed. |

This does not re-review every sentence, copyright ownership, or every historical exercise. Prior answer records remain intact.

## Reproduce

From a checkout of the relevant source revision and the reviewed builder (output directory must not exist):

```bash
book=books/book-01-python-foundations-for-financial-mathematics
qa=$book/qa/ch05-claim-review-2026-12-21
python "$qa/run_native.py" "$book/chapter-05" /tmp/book1-ch05-current
python "$qa/check_contracts.py" /tmp/book1-ch05-current
python "$qa/check_verifier_negative.py" /tmp/book1-ch05-current
python "$qa/check_render.py" "$book" "$qa/candidate-render-blobs.tsv"
```

Use the pinned starting tree to reconstruct the initial source; expect the negative verifier checker to exit nonzero on that tree. The manifest for static rendering corresponds to the corrected rendering inputs; use the baseline manifest for the starting tree. Pandoc and lxml are required by the render checker. The candidate manifest includes the new evidence README as a linked target.

## Static GFM rendering

All 15 Chapter 5 Markdown files, including the companion and index, were rendered to HTML5 with Pandoc GFM. Final totals: 284 headings and IDs, 43 tables, 86 preserved nonmath fences, 91 link occurrences, including 39 internal occurrences to 18 distinct targets. [Starting tree](render-before.log) and [corrected rendering](render-after.log) show zero defined findings. The initial local fetch lacked two linked files and the first candidate manifest omitted the newly created evidence link; those harness findings are preserved in [initial incomplete baseline](render-before-incomplete-manifest.log) and [initial incomplete candidate](render-after-incomplete-manifest.log). Verified target blobs and a complete manifest resolve them; no broken repository link was established. This is static markup checking, not actual browser, print, accessibility, or external-URL acceptance.

## Remaining scope

Platform-specific execution and external independent acceptance remain explicitly deferred by [release scope](../RELEASE-SCOPE.md); broader F32 integration remains open. V14 still has remaining Chapter 4 and earlier reviews, remaining source and render coverage, attribution and release reconciliation; V13's full resolved-transitive dependency scan remains open. No certification, publication, production execution, or copyright clearance is asserted.
