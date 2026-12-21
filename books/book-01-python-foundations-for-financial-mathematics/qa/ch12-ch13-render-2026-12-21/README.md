# Scoped static rendering and navigation — Chapters 12 and 13

Date: 2026-12-21. Exact baseline: `2b692a2d2d4c6bc93ae95b0254e9cabef302eee5`. The 32 numbered chapter manuscripts and two chapter indexes were fetched by pinned GitHub file blob metadata and matched to the local bytes before rendering. All four QA link targets outside the rendered chapters were fetched at the same revision and their Git blob identities retained in [pinned-files.tsv](pinned-files.tsv). Source files unchanged.

## Results

Pandoc 3.1.11.1 GFM input → HTML5 output, with code highlighting disabled; Python 3.12.16 and lxml parsed each rendered output in memory. Initial structural pass and strengthened pinned-manifest rerun are retained separately.

| Measure | Observed |
|---|---:|
| Rendered files | 34 |
| Headings and unique per-document heading IDs | 642 |
| Rendered tables with header rows and consistent row widths | 68 |
| Fenced blocks matched against rendered code text (ignoring terminal newlines) | 59 |
| Links rendered | 265 |
| Relative link occurrences | 54 |
| Distinct relative targets checked against pinned tree | 36 |
| Structural findings in defined predicates | 0 |

One H1 per file, no heading rank jumps, duplicate generated IDs, empty links, unexpected link schemes or selected active markup; 54 local links resolve to 36 distinct paths within the book. No local cross-document fragment links or images appeared. 211 external link occurrences were structurally parsed only, not network revalidated. Earlier reference availability and the Chapter 12/13 selected claim audits are separate evidence. The initial scan did not itself check missing target existence outside the local copy; the strengthened rerun checks all local files against the pinned manifest and requires remote-only targets to appear in that independently retrieved manifest.

## Reproduce

Copy [check_render.py](check_render.py) and [pinned-files.tsv](pinned-files.tsv) from this evidence directory. With Pandoc 3.1.11.1 and Python lxml available, run the checker against the Book 1 directory of the pinned baseline revision (the manifest records the prior tracker content; the current tracker is updated by the evidence commit). Alternatively materialize the two chapter directories at the baseline and supply the manifest for the independently verified QA targets.

```bash
python check_render.py books/book-01-python-foundations-for-financial-mathematics pinned-files.tsv
```

[Initial structural output](initial.txt) and [pinned rerun](rerun.txt) retained. Source file hashes also appear in output. This scoped automated render is not a GitHub UI screenshot, accessibility conformance audit, print/PDF layout review, or external acceptance. No new numerical tests, workflow counts or historical methods. All other chapters, final full-book rendering/attribution/dependency review, F32 broader scope, and release-readiness reconciliation remain open. F28/platform and independent review are deferred as documented.
