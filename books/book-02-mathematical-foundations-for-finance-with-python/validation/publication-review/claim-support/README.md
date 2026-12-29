# Citation support review for Books 1 and 2

## Tenth pass on 29 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/6e782103070a596a7535b93864a7e9e23535e79e) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/092653c7818d75ce2556479ebc9a5173648c2573) · [Register](register.csv) · [Comparisons](pass10.csv) · [Publisher responses](pass10_sources.csv)

All 63 occurrences from [the previous queue](open9.csv) now have scoped comparisons. Book 1 accounts for 51 occurrences across 34 pages and Book 2 for 12 across 11 pages. The original 44 distinct URLs became 45 after corrections, counting PDF page fragments. All 2,219 external citation occurrences on 543 pages match the register by page, URL and multiplicity, excluding links back to the author's repositories.

No rows remain under Further review or API name match only. The different evidence categories remain distinct. There are 55 background and eight bibliographic entries. A focused runtime check or a lab contract does not independently establish all the claims on its page. This closes the comparison queue, without certifying every sentence, the examples on every platform or independent editorial acceptance.

### What changed

- Book 2 §9.1 now compares a change from 100 to 120 under the initial-value and midpoint conventions, including what happens when the direction reverses. The OpenStax citation explicitly identifies the midpoint method. In §14.2, the reference now opens the MIT lecture transcript at the discussion of orthonormal eigenvectors.
- Book 1 §12.7 now cites FINRA directly for the direction of a price change when yields rise. The examples separate quoted par yields, single-payment discount factors and forward rates. In §§16.2, 16.13 and 16.14, the Zivot references now open at page 3 for portfolio weights and short positions. Page 4 remains the target for mean and variance equations.
- Additional worked examples cover effective discount, equilibrium sensitivity, geometric series, terminal value timing, cash income, the covariance cross term and simulation uncertainty. The academic references in Book 1 §1.4 illustrate each institution's approach. They do not define universal job categories.

### Evidence and limits

[Independent checks](pass10_checks.py) · [Results](pass10_results.txt) · [Section runs](pass10_sections.csv) · [Live release](deployment10.csv)

Run [pass10_reconcile.py](pass10_reconcile.py) to compare the saved evidence with the Pass 9 queue and the register at this commit. Supplying the published edition checkout path as the first argument also verifies the local release files against the saved hashes.

Run python pass10_checks.py to reproduce 59 conditions in 31 groups. The script uses synthetic inputs and exact rational arithmetic where appropriate. The groups relate to 53 citation rows. The other ten use source comparisons alone. Numerical checks illustrate a derivation and cannot prove its general form. The register row counts the header as row 1. Each comparison records the final passage, a locator, the precise scope and any related calculation.

The source offsets are zero-based search aids in whitespace-normalized text. OpenStax uses the main content, other HTML uses the full document text, and PDF offsets use pdftotext output for the document except the MIT transcript, where they use page 3. All 45 final citation URLs returned HTTP 200. Four refetched HTML documents differed bytewise. The relevant search passages remained present. Publication tests also compared existing code blocks, tables and level-two heading identifiers before and after editing all 45 pages.

On Linux, 271 unittest cases passed in 23 affected Book 1 sections, including the Chapter 3 project with its companion module. All 215 Book 2 section scripts exited successfully. The edits affected prose and links. The full Book 1 suite, Windows runs and independent review remain separate work. The live comparison checks HTTP status and release hashes for 602 HTML pages, four assets and two directory paths. It does not test visual layout.

Nine changed Book 2 pages initially returned HTTP 200 with different hashes. All nine matched on a subsequent fetch. The deployment file retains the final comparison for each URL.

## Ninth pass on 29 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/cee69e0838f20fcc59d44645bf9be5a49d3d6049) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/6624e6f2eca6439a56c40685d152f4d01b4cd636) · [Register](register.csv) · [Comparisons](pass9.csv) · [Remaining review](open9.csv)

This pass compared 205 occurrences on 131 pages with 92 source URLs. Book 1 accounts for 123 occurrences and Book 2 for 82. The selection includes 150 of the previous 213 open citations and all 55 provisional API name matches. The 63 remaining citations are listed separately. The register still includes 55 background and eight bibliographic entries. All 2,219 occurrences on 543 pages match the published external links by page, URL and multiplicity, excluding links back to the author's repositories.

### Reader changes

The two editions received 65 short explanations across 56 pages. Nine references now lead directly to the SR 26-2 attachment and two to the SciPy optimization reference.

- In Book 1 §20.13, the earlier name match was math.exp on a random-number reference. The new example compares two draws from a local generator with a replay using a compatible seeder. It distinguishes replaying a sequence from resetting the generator at every draw. The example concerns Python random(), with no promise about all distributions or other generators.
- Book 1 §20.14 distinguishes historical SR 11-7 terminology from the revised letter. Book 2 Chapters 20 and 21 use the April 2026 attachment, especially sections II, III, V and VI. The relevant points are scope, effective challenge, conceptual soundness, monitoring and documentation. The classroom acceptance thresholds, test formats and module inventory remain teaching choices. Passing a software test cannot establish fitness for a financial decision or regulatory compliance.
- Book 1 Chapters 15–18 and Book 2 Chapters 13 and 16–18 show how to compare results with library routines. The examples cover covariance orientation, positive semidefiniteness, constrained optimization, root finding and QR sign ambiguity. A library citation supports the operation described. It does not validate the book's independent algorithm or its financial assumptions.
- Other checks distinguish text from floating-point inputs, invalid dates from missing dates, empty CSV fields from zero, and presentation from settlement rounding. The pip, setuptools and JupyterLab advisory comparisons concern only the named issues.

### Evidence and limits

[Checks](pass9_checks.py) · [Results](pass9_results.txt) · [Section runs](pass9_sections.txt) · [Live comparisons](deployment9.csv)

Run python pass9_checks.py with assertions enabled. All 51 checks passed on Linux with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and pandas 2.2.3. The checks are focused examples, including explicit failure cases. The 215 Book 2 section scripts exited successfully. These runs cover unchanged executable material. Book 1 did not receive a full suite rerun. Windows execution and independent review remain pending.

Register row numbers include the header. Searches located book passages and terms in whitespace-normalized publisher text. Offsets are zero-based search aids and may move as online manuals change. Some indexes identify only an interface or topic. The point checked column limits each comparison. Test labels identify related examples, with blank cells for comparisons without a linked test. The previous name match column preserves the provisional values removed from the register. A comparison is not approval of every claim on a page, and online stable documentation can differ from the installed versions.

All 602 HTML files, four assets and two directory URLs returned HTTP 200 with the expected SHA-256. Unchanged pages carried their matching responses forward within this pass. After the last publication, 13 changed pages initially served the prior edition and passed on retry. The final hashes were checked against the complete final release. This verifies delivered bytes, not visual layout.

## Eighth pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/578fc4298ebe4f39ce752bef0ec2978066204ff2) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/6657f647e77b37f370445c0feb08d924c8287e47) · [Register](register.csv) · [Comparisons](pass8.csv) · [Open selections](open8.csv)

This pass examined 127 of the 312 open citation occurrences in algebra, calculus, linear algebra, differential equations, proof methods and numerical analysis. The 99 scoped comparisons cover 84 distinct URLs on 81 pages, with six occurrences in Book 1 and 93 in Book 2. The 28 unresolved selections remain among 213 open citations overall. Another 55 API name matches remain provisional. For example, the midpoint convention for arc elasticity does not establish the starting-value denominator in Book 2 §9.1.

### Reader changes

Eleven citation replacements and twelve worked clarifications span fifteen sections.

- Book 1 §§17.11, 17.13 and 17.14 distinguish residuals from solution errors, illustrate cancellation and replace an integration reference with a root-finding source. Cash flows of −100, 230 and −132 yield two rates, 10% and 20%. A test checks that the solver rejects the full same-sign bracket and finds both roots in separate brackets.
- Book 2 §§1.8–1.9, 2.3 and 7.2 link to proof methods, test a universal statement at zero, preserve a domain exclusion after cancellation and combine one-sided bounds in a limit proof.
- Book 2 §§13.1, 14.6, 14.8 and 15.6 cover column and null spaces, paired sign changes in singular vectors and the factor of one half in the quadratic Taylor term.
- Book 2 §§19.6, 19.7, 19.9 and 20.2 connect the Runge–Kutta formula to its source, test event detection, derive a depletion time and bound the exponential series tail.

### Evidence and limits

[Independent checks](pass8_checks.py) · [Results](pass8_results.txt) · [Section runs](pass8_sections.txt) · [Live comparisons](deployment8.csv)

The register matches all 2,219 external citation occurrences on 543 pages by page, URL and multiplicity, excluding links to the author’s repositories. Register row numbers count the header as row 1. Pattern searches located passages for comparison. Source offsets refer to whitespace-normalized text at review time and may change. The Oracle Goldberg cancellation passage was inspected in the web reader and has no local text offset. Search phrases help locate the source. Each finding applies only to the stated point. Numerical examples cannot establish a general theorem.

Linux runs used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. Run python pass8_checks.py to reproduce 160 checks. For the event (t−1)(t−2) on [0,3] with constant state and equal first and maximum steps, step 3 missed both crossings, 0.41 found both and 0.4 reported the shared endpoint 2 twice. These raw lists describe this configuration only.

All 215 Book 2 section scripts exited successfully. The 15 Book 1 Chapter 17 suites passed 169 tests. Section runs list file, exit status and, for Book 1, test count. All 602 live HTML pages, four assets and two directory URLs returned HTTP 200 and matched their release hashes. This checks deployment bytes. Windows and independent review remain outside this pass.

## Seventh pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/84445d36837cf9fc77dedf7ea2721ef4bf3841b7) · [Book 1 source and test fixes](https://github.com/sssamant21/python-financial-mathematics/commit/2fadc0e6d31813d6e7033f505796686ac0a9fe65) · [Register](register.csv) · [Evidence](pass7.csv) · [Open selections](open7.csv)

This pass examined 338 open citations to Python, packaging, NumPy, pandas, Matplotlib and SciPy material. The 213 scoped comparisons cover 161 distinct URLs on 113 pages, including 185 occurrences in Book 1 and 28 in Book 2. Of the original 525 open citations, 312 remain open. They include 125 selections from this pass. An additional 55 API name matches remain provisional. All 2,219 external citation occurrences on 543 pages match the register by page and URL, counting repeated links and excluding links back to the author’s repositories.

### Reader changes

- Book 1 §§6.8, 6.9 and 6.17 illustrate irregular time gaps, matching shapes for division and why reversing isclose arguments can change the answer. Section 7.18 adds a missing-price example with filling disabled.
- Sections 8.5, 8.8 and 8.13 cover cumulative wealth, normalized pie slices and quoted CSV fields. A pie showing only 60% and 20% of assets displays 75% and 25% of the reported subtotal when normalized.
- Sections 18.1, 18.4–18.6, 18.8 and 18.9 now cite the Python draw methods used in the labs. Sections 18.7 and 18.10 explain how parallel NumPy simulations can accidentally repeat a stream.
- Book 2 §20.7 demonstrates why the worker rejects duplicate JSON names before building a dictionary. The independent check submitted both a duplicate rate and an unambiguous zero rate to the actual worker.

### Regression evidence

[Independent checks](pass7_checks.py) · [Results](pass7_results.txt) · [Section runs](pass7_sections.txt) · [Live comparisons](deployment7.csv)

To reproduce the 147 independent checks from this directory, run `python pass7_checks.py ../../../chapter-20/code/section_20_07.py`. Omitting the worker path skips two checks. The Linux environment used Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and Matplotlib 3.10.8 with Agg. Online manuals may describe different versions.

The first attempt to run test blocks individually omitted imported files. The final run used the repository’s chapter runners for Chapters 1–8. Two earlier fixtures failed. The Chapter 1 capstone now tests option 9 with negative basis points and option 10 as invalid. The Chapter 2 runner checks each expected error, empty results and rejections, and five zero counts. Both corrected runners passed all 56 interactive cases and 12 project cases respectively.

Book 1 reported 821 test methods across Chapters 3–8 and 18 (31, 101, 88, 149, 156, 132 and 164 respectively). The Chapter 3 doctests are separate. All 95 Book 2 section scripts in Chapters 1–3, 10–13 and 20–21 exited successfully. The 11 companion-code excerpts point to the named module under the relevant Book 2 chapter’s code directory. The log records final results for the covered suites.

Passage selection used search patterns and targeted review. Offsets refer to whitespace-normalized publisher text. Register row numbers include the header. The related test column identifies a representative check when available. Each finding is limited to the stated point. Reference indexes, undocumented assumptions and unmatched examples remain open. All 602 HTML pages, four assets and two directory URLs returned HTTP 200 with hashes matching the release. These checks verify delivery only.
## Sixth pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/2d48c94eeb764fe425f05e88a4469b302fc0dc3e) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/243924d2937e4239a613a679a9e28145f966ae63) · [Register](register.csv) · [Comparisons](pass6.csv) · [Open selections](open6.csv)

This pass selected 151 of 644 open citations. The 104 scoped comparisons cover 42 URLs and 77 pages, with 83 occurrences from Book 1 and 21 from Book 2. Another 15 [publisher links](background6.csv) explicitly labeled as background now carry that classification. These links provide no evidence for a calculation. Of the 151 selections, 32 remain open within the 525 still marked Further review. An additional 55 API name matches remain provisional. The updated register matches the external page and URL counts, including repetitions, for 2,219 occurrences on 543 pages excluding the author's GitHub links.

### Worked checks and references

- Book 1 §9.6 counts the intervals between deposit and valuation. Section 10.7 checks the level annuity and equal-growth cases directly from two discounted payments.
- Book 2 §5.9 compares deposit timing at a negative rate. Two deposits of 100 at −10% leave 171 at the beginning-of-period timing and 190 at the end-of-period timing. The timing factor in OpenStax §8.2 applies, but the text's unqualified larger-value conclusion assumes positive rates and payments.
- Book 1 §§11.4, 11.6–11.11, 11.13 and 11.14 replace nine general homebuying links with CFPB explanations of mortgage terms or Loan Estimate fields. These sources explain payment components and fees. A contractual payoff or legal APR still requires the applicable terms and rules.
- Book 1 §12.15 distinguishes published Treasury par yields from zero rates. A discount-factor ratio of 0.96/0.90 implies a one-year rate of 6.67% rounded. TreasuryDirect supports the semiannual convention for Treasury notes and bonds. The examples' other terms and coupon amounts are synthetic.
- Book 1 §13.3 separates the 8% pre-cost gain from 7.5% after trading costs and 6.5% after management fees. [Seven handbook rechecks](handbook6.csv) revisit existing evidence on fee basis, sub-year reporting and geometric linking. They do not add to the 104 new comparisons or establish GIPS compliance.

### Evidence and limits

[Independent checks](pass6_checks.py) · [Results](pass6_results.txt) · [Section results](pass6_sections.txt) · [Live comparisons](deployment6.csv)

Run `python pass6_checks.py` with the standard library. Python 3.12.16 passed 254 comparisons using synthetic scenarios, including exact rational cash-flow calculations. All 78 Book 1 suites in Chapters 9–13 passed 878 tests. All 40 Book 2 reference scripts in Chapters 3–6 exited successfully. The log lists exit codes and Book 1 test counts. These are Linux results.

Excerpts were selected with text patterns and targeted review. Register row numbers count the header as one. Search phrases and offsets refer to whitespace-normalized publisher text. Formulas may be flattened. A related calculation can apply to several rows. A source comparison covers the recorded point only. General references still need more specific evidence for some return, settlement and valuation claims.

The final HTTP checks covered 602 HTML pages, four assets and two directory URLs. All 608 ordinary URLs returned HTTP 200 with matching SHA-256 hashes. Book 2 §5.9 matched on recheck after an earlier response differed. Response hashes verify delivery of the published files. They do not test visual rendering.
## Fifth pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/c60124e83a8f6f70e8e7612ede176bcf9bb6a8c8) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/5da0497e015b0ff1b9790e8de23b0de29ed4429e) · [Register](register.csv) · [Pass 5 evidence](pass5.csv) · [Unresolved selections](open5.csv)

Of 746 occurrences awaiting review, this pass selected 190 across simulation, estimation, optimization, numerical methods, portfolio risk and Python implementation. It recorded 102 narrow comparisons on 77 pages against 59 distinct URLs. Book 1 accounts for 76 and Book 2 for 26. The 88 unresolved selections remain among the 644 entries marked Further review. The 55 API name matches are a separate provisional category. The complete register still reconciles to 2,219 page and URL pairs counting repeats on 543 pages.

### Five changes for readers

- Book 1 §17.6 and Book 2 §17.6 now explain why SLSQP omits multipliers for variable bounds. The independent check solves each portfolio with both bound and explicit inequality representations. The cap multipliers differ because the examples use different covariance matrices and caps. They are 0.076 and 0.028 respectively. Book 2 now cites the solver-specific manual.
- Book 1 §18.10 shows how zero losses in 100 independent trials can still give a one-sided 95% upper limit near 2.95%. Solving the zero-count equation agrees with SciPy's exact binomial interval. The statistics module citation supports the dispersion calculation only.
- Book 1 §18.12 shows how reseeding each path changes a three-draw loss count from one to zero. The example illustrates generator state, with too few draws for a risk estimate.
- Book 2 §18.7 links directly to SciPy's trapezoid documentation. Reversing both arrays changes the integral from 3 to −3. Ascending time is a model requirement for the forward integral.

### Reproduction and limits

[Independent checks](pass5_checks.py) · [Results](pass5_results.txt) · [Section runs](pass5_sections.txt) · [Deployment](deployment5.csv)

Run `python pass5_checks.py` with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. All 110 checks passed. The online manuals may describe newer versions. The 30 Book 1 suites in chapters 17–18 passed 332 tests and three additional SciPy examples ran. The first §17.14 test invocation lacked its companion module. The rerun used the preceding code block saved as financial_solver.py. All 40 Book 2 reference scripts in chapters 14, 16, 17 and 18 passed. The section log records the final exit codes.

Pattern-assisted matching selected excerpts and verified search phrases in whitespace-normalized source text. Row numbers include the register header. Offsets refer to the source document, including the complete PDF where a link has a page fragment. A finding covers the stated point only. Related checks can be shared and do not establish general theorems. Some remaining NumPy citations accompany standard-library code, and broad solver indexes need more specific support.

The 608 successful HTTP comparisons cover 602 HTML pages, four assets and two directory URLs. The plain URL for Book 2 §17.6 matched on recheck after a cache-bypassing retry. The final log records ordinary URLs. This also corrects the earlier description of six assets in the Pass 4 summary. Byte equality verifies delivery, not editorial completeness.

## Fourth pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/0f7a5f221475a015baef7d166b73ef06a31c1e6e) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/226f1e85c1bf2cef28b257469a34a9b646ac9853) · [Register](register.csv) · [Comparisons](pass4.csv) · [Open items](open4.csv)

This pass selected 186 of the 884 open occurrences in Book 1 chapters 7, 14–16 and 19, Book 2 chapters 16–17 and other pandas references. It moved 138 to scoped comparisons and left 48 open. One additional independence citation brings this pass to 139 comparisons on 74 pages against 90 distinct URLs. Book 1 accounts for 130 comparisons and Book 2 for nine. The updated register matches the page and URL counts for all 2,219 external citations on 543 pages, excluding links back to the author's repositories. There are 746 entries in Further review. Other categories, including 55 API name matches, have different evidence standards.

### Changes for readers

- Book 1 §§14.3–14.4 now point to Fraction for rational arithmetic. Section 14.5 separates the two-event rule from the four conditions for mutual independence of three events.
- Section 15.9 keeps rejection at equality and explains how switching to strict rejection changes interval endpoints. Section 15.10 distinguishes a fitted intercept from a through-origin regression. Section 15.13 shows how to exclude same-time observations from a backward join.
- Section 16.5 shows why columns must represent variables when the data have one row per date. The example specifies rowvar=False.
- Book 2 §17.7 distinguishes an externally funded fee from a sale that must also finance fees. For a USD 100,000 purchase the latter requires a sale of about USD 100,200.20. A USD 600,000 holding exceeds a 60% cap when measured against the remaining capital.

### Evidence and limits

The comparisons use pattern-assisted passage selection and source text checks. Each row addresses only the recorded point. Search terms locate the evidence in whitespace-normalized source text. Offsets refer to extracted text and can change with page layout. Register rows count the header as row one. A related test exercises a representative case and can recur across rows. A solver catalog alone cannot justify an optimality proof. Remaining gaps include constrained optimization, portfolio extensions, distribution definitions and general documentation links.

[75 checks](pass4_checks.py) · [Results](pass4_results.txt) · [Section runs](pass4_sections.txt) · [Live responses](deployment4.csv)

Run `python pass4_checks.py` with Python 3.12.16, pandas 2.2.3, NumPy 2.3.5, SciPy 1.17.0 and statsmodels 0.14.6 to reproduce the independent examples. Online manuals can differ from those versions. Seven Book 1 suites passed 12 tests each, including an exact tie assertion in §15.9. The section log records exit codes and summaries. All 20 Book 2 chapter 16 and 17 reference scripts passed. HTTP 200 responses and SHA-256 matches covered 602 HTML pages and six assets. Byte comparisons establish deployment consistency only.

## Third pass on 28 December 2026

[Published edition](https://github.com/sssamant21/python-financial-mathematics/commit/e890441dbc5725033a0040f1d7ede744fdcbfa0c) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/ddd5786efa5f15e1d224f7fab2effe47de6dfa2a) · [Current register](register.csv) · [Pass 3 comparisons](pass3.csv)

This pass compared 140 more citation occurrences with 90 distinct source URLs on 114 pages. Book 1 accounts for 49 occurrences and Book 2 for 91. One row covers the specific finding recorded, not every statement on a page.

### Changes for readers

| Section | Clarification |
| --- | --- |
| Book 1, 12.5 | FINRA Rule 11620 distinguishes cash and other trade cutoffs. Its 30-day monthly convention is separate from the actual-day teaching example. |
| Book 1, 17.9 | PCHIP preserves monotonicity and a continuous first derivative. The second derivative can jump at a knot. CubicSpline has a continuous second derivative. |
| Book 2, 18.4 | An exponential with no real root produces a Newton step small enough to trigger SciPy’s stopping test. The independent residual check gives about 0.368. |
| Book 2, 18.7 | For the square function at 0, 1 and 3, two default gradient calls give 1 at the middle point. Direct quadratic differentiation gives 2. |

### Evidence and limits

The comparison table records section identifiers, page excerpts, source URLs, search text and a narrow finding. A and B denote Books 1 and 2. The register row includes the header. An automated search located matching passages in the published pages and cited sources. Source offsets refer to whitespace-normalized extracted text. PDF offsets and mathematical typography can change with extraction. Use the search text and original document to inspect a match. The source index is local to this pass.

[Recalculation script](pass3_checks.py) · [67 passing checks](pass3_results.txt) · [Section regression results](pass3_sections.txt) · [Live deployment log](deployment3.csv)

Run the script with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0 to reproduce the tested environment. Checks include exact fractions, symbolic derivatives and limits, numerical counterexamples and library behavior. The 78 rows with a related probe can reuse the same test. Each test covers only its example. Documentation at a moving URL may describe a later release.

Both edited Book 1 listings passed 12 unit tests each. The SciPy interpolation snippet and the Book 2 checks for 18.4 and 18.7 also passed. All 602 HTML pages, two directory URLs and four assets matched the deployed revision by SHA-256. Only the four explanatory paragraphs changed in the published edition.

**The review remains open.** The further-review queue decreased from 1,024 to 884 occurrences. Other categories still include 403 focused runtime checks, 349 lab contracts, 55 API-name matches, 40 background sources and eight bibliographic entries. The 212 earlier scoped comparisons, 127 second-pass source comparisons and 140 third-pass comparisons remain limited to their recorded claims.

## Second pass on 28 December 2026

[Published changes](https://github.com/sssamant21/python-financial-mathematics/commit/8e74c720763df3dc4a023b77c1cfef9cace4a8ac) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/9d02611697edc3468863065db0ae91bc06bbc750) · [Current register](register.csv)

The second pass examined 476 additional citation occurrences across 302 pages. A citation can support one claim while other statements on that page remain unchecked. This is an interim audit.

| Evidence in this pass | Book 1 | Book 2 | Total |
| --- | ---: | ---: | ---: |
| Mathematical or financial source comparisons | 98 | 29 | 127 |
| Python usage compared with documented behavior | 173 | 176 | 349 |
| Total | 271 | 205 | 476 |

[Pass 2 evidence](pass2.csv) records a book excerpt or code location, the cited URL, a source search phrase and the narrow finding. The register line is the data row number including the header. The automated comparison used topic and call patterns to select excerpts and checked that the associated passage appeared in the extracted source. Character offsets refer to whitespace-normalized NFKC text from that snapshot. Use the search phrase if a publisher changes layout. Formula formatting may be flattened. Repeated findings apply the same rule in more than one place. A match does not verify every precondition, implementation or exercise. The 164 companion-code locations refer to the [Book 2 files checked](https://github.com/sssamant21/python-financial-mathematics/tree/3ab18470bcebae4f114eebe559faf379fb0de040/books/book-02-mathematical-foundations-for-finance-with-python).

### Findings and corrections

- [Eight handbook references](provisions.csv) now open the applicable GIPS provision. The annualization discussion distinguishes a calculated annual equivalent from a report for less than a year. The fee discussion keeps transaction costs separate from management fees. The time-weighted examples split the return path at investor flows. Applicability of the standards depends on the portfolio and reporting context.
- The Bank of England FAQ supports annual quotation with continuous compounding. The US Treasury FAQ supports the semiannual bond-equivalent convention. Matching frequencies alone cannot turn a par quote into a zero-coupon rate.
- Decimal construction from a float preserves the float value. A decimal string can encode a different number. The local context governs arithmetic. Fraction inputs, integer square roots and stable logarithmic and exponential increments were checked against their respective documentation.
- [Nineteen worked values](examples.csv) matched at the displayed precision. The [independent calculations](recalculate.py) use rational arithmetic and round only at comparison. A denotes Book 1 and B denotes Book 2. In A13.09 and B4.06, the same initial valuation and deposit lead to different returns because ending wealth is 144 and 152 respectively. Both are consistent.
- [271 Book 2 section check scripts](book2-checks.csv) exited successfully with Python 3.12.16 on Linux in the complete book checkout. An initial code-only run lacked Chapter 1 manuscript and data fixtures. The recorded rerun included them. This check count includes supplemental scripts. It is separate from the number of numbered sections or independent tests.
- [Deployment verification](deployment2.csv) matched all 602 HTML pages, two directory URLs and four assets. One initially stale page was fetched again at the clean URL and matched. All four named GIPS anchors were checked against the provision text.

### Remaining review

Of 2,218 occurrences, 1,024 still carry **Further review**. Another 55 have API name matches only, 40 are background sources and eight are bibliographic. The first pass’s 403 runtime-only entries and the 349 new usage comparisons do not establish all associated prose claims. Review the remaining cases by exact statement and assumptions, especially methodology claims linked only to general references.

## First pass snapshot


28 December 2026 · [Published changes](https://github.com/sssamant21/python-financial-mathematics/commit/5a139cb5b973d258d1e229c1421d3f47b643ed68) · [Book 1 source](https://github.com/sssamant21/python-financial-mathematics/commit/90a9cd28b013f5065ce923e3b7107e29e3877c32)

**Partial review.** The [register](https://github.com/sssamant21/python-financial-mathematics/blob/3ab18470bcebae4f114eebe559faf379fb0de040/books/book-02-mathematical-foundations-for-finance-with-python/validation/publication-review/claim-support/register.csv) indexes 2,218 third-party citations on 543 pages, including eight solution pages. Repository evidence, issue links and internal cross-references are outside these counts. Book 1 sections 21.17 and 21.18 use internal or repository references. An entry represents a citation occurrence, not an entire section or all claims associated with it.

## How to read the evidence

- [Scoped comparisons](scoped.csv) record 212 source-to-section comparisons across 173 pages. Each note names the particular proposition or narrower background point supported by the source. A repeated note applies the same source finding to several sections. Statements beyond that point still need review.
- [Python checks](runtime.csv) map 14 focused behavior probes on Python 3.12.16 to 873 page and citation combinations. A probe was reused when a page used the same construct and its cited documentation contained the relevant contract. These are not 873 distinct tests or executions of the books' examples. The register classifies 403 occurrences under runtime checks after giving scoped comparisons priority.
- 55 more occurrences have a matching API name only. Another 40 are background and eight are bibliographic. 1,500 remain in further review. Neither retrieval nor a name match establishes substantive support. Check remaining claims against source passages and independently derive examples before sign-off.
- [Corrections](corrections.csv) cover 23 citations on 22 pages. OpenStax’s glossary already defined the z-score. Section 6.1 adds worked examples. The drawdown citation now identifies Kaplan and coauthors and printed page 161. The Expected Shortfall link opens the full article at the proposition. MIT’s notes replace a course index for critical points. The Northwestern page identifies the book and errata, without providing full proofs.
- [Post-deployment log](live.csv) shows HTTP status and SHA-256 comparisons for 602 pages, two directory URLs and four shared assets. All matched. All nine destinations associated with the edits returned HTTP 200 and all seven fragments passed. Code blocks, mathematical markup text, page identifiers, local links and image paths were checked for preservation on the edited pages.

For the next pass, filter the register by page and scope. Prioritize the remaining quantitative claims, proofs and software version assumptions. General reading and author pages should be supplemented with precise passages when a claim depends on them.
