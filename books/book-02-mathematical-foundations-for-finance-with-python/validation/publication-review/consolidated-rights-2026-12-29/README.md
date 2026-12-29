# Attribution and publication review for both books

29 December 2026 · [Published revision](https://github.com/sssamant21/python-financial-mathematics/tree/b4054c263fe6f9491e2c9bbe5e95d61ab0294c6a) · [Book 1](https://sssamant21.github.io/python-financial-mathematics/) · [Book 2](https://sssamant21.github.io/python-financial-mathematics/book-2/)

**Editorial decision.** Retain the educational edition with four additional references and two expanded lecture credits. No unresolved example of copying requiring removal, an adaptation credit or a change of license emerged from the evidence examined. No new license was granted.

## Evidence consolidated

| Prior review | URLs recorded | Disposition |
|---|---:|---|
| [Cited material](../similarity-review-2026-12-29/README.md) and [four follow-up checks](../attribution-followup-2026-12-29.md) | 571 | Retain the corrected OpenStax, Johns Hopkins, GAIMME and Goldberg credits and the independently worded Matplotlib example. |
| [Public books, lectures and repositories](../extended-similarity-2026-12-29/README.md) | 978 | Retain the six revisions. Routine mathematical language and integer sequences alone do not identify a source. |
| [Publisher samples and companion files](../commercial-samples-2026-12-29/README.md) | 44 + 1,785 | Retain the four revisions. The similar Python signature in Book 1 §17.12 accompanies a different numerical difference scheme. |
| [Papers, finance sites, courses and Python tutorials](../research-and-online-review-2026-12-29/README.md) | 185 | Keep the cash-flow replacement for the loop and four revised explanations. The longest remaining word match in that pass identifies Goldberg’s credited paper. |

The five inventory CSVs contain 3,563 distinct URL strings and 3,562 distinct recorded extraction hashes. Two encodings of one LibreTexts integral chapter have the same digest. Files, editions and mirrors can refer to the same work. These counts describe prior screening, not a fresh download of all sources or a count of independent works. The review covered the records for prose, exercises, derivations, tables, numerical examples and code. It did not repeat every external comparison.

## Changes and checks

- Book 1 §15.7 adds Bradley Efron’s paper on the bootstrap alongside SciPy implementation guidance.
- Book 1 §21.17 credits Eric Zivot for the two-asset formula and identifies the exercise data as synthetic. Section 21.18 adds Greg Wilson and colleagues on reproducible work and now takes readers directly to the published second book.
- Book 2 §16.6 credits Dong C. Liu and Jorge Nocedal for the limited-memory method. It names Yudong Chen and Edgar Solomonik and identifies Michael T. Heath’s text in the slide credit. These sources support the mathematics. The scalar teaching code does not implement a full BFGS update.
- The four added links resolved. Bibliographic metadata was checked for both methods papers. Publisher access to full text can vary. The other two sources were checked for the two-asset formula and version control. The lecture titles and author credits were checked on the slides.
- The Book 1 notice now matches Book 2 on third-party rights. The [Book 1 authorization](../../../../book-01-python-foundations-for-financial-mathematics/qa/book1-audit/RIGHTS-AND-CANDIDATE.md) and [Book 2 release](../pages/release.md) document the distribution scope. Both books credit Surendra Samant. All 602 pages link to a copyright notice or reporting route. No third-party scripts or images are loaded by the HTML. The local break-even graph accompanies a numerical table. The Chapter 20 account helper credits an earlier section of this book.
- A separate comparison of whitespace-normalized paragraphs, preformatted blocks, block quotations and table rows of at least 35 words inside the two readers’ main elements found one exact cross-book repeat, the shared Windows test notice. This test cannot detect looser paraphrases.
- The [citation register](../claim-support/register.csv) matches all 2,223 source links by page, destination and label prefix, with repeated links counted separately. All numbered lessons now have an external reference. The site audit found 14,996 internal links including 5,572 fragments and no unresolved target. The release preserves 922 tables, 2,222 preformatted blocks and 18,516 math elements.

## Live verification

The [response log](responses.csv) includes 360 Book 1 pages, 242 Book 2 pages, two directory addresses, five shared assets and 872 Python and JSON downloads. Downloads were checked against the unchanged files before the HTML update. A preliminary request saw the preceding homepage during rollout. The retained HTML and shared asset requests ran after deployment with a release query. Every recorded response returned HTTP 200 and matched the published file by SHA-256. Run the [site audit](../combined-regression-2026-12-29/site_audit.py) against the linked published tree and the register in this revision to reproduce the structural checks.

Private course material, inaccessible books, unrecorded permissions, material missed by text extraction and substantially transformed works remain outside the assurance provided. This is an editorial review. Independent review and legal clearance remain separate.
