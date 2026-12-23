# Book 1 · Private publication candidate 01

**Decision — HOLD.** The HTML candidate is suitable for private author review. Author credit, publishing authority, distribution model and any third-party use remain unconfirmed. No byline, copyright holder, permission statement or distribution license has been inferred from the repository account. This record does not grant rights or authorize publication.

## Provenance

The [repository policy](https://github.com/sssamant21/python-financial-mathematics/blob/fbed28d6d05f8707000c073d0e1ecc07eaf4e236/README.md) calls for independently expressed content and references for verification. Policy describes intent. The three restoration commits below all contain a recovery note and were recorded under the same GitHub account on 27 August 2026. The files were subsequently [renamed](https://github.com/sssamant21/python-financial-mathematics/commit/235ab9a8f16d9ecd6178cd7623bb19c86864a328). The notices remain in the candidate, including the Chapter 1 index.

| Section | Restoration | Current text |
|---|---|---|
| 1.1 | [74313473](https://github.com/sssamant21/python-financial-mathematics/commit/743134730bb98ca9919cc12ca639d2d5031d67d3) | [Current section](../../chapter-01/1.01-what-is-financial-mathematics.md) |
| 1.2 | [2e8797b5](https://github.com/sssamant21/python-financial-mathematics/commit/2e8797b526428a3b08b6703d32ab3b4fbfec75d0) | [Current section](../../chapter-01/1.02-why-python-for-financial-mathematics.md) |
| 1.3 | [d63edb7e](https://github.com/sssamant21/python-financial-mathematics/commit/d63edb7ea20bfe77d7c33140ce427b68634d8570) | [Current section](../../chapter-01/1.03-python-in-finance-and-quantitative-computing.md) |

No separate signed grant, assignment or reuse authorization was identified in the reviewed project or matching file titles. A commit account cannot establish the responsible human authors, the scope of AI assistance, contributor agreements or employer ownership. These are outstanding factual questions. The absence of a public license alone does not prevent an authorized owner from publishing.

## Third-party material

The [prior review](PUBLICATION-ASSESSMENT.md) records 379 cited base pages and 259 prose comparisons. The [additional screen](reuse_screen.csv) compares preformatted listings and tables against 257 directly retrieved non-PDF reference URLs. On recheck, 185 pages supplied qualifying sequences, 68 had none and four SciPy requests failed again. The remaining 116 web-only sources and six PDFs fall outside this additional comparison.

The [script](reuse_screen.py) checks five consecutive nonempty lines after stripping margins and Python prompts, or ten consecutive normalized table cells. It examined 18,815 distinct listing sequences and 8,558 table sequences summed per page. No table sequence matched. The only listing match on each of three pages ([interpolation](https://fncbook.com/pwlin/), [integration](https://fncbook.com/integration/) and [Newton's method](https://fncbook.com/newton/)) was the integer sequence 1 through 5 on separate lines. [Section 2.8](../../chapter-02/2.08-range-and-financial-time-periods.md) generates this output with a range loop. No source-code import or reproduction is demonstrated by that overlap.

No specific borrowed asset requiring removal was established. These filters miss paraphrases, rearrangements, short extracts, external datasets and works outside the sample. Treat each [citation](citation_register.csv) as a source lead. For adapted material, check the exact version, required credit, distribution rights and any modifications. In particular, check the [OpenStax edition](https://openstax.org/books/principles-finance-2e/pages/preface) and [applicable terms](https://creativecommons.org/licenses/by-nc-sa/4.0/) before commercial use of adapted content. For copied Python examples, consult the [version-specific licensing information](https://docs.python.org/3/license.html). U.S. guidance on [permission](https://www.copyright.gov/help/faq/faq-fairuse.html) and [AI contributions](https://www.copyright.gov/ai/) informs this review. No legal certification is implied.

## Owner decision record

| Field | Current status | Evidence needed |
|---|---|---|
| Byline and rights holder | Awaiting confirmation | Exact credit, rights holder and authority to publish the manuscript and accompanying code, including the reconstructions |
| Contributors and tools | Awaiting confirmation | Human writing and revisions, AI involvement, coauthors, assignments and any employer interests |
| Third-party material | Awaiting confirmation | Confirm reference-only use or identify each reused item with location, creator, source edition, changes, terms, permission and required credit |
| Intended distribution | Awaiting confirmation | Commercial, free public or internal use, formats and intended license for examples |
| Final approval | Withheld | Separate release decision after incorporating the above and reviewing the resulting candidate |

## Candidate verification

The [pinned manuscript](https://github.com/sssamant21/python-financial-mathematics/commit/fbed28d6d05f8707000c073d0e1ecc07eaf4e236) and this checkpoint's optional private layout produced an offline HTML ZIP. Extract the archive and open index.html. The contents include review notes and links to pinned evidence. No review copy is a public edition.

- [Comparison](candidate_comparison.log) verified unchanged main text on all 358 source pages, unchanged section navigation, link destinations apart from revision pins, code, math and tables. All 360 archive members matched the checked files.
- [Static checks](candidate_proof.json) matched 330 tracker entries and 2,223 offline links. [Browser checks](candidate_browser.log) passed reflow on 359 pages, keyboard and scroll checks and 24 sampled axe scans. Eight contrast checks remained incomplete with separate solid-palette evidence. Screen-reader pronunciation and other browsers remain unverified.
- The numerical evidence is carried forward for unchanged content. The [existing deferrals](../RELEASE-SCOPE.md) and all 330 holds remain. Rebuild and recheck after adding confirmed credits and any required notices.

To reproduce, use the [proof environment](INTEGRATION.md) and pass --private-candidate after the output path to build_html_proof.py with a clean checkout of the pinned manuscript. This run used GitHub tree metadata in place of the two local Git queries. Run verify_candidate.py with the previous HTML directory and candidate HTML directory, then proof_checks.py and browser_review.py as in the prior procedure. The [listing screen](reuse_screen.py) takes the prior HTML directory and reads citation_register.csv. Network results may vary.
