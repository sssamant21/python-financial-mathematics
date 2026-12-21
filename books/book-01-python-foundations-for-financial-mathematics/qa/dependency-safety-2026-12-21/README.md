# Book 1 — Dependency safety and current installed-package regression

Date: 2026-12-21. Base main: `57cea5c8171d0e2762de5c92c7ed3badaf4ad421`. Scope: Chapters 1.5, 5.12/5.13, 19.4 and locked navigation cross-check. Four manuscript files changed; all other source listings unchanged. This is a direct-dependency, selected-advisory and local runtime check, not a complete dependency/OS vulnerability scan or platform acceptance.

## Substantiated findings and remediation

| Finding | Evidence | Disposition |
|---|---|---|
| Retired setuptools 84.0.0 pin | [GHSA-xmj3-9gf7-h52w](https://github.com/advisories/GHSA-xmj3-9gf7-h52w), published 2026-10-19, affected >=38.2.2 and <84.1.0; Windows legacy-wheel installation path escape. [84.2.1 release](https://pypi.org/project/setuptools/84.2.1/). | Updated the builder requirement, pyproject, verifier guard, commands and companion to exactly 84.2.1. The lab uses regular local wheels, not this legacy installer; no exploit or Windows run attempted. The historical 84.0.0 records stay intact. |
| Package-source pip policy | [CVE-2026-13346 / GHSA-qwm4-qh6w-59xr](https://github.com/advisories/GHSA-qwm4-qh6w-59xr): versions below 26.2.0 affected when a malicious index supplies encoded URLs. [Secure installs](https://pip.pypa.io/en/stable/topics/secure-installs/). | Reviewed source and artifact guidance, minimum 26.2.0 for this advisory, approved index and hash checks; local builder and ensurepip both 26.3. No external install claimed. |
| Notebook rendering | [GHSA-qcpv-rmvf-89r5](https://github.com/jupyterlab/jupyterlab/security/advisories/GHSA-qcpv-rmvf-89r5), 2026-12-07, affects stable 4.1.0–4.6.6 and specified prereleases; fixed in 4.6.7. [4.6.7 release](https://pypi.org/project/jupyterlab/4.6.7/). | Chapter 1.5 starter installation and requirements example now require stable JupyterLab >=4.6.7,<5 and reviewed pip; trusted notebook/source and local authenticated server guidance. Notebook/platform run deferred. |
| Excel XML resource safety | [openpyxl project security guidance](https://openpyxl.readthedocs.io/en/stable/index.html#security) describes entity expansion limitations and defusedxml mitigation. | Chapter 19.4 clearly bounds the runnable example to a locally generated synthetic workbook, describes parser/size/screening controls for other files. External ingestion is not implemented or tested. |

The previous exact-backend prerequisite failure is retained in the [final regression](../final-reference-regression-2026-12-21/README.md), and the old exact wheel lookup was again unsuccessful ([download log](download.log)). The correction is an independently substantiated security version change, not relaxation of a guard to make a test pass. No old vulnerable backend was installed.

## Executed verification

Python 3.12.16, Linux x86_64, existing pip 26.3 / setuptools 84.2.1; the manuscript explicitly allows an interpreter already containing the declared tools. The shared installation was not modified. Each verifier built a regular wheel in fresh scratch with no index access, installed in a new temporary runtime (ensurepip 26.3), ran copied tests outside the source tree under isolated mode, checked import origin, module/console CLI parity, missing arguments, pip check and cleanup. The independent Decimal expectation is 10.005 + 20.005 = 30.010, half-even rounding once to USD 30.01. Both runs use exactly the corrected manuscript listings and companion insertion; metadata check is included. The only Python fence changed by this batch is 5.12's exact version guard (zero-based fence 5); its application code and tests are unchanged.

| Run | Base | Extended | Compilation |
|---|---:|---:|---|
| [First corrected](packages/results.json) | 8/8 | 12/12 | both pass |
| [Fresh repeat](packages-repeat/results.json) | 8/8 | 12/12 | both pass |

Detailed logs in both result directories. 40 invocations across two repeats correspond to 12 distinct historical installed methods; no new historical methods or exercises added. This resolves the two current-source installed-package verifier blockers. [Excel 19.4 test log](excel.log): 10 existing native methods pass against the unchanged source, not a new external-file security test. Source hashes, changed fences and current imported-package/tool inventory are in [revision-check.json](revision-check.json). All 14 matched Python fences in the four updated files compiled. All 322 primary locked section headings and chapter-index links matched; all 21 book-to-chapter index links exist; 54 explicit numeric Previous and 189 Next footer labels checked follow locked TOC order. This is not a full parser or rendered-anchor audit: existing sections use different optional footer styles. The locked TOC bytes are unchanged.

## Remaining review

Selected advisory searches included NumPy, pandas, SciPy, Matplotlib, openpyxl, tzdata, mypy, pip, setuptools and JupyterLab. The retrieved [older NumPy pickle advisory](https://github.com/advisories/GHSA-9fq2-x9r6-wfmf) (<1.16.3) and [older sort advisory](https://github.com/advisories/GHSA-5545-2q6w-2gh6) (<=1.18.5) do not cover 2.3.5; that is not proof of safety in general. No additional supported upgrade finding for the remaining queried direct version pins was established by these selected search results. Unpinned SciPy/openpyxl/mypy/JupyterLab setup commands have no universal resolved dependency graph. The current Linux inventory records actual versions, not all learner environments. pip-audit and approved advisory-feed artifact access are not available locally, so a full direct/transitive vulnerability scan is pending; do not infer a clean scan. Deferred platform-specific and independent reviewer work stays open. Next: claim-level source attribution, full parser/render and readiness reconciliation, including remaining F32 scope and dependency review limits.

## Reproduce

From the corrected repository root with an approved preprovisioned Python interpreter:

```sh
python books/book-01-python-foundations-for-financial-mathematics/qa/dependency-safety-2026-12-21/run_package_checks.py books/book-01-python-foundations-for-financial-mathematics/chapter-05 /tmp/book1-package-new "$(command -v python)"
python books/book-01-python-foundations-for-financial-mathematics/qa/dependency-safety-2026-12-21/check_revision.py 57cea5c8171d0e2762de5c92c7ed3badaf4ad421 /tmp/book1-revision-new.json
```

The package runner is the historical driver with the exact backend version updated; prior driver and historical evidence remain in [backend-resolution](../chapter-05-runtime/backend-resolution/README.md). The Excel check extracts the second Python fence into an isolated directory and runs `python -W error::FutureWarning -m unittest -v test_excel`. No production operations, data, external-package publication, or supported-platform acceptance.


**Later verifier revision:** This is historical evidence. Use the source revision documented for this run when following its original driver; for current source the [Chapter 5 acceptance-count review](../ch05-claim-review-2026-12-21/README.md) supplies a revised driver that sets the expected test count rather than editing a success message.
