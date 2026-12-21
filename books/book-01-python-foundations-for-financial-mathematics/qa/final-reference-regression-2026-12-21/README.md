# Book 1 — current-source reference regression (2026-12-21)

Pinned manuscript and QA origin: `9ed53c5c996a30e171aa4b38d53f977a8ec78099`. Local Linux x86_64, Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, matplotlib 3.10.8, SciPy 1.17.0, openpyxl 3.1.5; noninteractive Agg backend; private scratch directories. No network dependencies installed, platform acceptance or independent external review. This is a scoped regression, not certification.

## Native reference suites

The [runner](run_reference_regression.py) discovers unittest classes in the numbered manuscript files in Chapters 3, 4, and 6–21 and checks the exact source blobs against the pinned Git tree before/after execution. Tests are run verbatim using unittest discovery with FutureWarning treated as error; counted methods must match the source AST and the run must end with OK without skips. Where a test imports a separate module or consumes a published fixture, the listing/fixture is assembled exactly as supplied; Chapter 21 uses the public interface from each corresponding incremental section and its preceding modules. The corrected run checked 288 manuscript blobs (including files without native suites), 268 suites, and 2,929 methods. 199 standalone suites / 2,271 methods; 69 assembled suites / 658 methods. Both categories use manuscript tests, and assembly does not constitute an extra test.

| Chapter | Suites | Methods |
|---|---:|---:|
| 3 | 3 | 31 |
| 4 | 14 | 101 |
| 6 | 17 | 148 |
| 7 | 18 | 156 |
| 8 | 14 | 132 |
| 9 | 17 | 152 |
| 10 | 15 | 174 |
| 11 | 14 | 168 |
| 12 | 17 | 204 |
| 13 | 15 | 180 |
| 14 | 17 | 204 |
| 15 | 15 | 180 |
| 16 | 16 | 192 |
| 17 | 14 | 160 |
| 18 | 14 | 158 |
| 19 | 14 | 158 |
| 20 | 16 | 205 |
| 21 | 18 | 226 |
| **Total** | **268** | **2,929** |

Initial run: 266 suites passed; 7.05 and 7.17 encountered unittest loader errors owing to runner omission of the published CSV fixtures and 7.17's local panel.py. Each loader placeholder reported one test; these are not executed manuscript methods. The 266 successful suites ran 2,913 methods. The [initial runner](run_reference_regression_initial.py) and full failure logs are retained. The corrected runner assembles the published files verbatim, then reruns all 268 suites: 268/268 and 2,929/2,929, no skips; no manuscript edits required.

## Other chapter checks

Existing pinned Chapter 1, 2, 3 and 5 harnesses were rerun with their original controlled fixtures and independent oracles. The executed harness copies differed from pinned bytes by one trailing newline only; verified and recorded in the archive, together with all 65 chapter Markdown blob checks.

- Chapter 1: 11 selected example groups, 55 interactive console cases, compilations passed. No unittest methods.
- Chapter 2: 12 selected example groups, 12 controlled scenario cases, compilations passed. The harness independently uses 50-digit Decimal closed form to check end-of-period accumulation and first-crossing year. No unittest methods.
- Chapter 3: 9 standalone labs, 3 selected snippet groups, 21 doctest examples, the project demonstration, 15 compilation operations and 31 native tests passed. The 31 are already included in the 2,929 total; do not add them.
- Chapter 5: 8 local suites / 68 native methods, 7 demonstrations, 3 offline workflows, 13 compilation operations passed. Two installed-package verifiers (5.12 and extended 5.13) correctly stopped at the exact setuptools 84.0.0 prerequisite; installed builder is 84.2.1, and no exact wheel was found in the searched local paths. Historical exact-backend evidence is in [backend-resolution](../chapter-05-runtime/backend-resolution/README.md); it is not a current installed execution. The source-only supplemental probe first attempted the 11 non-metadata tests and recorded three isolated-subprocess import failures; explicitly supplying PYTHONPATH did not repair them because the published subprocesses use -I. The [final scoped probe](check_package_source.py) selected the eight tests that can run against uninstalled source, including exact decimal known-answer total 30.01 and input-byte/hash checks; 8/8 passed. Four installed-only tests are explicitly excluded from this probe; no installed verifier requirement was removed or bypassed. All attempts are retained.

The native suite counts are scoped re-executions, not new historical unique methods, exercises, workflow records or coverage predicates. No manuscript source changed. No final release approval is claimed. F28 notebook/platform and external review remain explicitly deferred; F32 broader integration remains open.

## Reproduction and evidence

From a pinned clean checkout, call `python run_reference_regression.py /path/to/repo 9ed53c5c996a30e171aa4b38d53f977a8ec78099 /new/scratch/path`. For Chapters 1, 2, 3 and 5 invoke each pinned `qa/chapter-NN-runtime/run_reference_checks.py` with its chapter directory and a new output directory. The Chapter 5 source-only probe takes the resulting 5.13-installed-package-extension directory as its argument. The [evidence archive](evidence.tar.gz) contains original and corrected complete native regression results JSON with source/listing identities, all test logs, early harness results/logs, early source verification, and all three source-level package probe logs. Extract using `tar -xzf evidence.tar.gz` into a new directory.

Remaining: obtain the exact offline builder for current installed-package regression; finish remaining dependency/advisory, claim-level references/attribution, link anchors/render and readiness reconciliation. Supplemental workflows and conceptual review are separate from this native suite regression. No live data, production system, external reviewer sign-off, or other platform execution inferred.
