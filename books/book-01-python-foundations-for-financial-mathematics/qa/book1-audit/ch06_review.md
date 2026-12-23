# Chapter 6 review · 23 December 2026

**Publication remains on hold.** The review started from [1f48b6a](https://github.com/sssamant21/python-financial-mathematics/commit/1f48b6ac7b30cae88947b251acf02e030ff522e8). It covers the 17 sections and companion on Linux, Python 3.12.16, NumPy 2.3.5 and mypy 2.5.0.

## Portfolio error reproduced and corrected

With one unit per asset, opening prices (10¹⁶, 1, 10¹⁶) and closing prices (2 × 10¹⁶, 2, 0), the original calculation returned zero P&L and zero return here. The three changes are +10¹⁶, +1 and −10¹⁶. Their sum is 1. The exact opening value is 20,000,000,000,000,001 and the return is approximately 5 × 10⁻¹⁷.

Section 6.16 now sums the position changes in each scenario with math.fsum and divides by opening value. All six permutations passed. The small gain can still disappear when comparing separately rounded portfolio values. The implementation uses an extra scenario-by-asset array and a Python loop over scenarios. No speed claim is made. Rounding in the individual products remains possible. Axis labels now use exact built-in tuples and strings as in 6.10–6.11.

## Independent examples and scope

| Section | Check and interpretation |
|---|---|
| 6.1 | Prices 20 to 25 and 40 to 30 give +25% and −25% before dividends or fees. |
| 6.2 | A two-date snapshot owns separate storage. The caller supplies aligned dates and instruments. |
| 6.3 | Rate strings −1, 0.000001 and 1 convert as fractions. No percentage scaling applies. |
| 6.4 | Selecting B then A reorders columns and retains dates without sharing storage. |
| 6.5 | Three long units gain 15 and two short units gain 20 on a price decline of 10. |
| 6.6 | Three shocks on two marked positions produce three rows and two columns. A −25% shock yields −15 and +20. |
| 6.7 | Scenario totals 5, 10 and 15 have sample standard deviation 5 using two degrees of freedom. |
| 6.8 | Irregular cash flows −100, 5 and 105 end at nominal net 10 before discounting. |
| 6.9 | A 20% rise followed by a 25% fall produces a growth factor of 0.9. |
| 6.10 | A 60/40 mix earning 10% and −20% returns −2%. |
| 6.11 | Scalar products across instruments reproduce the entire scenario-by-portfolio matrix. |
| 6.12 | Units 3 and −1 replicate payoffs 5 and 0 under rows (2,1) and (1,3). A small residual alone cannot establish model suitability. |
| 6.13 | The same fresh seed replays a 3 × 2 draw. Successive draws advance state. This checks local behavior only. |
| 6.14 | One hundred returns of 10⁻¹⁷ agree with an exact rational power calculation to relative tolerance 10⁻¹⁴. |
| 6.15 | All three benchmark interfaces reproduce 15 and 20. Timing is machine-dependent. |
| 6.16 | In addition to the cancellation case, 250 seeded portfolios matched integer valuations and rational returns. |
| 6.17 | All 20 problem headings matched their answers. Added references to the exercise sheet. |
| Companion | All 20 executable checks passed, including the two callable implementations in Problem 18. Written explanations still require independent review. |

## Reproduction and boundaries

Run from Book 1 with mypy available to the isolated test interpreter. If it is installed under the user site, expose that directory via PYTHONPATH because the runner changes HOME.

```sh
python qa/book1-audit/ch06_suites.py
python qa/book1-audit/ch06_checks.py
```

[Suite log](ch06_suites.log) · [Independent checks](ch06_checks.py) · [Results](ch06_checks.log) · [Source register](ch06_sources.tsv). All 33 Python blocks compiled. The 17 assemblies passed strict mypy and 149 test methods passed. The additional checks are separate from prior benchmark counts.

The 45 retrieved pages include [partial sums](https://docs.python.org/3/library/math.html#math.fsum), [NumPy summation precision](https://numpy.org/doc/2.3/reference/generated/numpy.sum.html) and [reference-scaled comparisons](https://numpy.org/doc/2.3/reference/generated/numpy.isclose.html). Retrieval alone does not verify every claim or fragment. The [record script](ch06_record.py) restores evidence only for [matching files](ch06_manifest.txt). Run it after earlier tracker phases, then regenerate the editorial queue in a full checkout. Cross-platform testing, external review and whole-book executable regression remain open.
