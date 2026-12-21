# Chapter 10 — selected cash-flow, annuity and perpetuity claims and static rendering

Reviewed 2026-12-21 against main commit `dc4215df213b068d170f8364ab34865faa5876fa`. The 16 Chapter 10 manuscript and index files were retrieved at that revision and their Git blob hashes verified against [baseline manifest](baseline-manifest.tsv). Three existing out-of-chapter navigation targets were fetched at the same revision. Candidate hashes are in [candidate manifest](candidate-manifest.tsv).

## Verified results

- **Exact-source runtime:** 15 numbered sections, 15 standalone complete reference Python listings, **174 existing unittest methods**, all passed in CPython 3.12.16/Linux on both [initial](initial-run.txt) and [corrected](corrected-run.txt) runs. The actual count in §10.7 is 14 tests, not the chapter index's former 12. All extracted Python listing hashes unchanged. No production execution or platform certification.
- **Independent numerical cross-check:** [check_ch10.py](check_ch10.py) derives direct 80-digit Decimal cash-flow values without annuity closed forms, applies date differences and stated fractional year conventions, truncates infinite series at 2,000 terms with analytic tail bound below 1e-35 for the selected cases, and derives the two-period IRR algebraically. **130 source-oracle comparisons** (including explicit rejection cases and schedule ordering) pass on each run. Additional 22 display-amount calculations are separately reported; they are not native methods or additional source functions. Float comparisons use relative tolerance 2e-12 and absolute tolerance 2e-10 at these teaching scales; a separate IRR residual comparison permits 2e-9. The native methods are historical reruns, not new unique methods, exercise records or workflow counts. No code change required for these cases.
- **Editorial:** [11 selected predicates](check_editorial.py) initially failed and then passed 11/11. [Initial](editorial-initial.txt) and [corrected](editorial-corrected.txt) logs distinguish scope and list unchanged Python hashes. Corrected specific references, §10.7 count, pre-origin date limitation, zero-term inverse, signed deferral comparison, zero-stream convergence boundary, XNPV interface differences, NPV and conventional IRR interpretation; added three numerical example totals. These are wording, reference and presentation checks, not 11 numerical defects.
- **Rendering:** [initial checker](check_render_initial.py) / [initial log](render-initial.txt) show the inherited code-fence count mismatch on §10.1 because the renderer interprets math fences as TeX, plus doubled math delimiters in §§10.2–10.3. Refined [checker](check_render.py) compares nonmath fences to HTML and intentional TeX to Pandoc JSON Math nodes; the [refined baseline](render-baseline-refined.txt) identifies 10 manuscript files with literal doubled delimiters or currency amounts parsed as unintended math. Corrected §§10.2–10.3 using GitHub math fences and inline dollar-backtick delimiters, verified all 7 display and 25 inline converted equations retain their normalized TeX, and escaped literal currency dollars in prose (fenced code is unchanged). [Corrected render](render-corrected.txt) gives actual counts and zero defined findings. Pandoc 3.1.11.1 GFM to HTML5 plus lxml; structure, math AST and textual preservation only, no GitHub live visual, print, responsive or screen-reader acceptance.

## Selected source/claim crosswalk

| Sections | Scope | Reference (inspected on review date) |
|---|---|---|
| 10.1–10.2, 10.11 | Discounting at a common date; rate unit | [OpenStax Principles of Finance 2e §7.2](https://openstax.org/books/principles-finance-2e/pages/7-2-time-value-of-money-tvm-basics) |
| 10.2, 10.11 | Actual-day numerators; denominators 365 fixed and 360 | [OpenGamma Strata day counts](https://strata.opengamma.io/day_counts/); annual effective discounting is the lab's explicit convention. |
| 10.3–10.7, 10.10, 10.15 | Ordinary versus due and finite payment stream PV/FV | [OpenStax §8.2 Annuities](https://openstax.org/books/principles-finance-2e/pages/8-2-annuities); shifted/deferred timing and equal-rate limit independently derived. |
| 10.7 | Finite growing annuity, including equal discount/growth case | [Aswath Damodaran, NYU Stern, PV primer](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/PVPrimer/pvprimer.htm); use the actual first payment, not a previous cash-flow convention. |
| 10.8–10.9, 10.15 | Level and growing perpetuity | [OpenStax §8.1 Perpetuities](https://openstax.org/books/principles-finance-2e/pages/8-1-perpetuities); convergence domain and finite-truncation bounds separately derived. |
| 10.11 | Irregular calendar valuation | [Microsoft Excel XNPV](https://support.microsoft.com/en-us/excel/functions/xnpv-function); Excel first-supplied-date convention and 365-day basis; not a promise of Excel parity. |
| 10.12–10.15 | Signed NPV, project comparison and IRR | [OpenStax §16.2 NPV](https://openstax.org/books/principles-finance-2e/pages/16-2-net-present-value-npv-method), [§16.3 IRR](https://openstax.org/books/principles-finance-2e/pages/16-3-internal-rate-of-return-irr-method); teaching-model assumptions, no individualized investment recommendation. |
| 10.1–10.3 | GitHub math syntax | [GitHub Docs — Writing mathematical expressions](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/writing-mathematical-expressions); the static parser is not GitHub's live renderer. |

## Selected independently derived amounts and limits

| Case | Result |
|---|---:|
| -1,000 today; +600 at years 1 and 2; 10% | NPV 41.32 |
| Three ordinary 100 receipts, 10% | PV 248.69; FV 331.00 |
| Three due 100 receipts, 10% | PV 273.55; FV 364.10 |
| Three 100 receipts at years 3–5, 10% | PV 205.52 |
| Three growing receipts 100, 105, 110.25; 10% | PV 260.52 |
| 2026-01-01 (-1,000), 2026-04-15 (+250), 2026-11-30 (+500), 2027-03-01 (+400); ACT/365F; 10% | NPV 59.74 |
| -100, +60, +60 at integer periods | IRR 0.130662386291807485; NPV at 10% 4.13 |
| -100, +230, -132 | IRRs 10% and 20%; same-sign full bracket fails explicitly |
| §10.15 equipment A/B and reimbursement | NPV -25.45 / 133.80 / 124.75; sensitivity grid 221.03, 111.19, 16.85 |

Run from a Book 1 checkout:

```bash
python qa/ch10-claim-review-2026-12-21/check_ch10.py .
python qa/ch10-claim-review-2026-12-21/check_editorial.py /path/to/baseline-book .
python qa/ch10-claim-review-2026-12-21/check_render.py . qa/ch10-claim-review-2026-12-21/candidate-manifest.tsv
```

The baseline commit above is recoverable. Selected worked answers and project contracts inspected in context; this is not a repeated comprehensive exercise-by-exercise acceptance batch. No copyright clearance, external reviewer sign-off, supported-platform validation or release acceptance claimed. F28 platform-specific execution/external independent acceptance remain deferred per [release scope](../RELEASE-SCOPE.md); F32 broader shared-input integration remains open. V14 next: Chapter 9 selected time-value-of-money claims, remaining chapter rendering, attribution and release/dependency reconciliation.
