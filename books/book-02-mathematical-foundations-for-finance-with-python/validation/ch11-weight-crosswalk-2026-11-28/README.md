# V297 — 11.7 weight/exposure answer and report crosswalk

Source pin `29435703efc76b36a6b95a321815dfa06be056e4`. Run `python -B review.txt`. [Initial](initial-results.txt)741 pass; added eight nested report exposure predicates, [corrected](results.txt) and [repeat](repeat.txt)749 pass each. Two exact Python files compile; CLI/checker pass. No source changes; V296 initial/corrected numerical evidence retained.

| Exercise | Independent disposition |
|---|---|
| 1–3 | Values50/30/20 divided by100 give .5/.3/.2, net/gross1; actual source. |
| 4–9 | Values120/−40/20 divided by100 give1.2/−.4/.2; net1,long1.4,short.4,gross1.8; long-only breach BETA. Actual signed holdings executed. |
| 10–11 | .7 exceeds .6; gross1 meets boundary at declared tolerance; actual source. |
| 12–13 | NAV denominator includes cash; risky-only .8 fails budget, adding cash .2 passes; actual source. |
| 14 | Feasibility does not imply optimality (conceptual). |

All36 price/holding label-order pairs for both long-only and signed portfolios preserve the correct position/weight ordering and unit. Policy breach sets, exact named labels, seven report fields including nested exposure values and false acceptance flags checked. NAV, missing labels and unit failures executed. No general market data/sector optimizer validation. Next full pinned refresh after V296 numerical fixes. All38 COV partial,none closed; broader acceptance open.
