# Chapter 11 — selected financial claims, numerical examples and static rendering

Reviewed 2026-12-21. Baseline main commit: `45c66c11012ee2e8b38640f8610e23dca6c81e01`. All 15 chapter Markdown blobs were retrieved at that revision and verified with Git blob hashes against the [baseline manifest](baseline-manifest.tsv). The two existing out-of-chapter link targets were independently retrieved at that revision; the candidate manifest records the edited files and the new evidence target.

## Results and scope

- Exact-source execution: 14 complete Python reference listings (one per numbered section), 168 existing native unittest methods, and two standalone Python snippets executed in isolated temporary scripts under CPython 3.12.16/Linux. Both [baseline](initial-run.txt) and [corrected](corrected-run.txt) runs passed. The 16 Python fences are unchanged byte-for-byte as extracted (see [listing hash and editorial evidence](editorial-corrected.txt)). No code fix was required in this selected batch.
- Numerical comparison: [runnable checker](check_ch11.py) uses 90-digit Decimal arithmetic, direct sums of discounted unit cash flows, period-by-period ledger recurrence, independent Decimal half-up quantization, and an explicit PV residual bisection. 68 grouped comparisons with actual extracted source functions pass on both source revisions. Row groups compare every listed field at every period; they count as one group, not as many native methods. Float comparisons use relative tolerance 2e-12 and absolute tolerance 2e-10 for these ordinary-scale examples; cent rows require exact equality. The single-prepayment scenario is a **supplemental recurrence**, not executed through a recurring-prepayment source API. The exact-source checks and supplemental result do not add historical unique source test methods, exercise records or workflow counts.
- Editorial: [eight targeted predicates](check_editorial.py) failed on the [initial manuscript](editorial-initial.txt) and pass after [corrections](editorial-corrected.txt). These are wording/reference checks, not eight distinct numerical defects. Updated all 14 sections' amortization reference, added specific CFPB claim references, qualified reverse-solving feasibility and the nominal-rate helper, clarified ARM rate resets and irregular-cash-flow root limits, removed nonportable caption/project markup, limited the project test outcome to evidence, and supplied numerical one-time-prepayment worked results.
- Static rendering: [initial](render-initial.txt) scan flagged nonportable markup in 11.5 and 11.13; [corrected](render-corrected.txt) scan renders 15 candidate Markdown files with Pandoc 3.1.11.1 as GFM to HTML5, parses with lxml, checks one H1 per file, heading hierarchy, unique IDs, headered regular tables, all fenced code text, link text/schemes, target hashes/anchors and selected active/nonportable markup. All 225 headings/IDs, 9 tables and 38 fenced blocks are retained. See the final log for link counts and target list. It is a structural rendering check, not a browser, responsive, print, screen-reader or visual acceptance test.

## Selected claim/source crosswalk

All external sources below were inspected during the review, not used as executable oracle code. Source descriptions are paraphrased. Specific reference links are now in the corresponding manuscript sections.

| Sections | Selected check | Reference and limit |
|---|---|---|
| 11.1–11.7, 11.12–11.14 | Fixed-rate ordinary loan payment, components, zero-rate branch, PV/recurrence reconciliation and cent-policy distinction | [OpenStax Principles of Finance 2e §8.3](https://openstax.org/books/principles-finance-2e/pages/8-3-loan-amortization), ordinary annuity loan model; cent policy is this manuscript's educational choice. |
| 11.1–11.2, 11.10–11.11, 11.14 | Nominal note rate, fee-inclusive borrowing cost, APR boundary | [CFPB mortgage rate and APR](https://www.consumerfinance.gov/ask-cfpb/what-is-the-difference-between-a-mortgage-interest-rate-and-an-apr-en-135/); U.S. mortgage disclosure context, no legal APR implementation. |
| 11.4–11.5, 11.8, 11.13–11.14 | P&I versus tax, insurance, escrow and other housing costs | [CFPB P&I versus total payment](https://www.consumerfinance.gov/ask-cfpb/on-a-mortgage-whats-the-difference-between-my-principal-and-interest-payment-and-my-total-monthly-payment-en-1941/); no actual underwriting or escrow calculation. |
| 11.6–11.7, 11.10 | Remaining principal versus payoff quote | [CFPB payoff amount/current balance](https://www.consumerfinance.gov/ask-cfpb/what-is-a-payoff-amount-and-is-it-the-same-as-my-current-balance-en-205/); date-specific charges can differ. |
| 11.8 | Index, margin and caps on ARM resets | [CFPB index and margin](https://www.consumerfinance.gov/ask-cfpb/for-an-adjustable-rate-mortgage-arm-what-are-the-index-and-margin-and-how-do-they-work-en-1949/); no ARM forecast or contract-specific simulation. |
| 11.9 | Extra payment allocation and possible penalties | [CFPB prepayment penalty](https://www.consumerfinance.gov/ask-cfpb/what-is-a-prepayment-penalty-en-1957/); check actual contract, simplified no-fee model only. |
| 11.12 | Numerical evaluation and rounding | [Python math](https://docs.python.org/3/library/math.html), [Decimal](https://docs.python.org/3/library/decimal.html); tested here only in the named runtime. |

## Independently derived selected results

| Case | Result (rounded only for display) | Evidence category |
|---|---|---|
| $10,000, 0.5% monthly, 24 periods | $443.21 payment; $5,149.58 balance after 12; opening 3 rows agree with 11.5/11.7 | Source comparisons |
| $240,000, 0.5% monthly, 360 periods | $1,438.92 installment, $278,011.65 interest; extra $200 monthly: 265 payments, $192,926.32 interest, $85,085.34 saved computed from unrounded totals | Source comparisons |
| $200,000, 240 periods, nominal 6% vs 4.5%, $3,000 upfront | $1,432.86 vs $1,265.30; $167.56 monthly savings; 18-month simple break-even; separate horizon PV comparison includes residual balance | Source comparisons |
| $10,000 loan above, $200 withheld at origination | Periodic cost 0.006662685323938266, nominal annualized 0.07995222388725919, effective annual 0.08294810907799092 | Source comparisons |
| $500 extra once in month 2 or 20 on 24-month loan | $57.42 versus $9.74 interest saved, applies extra only on selected date and caps payoff | Supplemental model, not one-time API source execution |

Reproduce in a checkout of the candidate and a separate baseline checkout:

```bash
python qa/ch11-claim-review-2026-12-21/check_ch11.py .
python qa/ch11-claim-review-2026-12-21/check_editorial.py /path/to/baseline-book .
python qa/ch11-claim-review-2026-12-21/check_render.py . qa/ch11-claim-review-2026-12-21/candidate-manifest.tsv
```

The baseline is recoverable from the full SHA above. See individual logs for exact runtime results; no historical test counts are incremented. Selected prompted quantitative answers and project prerequisites were inspected in context; this is not a new full formal exercise-by-exercise validation batch. No author/copyright clearance, official disclosure compliance, external reviewer sign-off, supported-platform or final release acceptance is claimed. F28 platform-specific execution and independent reviewer acceptance remain deferred per [release scope](../RELEASE-SCOPE.md); F32 broader shared-input integration remains open. V14 remains in progress, with Chapter 10 annuities and remaining selected source, render, attribution and release/dependency reconciliation next.
