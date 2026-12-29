# Chapter 8 review · 23 December 2026

**Publication remains on hold.** This pass covers 14 numbered sections and the solution companion at [e192518](https://github.com/sssamant21/python-financial-mathematics/commit/e19251866f02bc4395184b56fd7fd2b26301b59c), with the following changes.

## Findings

- The histogram accepted a masked second observation in [0, 0.5] and counted both entries. All seven lessons taking NumPy arrays now require ordinary arrays, with NaN allowed only by the local contract. All 12 masked-input probes failed as intended.
- For 100 and the next larger float64 value, subtracting logarithms returned zero. The relative change is approximately 1.42108547 × 10⁻¹⁶. The return lab and dashboard now use relative differences near one, log1p and expm1. Cumulative log sums propagate gaps. They remain subject to rounding. The dashboard checks decimal bounds before conversion to float64.
- All 30 adjacent date labels overlapped on the original 31-day dashboard axis in this runtime. Both date axes now label up to six points while retaining all observations. Bounding boxes were separate at every grid length from 3 through 31. The introductory plot has neutral titles and limits day labels to eight.

## Section evidence

| Section | Result |
|---|---|
| 8.1 | All three paths finish at index 120. Only two adjacent returns are known for the gapped path. |
| 8.2 | Annual balances and gains checked at five horizons under negative, zero and positive rates. |
| 8.3 | A separator breaks the line across the long observation gap. Position steps preserve the assumed holding state. |
| 8.4 | Five observed rows and nine observed cells on the UTC grid. Repeated local times carry offsets. |
| 8.5 | The endpoint is +8% while strict linking stops at the gap. The final observed zero remains visible. |
| 8.6 | Counts 2, 2, 3 and 4 sum to eleven. The unequal-width density integrates to one. |
| 8.7 | Six complete pairs reproduce the scalar correlation. No causal inference follows. |
| 8.8 | Net value 1,000, absolute holdings including cash 1,400, cash 200 and gross risky exposure 120% of net. |
| 8.9 | Expiration profit crosses zero at 106 for the call and 96 for the put under the stated no-carry premium convention. Seven prices per curve checked. |
| 8.10 | Four growth conventions on both scales checked against 50-digit Decimal calculations at five horizons. |
| 8.11 | Sixteen rate and horizon combinations checked using rational arithmetic. |
| 8.12 | Four observed values, one missing and a genuine zero. Color and monochrome exports preserve the distinctions. |
| 8.13 | Eleven of twelve price cells supplied. Three complete return pairs. BETA links to +5%. ALPHA has an endpoint only. All six output digests matched. |
| 8.14 | All 20 numbered problems match the solution headings. |
| Companion | Twenty executable methods passed. Written explanations still require independent assessment. |

## Reproduction and limits

Linux CPython 3.12.16, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8 with Agg, mypy 2.5.0 and pandas-stubs 2.2.3.250527. Run from Book 1 in a disposable environment. Expose the user site through PYTHONPATH if required because the runner changes HOME. Supply a fresh destination to the first script and use Agg for the chart checks.

```sh
python qa/book1-audit/charts_review.py /tmp/book1-ch08-figures
python qa/book1-audit/chart_checks.py
python qa/book1-audit/ch08_checks.py
python qa/book1-audit/ch08_record.py
python qa/book1-audit/editorial_queue.py
```

[Run log](ch08_suites.log) · [158 numerical comparisons](ch08_benchmarks.csv) · [Additional checks](ch08_checks.py) · [Results](ch08_checks.log) · [Reviewed file hashes](ch08_manifest.txt). The first two scripts write charts.log and chart_checks.csv. The chapter copies preserve this run. All 48 blocks compiled. The 14 strict checks, 132 test methods and 13 demonstrations passed. The additional probes covered 32 observation patterns in both linked calculations.

Reduced PNG previews of all 14 figures were inspected for clipping, gaps, units and visible distinctions. The final introductory chart and dashboard were also checked at a larger preview size. The remaining PNGs matched their inspected copies. This screen does not certify print quality, accessibility or rendering on other systems.

The [source register](ch08_sources.tsv) maps 50 retrieved pages to sections. Selected checks include [histogram edges](https://numpy.org/doc/2.3/reference/generated/numpy.histogram.html), [log1p](https://numpy.org/doc/2.3/reference/generated/numpy.log1p.html), [cumulative axes](https://numpy.org/doc/2.3/reference/generated/numpy.cumsum.html) and [expm1](https://numpy.org/doc/2.3/reference/generated/numpy.expm1.html). Individual anchors, every claim and rights clearance have no blanket approval.
