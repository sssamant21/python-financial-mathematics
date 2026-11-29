# V312 — Section12.2 worked-answer and transformation crosswalk

Pin `ca08e25d98e562d5c39b7dab0df89a7ba4a23305`; executable source unchanged. Run `python -B review.txt`. [Initial failure](initial-runner-failure.txt) and [after fence correction](initial-after-fence-fix.txt) retain actual BA result (2,4;10,14) against manuscript's wrong (2,4;10,22). Independent second-row multiplication 1×2+3×4=14 establishes the correction in both worked example and answer2. Escaped code fences/inline markup and stale fsum description corrected. [Final](results.txt), [repeat](repeat.txt):2903 supplemental predicates each, 288 combinations of weight/asset/factor/scenario orders; exact NumPy fence, CLI and checker pass.

| Answers | Disposition |
|---|---|
| 1–3 | Native AB=(4,6;10,12), BA=(2,4;10,14), noncommutative; answer2 corrected |
| 4–6 | Actual products shape(3,4), incompatible(3,2)x(3,4) rejected, shape(4,1) |
| 7–9 | Actual rightmost-first composition and associative reference; exact algebra vs rounded intermediate reportability distinguished |
| 10–12 | Native reference factors .7,2.2 and scenario7.3,−.8 via rational labeled products, both paths checked |
| 13–14 | Conceptual identity alignment and standardized coordinates not dollar P&L; native contracted-label/axis/unit failures |

Separate overflow witness: (1e308×2) cannot report intermediate; 1e308×(2×.5) succeeds. Not a contradiction of exact algebra. Report flags false, source CLI matches. No external calibration or independent acceptance. Fourteen answers dispositioned, not fourteen new tests. Next full pinned runtime refresh then12.3. All38 COV partial,none closed.
