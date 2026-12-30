# Chapter 8 — Visualization for Financial Mathematics

**Current validation:** [Scoped runtime evidence](../qa/chapter-08-runtime/README.md) is recorded for this chapter. Final approval of the mathematics, writing, sources and platform coverage remains pending.

## Manuscript Status

| Section | Title | Status |
|---|---|---|
| 8.1 | [Why Visualization Matters](8.01-why-visualization-matters.md) | Scoped review recorded |
| 8.2 | [Matplotlib Fundamentals](8.02-matplotlib-fundamentals.md) | Scoped review recorded |
| 8.3 | [Line Charts](8.03-line-charts.md) | Scoped review recorded |
| 8.4 | [Financial Time-Series Charts](8.04-financial-time-series-charts.md) | Scoped review recorded |
| 8.5 | [Return Charts](8.05-return-charts.md) | Scoped review recorded |
| 8.6 | [Histograms and Return Distributions](8.06-histograms-and-return-distributions.md) | Scoped review recorded |
| 8.7 | [Scatter Plots and Relationships](8.07-scatter-plots-and-relationships.md) | Scoped review recorded |
| 8.8 | [Portfolio Visualizations](8.08-portfolio-visualizations.md) | Scoped review recorded |
| 8.9 | [Payoff Diagrams](8.09-payoff-diagrams.md) | Scoped review recorded |
| 8.10 | [Interest and Investment Growth Curves](8.10-interest-and-investment-growth-curves.md) | Scoped review recorded |
| 8.11 | [Sensitivity and Scenario Charts](8.11-sensitivity-and-scenario-charts.md) | Scoped review recorded |
| 8.12 | [Effective Financial Chart Design](8.12-effective-financial-chart-design.md) | Scoped review recorded |
| 8.13 | [Chapter Project — Financial Analytics Dashboard](8.13-chapter-project-financial-analytics-dashboard.md) | Scoped review recorded |
| 8.14 | [Exercises and Applied Problems](8.14-exercises-and-applied-problems.md) | Scoped review recorded |

[Companion solutions](8.14-solutions-and-reference-implementations.md) cover twenty chapter-wide problems with twenty passing reference tests.

The [Chapter 8 validation report](../qa/book1-audit/ch08_review.md) covers all 14 sections. This educational edition is available online. Independent review remains open.  
**Chapter status:** Reviewed, with twenty chapter-wide exercises and tested companion solutions.  
**Next:** 9.1 — The Time Value of Money.

## Publication Policy

Follow the locked Book 1 Master TOC v1.0 and the editorial workflow: Draft → Technical + Source Review → Production + Copyright Review → Revised Final / Canonical Edition. Retain verified primary references and original examples. Section 8.13 integrates validated CSV ingestion, a four-panel static dashboard, audit tables, and hashed evidence with sixteen passing acceptance tests and a visually inspected PNG. Section 8.12 adds a standalone chart-design lab with explicit coverage, direct labels, zero/missing distinctions, color and monochrome PNG review, SVG structure checks, and eight passing tests. Section 8.11 adds a standalone sensitivity/scenario lab with one-factor curves, joint-case differences, a two-factor grid, eight passing tests, and a visually inspected PNG. Section 8.10 adds a standalone growth-curve lab comparing interest conventions, credited-state steps, effective-rate equivalence, and linear/log scales, with eight passing tests and a visually inspected PNG. Section 8.9 adds a standalone terminal call/put payoff lab distinguishing payoff from no-carry premium-adjusted profit, with contract scaling, break-even checks, eight passing tests, and a visually inspected PNG. Section 8.8 adds a standalone portfolio lab distinguishing signed weights from absolute composition, with explicit cash/denominator policies, eight passing tests, and a visually inspected PNG. Section 8.7 adds a standalone scatter lab with labeled interval alignment, complete-pair coverage, descriptive correlation, eight passing tests, and a visually inspected PNG. Section 8.6 adds a standalone return-histogram lab covering explicit bin edges, missingness accounting, observed-sample shares, density-area normalization, eight passing tests, and a visually inspected PNG. Section 8.5 adds a standalone return-chart lab with signed interval bars, observed-zero and unknown-interval distinctions, strict linked paths, eight passing tests, and a visually inspected PNG. Section 8.4 adds a standalone UTC-aligned financial time-series lab with timezone-aware labels, repeated-hour checks, expected-grid coverage, eight passing tests, and a visually inspected PNG. Section 8.3 adds a standalone line-chart lab covering source missingness, explicit gap thresholds, and effective position-state step charts, with eight passing tests and a visually inspected PNG. Section 8.2 adds a standalone Matplotlib objects and export lab with eight passing tests, PNG visual inspection, and SVG structure validation. Section 8.1 includes a complete plotting lab with eight passing reference tests and a visually inspected PNG export.
