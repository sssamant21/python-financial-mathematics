# Book 2 publication-readiness assessment

**Published on 28 December 2026** · [Read Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/) · [Release evidence](../pages/release.md). The earlier review and staging decisions below are historical.

**Pre-release assessment on 28 December 2026.** The Linux regression passed at [b0e3827](https://github.com/sssamant21/python-financial-mathematics/commit/b0e38277319daecf364b82b97a64164069c5acfe). All 215 sections have a detailed review entry. All 90 historical categories have a documented assessment. The [editorial and attribution report](editorial.md) identifies the remaining rights and production decisions. No chapter has canonical approval.

## Results at the tested revision

| Check | Result | Evidence |
|---|---|---|
| Source integrity | 1,340 tracked inputs checked against Git blobs and rechecked after execution. All 881 Python sources compiled. | [Environment and counts](summary.json) |
| Linux runtime | 658 of 658 commands met their expected outcomes. These include 215 section checkers, 211 teaching programs, 231 other check or test scripts and one cross-chapter benchmark. | [Per-command outcomes and hashes](runtime.csv) |
| Strict mypy | Zero diagnostics for 426 distinct teaching modules and section checkers, including the 15 Chapter 1 checkers in an additional pass. Supplemental audit utilities are outside this count. | [Chapter runs](summary.json) |
| Mathematical consistency | 386 comparisons across 32 modules and all 21 chapters passed. | [Executable benchmarks](benchmarks.py) |
| Navigation | 215 section titles numbered in sequence. Each has a chapter index link, a matching checker and a TOC entry. All 214 adjacent pairs link both ways. | [Section inventory](sections.csv) |
| Local links | 4,628 authored local destinations checked across 244 Markdown pages, including 218 fragment references. No missing targets. | [Section tracker](../sections.md) |
| Equations | 17,809 expressions converted to MathML across 240 chapter pages without conversion warnings. | [Per-section counts](sections.csv) |
| References | 814 external citations across the audited pages, 285 distinct URLs. 283 returned HTTP 200. Two publisher pages blocked automated retrieval and were confirmed separately. | [Reference inventory](references.csv) |

These counts describe execution and coverage scope. Repeated or nested tests are not counted as distinct mathematical proofs. The sole expected nonzero exit was the Section 1.14 demonstration batch, which intentionally produces four passes, two failures and two invalid inputs. Section 4.9 used the documented monthly compounding example with principal 10,000, nominal annual rate 0.06 and 36 periods. The recovered principal was 10,000.

## Findings and corrections

The [initial snapshot](https://github.com/sssamant21/python-financial-mathematics/commit/3306db0ff3125785e998a8237d4f0f00c5aee624) returned four unexpected failures in supplemental checkers. The original Section 4.9 invocation also lacked a required subcommand. [The regression corrections](https://github.com/sssamant21/python-financial-mathematics/commit/15ccf4062421ea54ad527083f66b9938ba7bf5b1) leave the financial implementations unchanged.

| Section | Initial observation | Verified resolution |
|---|---|---|
| 13.6 | The old QR test expected a tiny nonzero diagonal column to fail after normalization. | Check exact dependence separately. A nonzero diagonal normalizes to unit length. Nearly parallel columns exercise the actual pivot boundary at four scales. |
| 17.7 | The no-trade fixture omitted the limit status. | Require zero trades, turnover, notional and cost, with no limit decision when limits are absent. |
| 18.3–18.4 | Two cases expected overflow even when rational comparisons or an exact midpoint made a finite answer possible. | Test an exact midpoint and a distinct non-root stopping case. Retain width rejection where a finite width is required. |
| 21.7–21.9 | The independent account fixture omitted compounding and cash-flow conventions. | Verify the complete expected account record along with the independent balance calculation. |

An intermediate staging attempt omitted Chapter 1 manuscripts, ran the cross-chapter script from the wrong directory and isolated a Git-dependent probe from the checkout. The final run included the chapter material, ran the benchmark from the book root and ran the dependency probe in a clean Git worktree. [Initial results](baseline.csv) retain the unexpected exits and runner issues.

## Mathematical scope

The benchmark uses exact fractions and 90-digit decimal references where applicable. It compares continuous discounting with exponential valuation, effective discounting with powers, sensitivities with analytic derivatives, and three account transitions with the integrating-factor formula. It also checks labeled data alignment, exposure matching, quadratic minimization, constrained portfolio variance and accumulation. Its ordinary-scale fixtures use a relative allowance of 3e-14 and an absolute floor of 1e-13 in the output units. Dedicated chapter tests address extreme inputs. These sample comparisons do not establish a universal error bound.

When comparing replication outputs, Section 13.6 uses target minus achieved exposure and Section 21.5 uses achieved minus target. Negate one residual before comparing components. The norms agree. Account examples that permit negative balances must be distinguished from depletion policies, and an effective annual rate must be converted before using continuous discounting.

## References and navigation

The scan used Pandoc 3.1.11.1 GFM output for 240 chapter pages, the book index, master TOC, publication review and section tracker. It excluded 2,802 automatic code-line links. A separate Markdown pass enabled dollar and backslash math delimiters with MathML output. This caught a nested delimiter in Section 1.4 and 49 additional fallback expressions with legacy roman labels. The corrected rate intersection is the closed interval from −0.05 to 0.20. The final conversion had no fallbacks.

The revision adds 56 forward links, 15 reverse links and the missing Chapter 21 backlink. It repairs a Python dictionary anchor, adds Section 2.10 algebra references and replaces inaccessible references with appropriate alternatives. All numbered sections now cite external material. The scan checked 46 HTML anchors and 16 PDF page destinations. The [SIAM modeling guide](https://www.siam.org/publications/reports/guidelines-for-assessment-and-instruction-in-mathematical-modeling-education/) and [Goldberg on floating-point arithmetic](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) returned 403 to the batch client. Both sources were identifiable on the publisher sites. Availability can vary by client. URL resolution and selected content checks do not certify every citation, license or rendered page.

## Pre-release decision and next work

The [combined Pages preview](../pages/README.md) includes Book 2’s byline, editorial credit, copyright notice, educational disclaimer and corrections links. It preserves the Book 1 root. The staging pass left the live website unchanged.

1. Consult the [reconciled register](coverage.csv) for each original question, its requested evidence, relevant sections and current assessment. The [editorial report](editorial.md) explains the classifications. Earlier maps and the 38 partial entries in the [historical register](../../gap-remediation-register.md) remain intact.
2. Confirm authorship, rights and intended distribution terms with the owner. The [private HTML candidate](../candidate/README.md) covers equation rendering, tables, links, contrast and keyboard access in Chromium. Review remaining browser and assistive technology limitations before release.
3. Follow the [initial release scope](../../RELEASE-SCOPE.md). Supported-platform execution including Windows and independent external review remain deferred and open. No external sign-off is claimed.
4. Retest any subsequent content or code revisions and record the authorized release decision against the selected revision. Keep publication on hold until that decision.

## Reproduction

Use a clean checkout of the tested commit with Python 3.12.16, NumPy 2.3.5, Git and mypy 2.5.0 on Linux. From the Book 2 root, run the [replay utility](replay.py) from this later evidence commit with a new output directory outside the checkout. For example, save the utility outside the checkout and run the following command.

    python -B /tmp/replay.py /tmp/book2-run

The utility records per-script logs, hashes and exit codes, runs the tracker-scope type checks chapter by chapter and verifies staged input integrity. To include the additional Chapter 1 checker pass, also run the following command.

    mypy --strict --no-incremental --python-version 3.12 chapter-01/code/section_*.py chapter-01/code/check_section_*.py

Timings, temporary paths, timestamps and platform metadata can change output hashes. Compare statuses and numerical results before interpreting hash differences. This evidence commit adds documentation and replay material after the tested snapshot.
