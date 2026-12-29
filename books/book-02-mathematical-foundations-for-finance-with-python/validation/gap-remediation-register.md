# Book 02 — Coverage-gap remediation register

**Initial release scope (2026-12-21):** [User-authorized deferrals and required remaining verification](RELEASE-SCOPE.md). Platform-specific execution and external independent review remain open/deferred; all other feasible validation and final pinned regression remain required.

**Current assessment, 28 December 2026** — [Pinned regression and release decision](publication-review/final/README.md). All 658 commands met their expected outcomes on Linux at b0e3827. The records below describe earlier revisions. See the [90 category assessments](publication-review/final/coverage.csv) and [editorial and attribution findings](publication-review/final/editorial.md). The educational edition was approved and [published on GitHub Pages](publication-review/pages/release.md). See the release record for verification scope and deferred checks.

**Historical runtime evidence** — [e633c75](runtime-e633c75/README.md): 874 Python files compiled, 875 required blobs verified before/after, 440/441 discovered scripts passed in reconstructed source; the remaining script passed at the same pin in a [clean sparse checkout](runtime-e633c75/pinned-dependency.json). All 441 have passing evidence across two executions; later §17.6–17.7 changes have scoped reruns only. Historical single-run [930684b](full-runtime-930684b/README.md): 736 compiled, 431 scripts passed. All 38 selected COV categories remain partial.

**Updated:** 2026-11-22
**Scope:** Selected follow-ups after the 215-section substantive mapping pass.
**Disposition:** Thirty-eight COV categories partially addressed; none closed by this register.

This register separates concrete changes from remaining obligations. It is not a completion percentage for the ninety categories: categories differ in scope, overlap and contain manual proof/review requirements. Earlier chapter fixes remain in their own records.

| Category | Concrete result | Remaining scope | Evidence |
|---|---|---|---|
| COV-49 | Section 8.6 checks exact polynomial second-difference errors/orders and selected cancellation; two faulty variants detected. Section 8.6 complete PV-curvature scaling, signed-zero/final-output guards and years-first validation checked with independent references. Local Section 8.6 complete PV/first-sensitivity scaling, signed-zero/final-output guards and validation priority checked independently. Local complete Taylor/exact shocks, cancellation, signed-zero/product/sum conventions, final range and order/input priority checked independently. Local signed cash-flow aggregates now have exact-group cancellation, common-scale signed references, output/sign/input contracts and63 checks. Local polynomial/derivative complete-output, order/resource guard and128 predicates now checked. Local sampled quotient now has exact numerator/h²/output and callback contracts,70 predicates and reconciled legacy domain assertions. | Broader signed cash-flow/resource cases, arbitrary-degree polynomial resources and broader sampled-second-difference noise/conditioning cases and other noise/wrong-reference/range cases and independent review. | [Difference order](chapter-08-difference-order-followup.md) · [Next PV-curvature baseline](chapter-08-pv-curvature-range-baseline.md) · [PV-curvature follow-up](chapter-08-pv-curvature-range-followup.md) · [Next local PV baseline](chapter-08-section-06-pv-baseline.md) · [Local PV-copy follow-up](chapter-08-section-06-pv-followup.md) · [Next local shock baseline](chapter-08-section-06-shock-baseline.md) · [Local shock follow-up](chapter-08-section-06-shock-followup.md) · [Retained cash-flow baseline](chapter-08-cash-flow-derivatives-baseline.md) · [Signed aggregate follow-up](chapter-08-cash-flow-derivatives-followup.md) · [Section8.6 polynomial follow-up](chapter-08-section-06-polynomial-followup.md) · [Local sampled quotient](chapter-08-section-06-centered-followup.md) |
| COV-50 | Section 8.9 directly checks errors/gates, retains tolerances and rejects nonfinite computed estimates/errors.  Complete comparator sampled quotients and exact represented-report tolerance gates now have80 predicates,including subnormal false-pass/range rescues,callback and zero-sign contracts.  Selected ladder full report/error rows,late failures and caller prefix/output budgets now have25 predicates and exact replay. | Broader comparator/reference/range and independent review. | [Comparator audit](chapter-08-comparator-audit-followup.md)  [V-139 comparator](chapter-08-comparator-followup.md)  [V-143 ladder](chapter-08-ladder-followup.md) |
| COV-51 | Section 8.8 validates returned estimates and avoids Richardson intermediate overflow; selected perturbation/callback/denominator guards checked. Section 8.1 callback preflight/complete sampled quotients and Section 8.3 complete product/quotient derivatives checked. Section 8.3 average-cost and coverage value/derivative ranges and exact denominator policy checked. Section 8.3 discounted-payment complete scaling, callback behavior and zero/cancelled identities checked. Section 8.1 financial complete scaling/signed quotient and Section 8.3 centered wrapper delegation checked. Section 8.2 exact complete polynomial/point derivative, coefficient-output overflow and centered-copy contracts checked. Section 8.2 complete cost/marginal references and explicit final-rounding/overflow contracts checked. Section 8.4 chain callback result/order/error propagation and actual centered-copy quotients/guards checked. Section 8.4 variable-rate PV/sensitivity complete scaling, zero identities and retained factor-rate roundings checked. Section 8.4 discrete-compounding complete powers/coefficients, rounded-base samples and exact model exponents checked. Section 8.4 large integer count fallback and preserved working denominator/base boundaries checked. Section 8.4 nested-power complete polynomial rounding, signed tiny inputs and adjacent overflow boundary checked. Section 8.4 represented-base complete price and unchanged log-growth finite-output bounds checked. Section 8.5 exponential-derivative complete scaling, signed zero identities and final output guards checked. Section 8.5 logarithm complete quotient, signed outputs and explicitly retained rounded-domain gate checked. Section 8.5 complete accumulation values/sensitivities, signed-zero identities, final output guards and validation order checked. Section 8.5 complete PV/rate-sensitivity scaling, signed zeros, output guards and validation priority checked. Section 8.5 complete rate-shock scaling, exact shifted-rate/gap conventions, signed-zero identities and validation order checked. Section 8.5 log-return normalized far ratios, retained near-unity accuracy, finite-range bounds and validation checked. Section 8.5 complete stable exponential quotient scaling, exact sum/gap conventions, final output and validation checked. Section 8.5 centered wrapper now uses guarded exact sampled quotients; preflight, default step, callback traces, short circuit and original-exception identity checked. Section8.7 circle radicand and complete break-even value/sensitivity ranges,zero/output/validation contracts checked with142 predicates. Section8.7 complete positive-flow bond price/derivative/reciprocal,represented-base,final-range and validation/iteration contracts checked with177 predicates. Section8.7 complete circle/exposure ratios andcentered sampled quotients,zero signs,preflight/callback contracts checked with151predicates. Section8.8 complete sampled quotients/unrounded Richardson,controls/callback/zero/output contracts checked with179predicates andlegacy assertion reconciliation.  Section8.8 complete price/model-normalized sampled ratios now have84 independent-reference/contract predicates and54/44 scoped regression;initial mismatches retained.  Suggested-step independent epsilon roots and represented-grid/input/scale contracts now have77 predicates.  Selected bounded-noise/constant-cancellation/nearest-even quantization now have27 arithmetic predicates and23 separate accuracy diagnostics,10 outside nominal tolerance.  Preset cubic/quartic noisy-step sweep now records34 steps/86 callbacks with75 exact-error/report/budget predicates and replay.  Section8.9 complete financial factories now have130 independent-reference/input/report predicates,retained baseline mismatches and five-file/three-script scope.  Section8.10 rational/log copies now have65 independent high-precision predicates and complete-expression/final-range reporting;25 initial failures retained.  Section8.10 PV/shock facade now delegates complete reviewed expressions;69 high-precision/input/report predicates pass after29 baseline source mismatches.  Section8.10 centered wrappers now delegate reviewed complete quotients;68 numeric/preflight/callback predicates pass,15 initial failed predicates retained.  Section8.10 full fixed report now has38 independent leaf/JSON/CLI/isolation/priority predicates;initial pass/replay retained,no source change.  Section9.7 selected payoff/cap-floor values/slopes and explicit finite-payment policy now have182 predicates;8 initial policy fields/replay retained.  Section9.7 sampled difference reports now have111 complete quotient/preflight/callback predicates,13 initial numerical/policy failures retained,plus3 separate unequal-grid controls.  Section9.7 complete call-scenario reports now have130 predicates with rounded-spot/finite-factor gates retained;20 initial numerical/policy failures preserved.  Section9.8 complete parallel baseline/normalization has selected111 baseline/metadata predicates; legacy scenario helpers remain open.  Section9.8 represented-term helper now has137 collective seven-field/shape/iteration predicates;40 initial numerical/policy/collection failures retained.  Selected Section9.8 complete parallel row values/changes/errors and reported-error tolerance flags now checked with270 predicates;original cash/rate retained before rounding.  Selected original-input complete spot baseline/change/error fields and consumed-metadata/schema/iterator properties checked with147 predicates.  Selected Section9.9 complete baseline fields/latent normalization now checked with101 predicates.  Selected Section9.9 complete scenario endpoint/errors/bounds and reported-flag policy now checked with269 predicates.  Selected complete Section9.9 report fields/schema/metadata/grid/priority/JSON/aggregation contracts now checked with290 predicates;12 worked solutions andfive extension designs reviewed separately.  Selected9.10completeassessmentfields/assertioneligibilityandprintedroundingnowchecked;132assessmentpredicates,19single-paymentfields,nineprintedcomparisons. | Other helper copies,broader implicit conditioning/branch/noise andnumerical domains/ranges, integer bit-length resource limits and independent review.  Full spot numerical/report and independent policy/resource review remain open.  Broader spot/report policy/resources and project baseline/range/normalization remain open.  Project scenario/bounds/shifted-rate/report/provenance/policy resources remain open.  Complete project facade/assessment/provenance and independent numerical/policy/resource acceptance remain open.  Cumulative assessment,unimplemented extensions,provenance/resources/model/policy and independent acceptance remain open.  Exercise-specificE1–8/E14–16/E22andbroaderassessment/model/provenance/resourceacceptanceremainopen. | [Helper guards](chapter-08-helper-guards-followup.md) · [Section 8.1 earlier-helper baseline](chapter-08-earlier-derivative-guards-baseline.md) · [Section 8.1 earlier-helper follow-up](chapter-08-earlier-derivative-guards-followup.md) · [Section 8.3 product/quotient baseline](chapter-08-product-quotient-range-baseline.md) · [Section 8.3 analytic derivative follow-up](chapter-08-product-quotient-range-followup.md) · [Section 8.3 financial rational baseline](chapter-08-financial-rational-range-baseline.md) · [Section 8.3 financial rational follow-up](chapter-08-financial-rational-range-followup.md) · [Discounted-payment baseline](chapter-08-discounted-payment-range-baseline.md) · [Section 8.3 discounted-payment follow-up](chapter-08-discounted-payment-range-followup.md) · [Section 8.1 initial-PV baseline](chapter-08-initial-pv-range-baseline.md) · [Initial-PV follow-up](chapter-08-initial-pv-range-followup.md) · [Centered wrapper](chapter-08-centered-copy-followup.md) · [Next polynomial baseline](chapter-08-polynomial-range-baseline.md) · [Polynomial follow-up](chapter-08-polynomial-range-followup.md) · [Cost-output baseline](chapter-08-cost-output-baseline.md) · [Cost-output follow-up](chapter-08-cost-output-followup.md) · [Next chain callback baseline](chapter-08-chain-callback-baseline.md) · [Chain callback follow-up](chapter-08-chain-callback-followup.md) · [Next variable-rate PV baseline](chapter-08-variable-rate-pv-baseline.md) · [Variable-rate PV follow-up](chapter-08-variable-rate-pv-followup.md) · [Next discrete-compounding baseline](chapter-08-discrete-compounding-range-baseline.md) · [Discrete-compounding follow-up](chapter-08-discrete-compounding-range-followup.md) · [Next large period-count baseline](chapter-08-large-period-count-baseline.md) · [Large period-count follow-up](chapter-08-large-period-count-followup.md) · [Next nested-power baseline](chapter-08-nested-power-range-baseline.md) · [Nested-power follow-up](chapter-08-nested-power-range-followup.md) · [Next price/log-growth baseline](chapter-08-price-log-growth-baseline.md) · [Price/log-growth follow-up](chapter-08-price-log-growth-followup.md) · [Next exponential-derivative baseline](chapter-08-exponential-derivative-range-baseline.md) · [Exponential-derivative follow-up](chapter-08-exponential-derivative-range-followup.md) · [Next logarithm-derivative baseline](chapter-08-logarithm-derivative-range-baseline.md) · [Logarithm-derivative follow-up](chapter-08-logarithm-derivative-range-followup.md) · [Next accumulation baseline](chapter-08-accumulation-range-baseline.md) · [Accumulation follow-up](chapter-08-accumulation-range-followup.md) · [Next PV baseline](chapter-08-pv-range-baseline.md) · [PV follow-up](chapter-08-pv-range-followup.md) · [Next rate-shock baseline](chapter-08-rate-shock-range-baseline.md) · [Rate-shock follow-up](chapter-08-rate-shock-range-followup.md) · [Next log-return baseline](chapter-08-log-return-range-baseline.md) · [Log-return follow-up](chapter-08-log-return-range-followup.md) · [Next stable quotient baseline](chapter-08-stable-exponential-quotient-baseline.md) · [Stable quotient follow-up](chapter-08-stable-exponential-quotient-followup.md) · [Next centered-copy baseline](chapter-08-centered-05-baseline.md) · [Centered-copy follow-up](chapter-08-centered-05-followup.md) · [Next Section 8.6 curvature baseline](chapter-08-pv-curvature-range-baseline.md) · [Section8.7 circle/break-even](chapter-08-section-07-circle-break-even-followup.md) · [Section8.7 bond outputs](chapter-08-section-07-bond-followup.md) · [Section8.7 slopes/centered](chapter-08-section-07-slopes-centered-followup.md) · [Section8.8 complete quotients](chapter-08-section-08-complete-quotient-followup.md)  [V-134 financial](chapter-08-section-08-financial-followup.md)  [V-135 suggestions](chapter-08-suggested-step-followup.md)  [V-137 noise limits](chapter-08-noise-followup.md)  [V-138 sweep](chapter-08-noisy-sweep-followup.md)  [V-141 factories](chapter-08-factory-followup.md)  [V-146 assessment rational/log](chapter-08-assessment-rational-log-followup.md)  [V-148 PV/shock](chapter-08-assessment-pv-shock-followup.md)  [V-149 centered](chapter-08-assessment-centered-followup.md)  [V-151 chapter report](chapter-08-chapter-report-followup.md)  [V191 payoff/cap-floor](chapter-09-kinks-followup-r15.md)  [V192 differences](chapter-09-difference-followup-r16.md)  [V194 scenarios](chapter-09-scenario-followup-r17.md)  [V195 baseline/metadata](chapter-09-report-baseline-followup-r18.md)  [V197 scenario helper](chapter-09-scenario-terms-followup-r19.md)  [V198 parallel rows](chapter-09-parallel-rows-followup-r20.md)  [V200 spot](chapter-09-spot-followup-r21.md)  [V201 project baseline](chapter-09-project-baseline-followup-r22.md)  [V203 scenarios](chapter-09-project-scenario-followup-r23.md)  [V204 report](chapter-09-project-report-followup-r24.md)  [V206assessment](chapter-09-assessment-followup-r25.md) |
| COV-52 | Section9.5positive-flow reports have independent endpoint extrema,complete bound/error/utilization references and207source predicates plus13separate oracle-bound/nonvacuity controls.  Section9.5polynomialcomplete rationalrounding/remainder/bound contractnowhas117sourcepredicates+3separateexercisecontrols;tenprompt/solutionreviewsretained.  V216 now rejects corrupted zero/negative bounds in the reference predicate,uses error/bound-scaled allowance andadds durable negative controls. | Other bound flags/rounding allowances,broader interval/domain/resource regimes,polynomial/manuscript/exercise andindependentreview remainopen. | [Financial remainder reports](chapter-09-remainder-report-followup.md)  [Polynomial/manuscript](chapter-09-polynomial-contract-followup.md)  [Checker nonvacuity](chapter-09-lab-05-followup-r33.md) |
| COV-53 | Section9.8 one-shot spot shock metadata now binds exactly the consumed input; iterator/replay and single-traversal properties checked within111 scoped predicates.  Selected Section9.8 complete parallel row values/changes/errors and reported-error tolerance flags now checked with270 predicates;original cash/rate retained before rounding.  Selected original-input complete spot baseline/change/error fields and consumed-metadata/schema/iterator properties checked with147 predicates.  Selected Section9.9 complete baseline fields/latent normalization now checked with101 predicates.  Selected Section9.9 complete scenario endpoint/errors/bounds and reported-flag policy now checked with269 predicates.  Selected complete Section9.9 report fields/schema/metadata/grid/priority/JSON/aggregation contracts now checked with290 predicates;12 worked solutions andfive extension designs reviewed separately.  Selected9.10completeassessmentfields/assertioneligibilityandprintedroundingnowchecked;132assessmentpredicates,19single-paymentfields,nineprintedcomparisons. | Full report metadata/schema/provenance, scenario exact-value/error/tolerance stability and independent review remain open. Partially addressed, not closed.  Full spot numerical/report and independent policy/resource review remain open.  Broader spot/report policy/resources and project baseline/range/normalization remain open.  Project scenario/bounds/shifted-rate/report/provenance/policy resources remain open.  Complete project facade/assessment/provenance and independent numerical/policy/resource acceptance remain open.  Cumulative assessment,unimplemented extensions,provenance/resources/model/policy and independent acceptance remain open.  Exercise-specificE1–8/E14–16/E22andbroaderassessment/model/provenance/resourceacceptanceremainopen. | [V195 baseline/metadata](chapter-09-report-baseline-followup-r18.md)  [V198 parallel rows](chapter-09-parallel-rows-followup-r20.md)  [V200 spot](chapter-09-spot-followup-r21.md)  [V201 project baseline](chapter-09-project-baseline-followup-r22.md)  [V203 scenarios](chapter-09-project-scenario-followup-r23.md)  [V204 report](chapter-09-project-report-followup-r24.md)  [V206assessment](chapter-09-assessment-followup-r25.md) |
| COV-54 | Section9.1 complete discounted value/absolute sensitivity/analytic normalization/shocks checked with73 source predicates and5 supplemental unit controls;31 initial failures/replay retained.  Section9.1 demand/portfolio now has80 complete-range/normalization/report predicates;34 initial failed predicates and explicit three-probe dispositions retained.  Section9.2 point/arc/rate now has44 complete-product/quotient/domain predicates;13 initial failures/replay and three mapped probe resolutions retained.  Section9.2 constant/linear/income models now have94 complete-range/normalization/report/input predicates;39 initial failed predicates/replay and three mapped numerical-probe resolutions retained.  Section9.2 centered now has48 sampled-ratio/preflight/callback predicates;seven initial failures/replay and later scoped observation disposition retained.  Section9.3 affine/generic reports now have125 complete expression/preflight/callback predicates;39 initial failures/replay and signed-zero first correction retained.  Section9.3 standalone discounted value now has34 complete-expression/input/context predicates;eight initial failures/replay and saved-value scoped disposition retained.  Section9.3 discounted-shock reports now have158 complete-field/input/context predicates;52 initial failures/replay and three saved-probe scoped dispositions retained.  Section9.3 ladder/revenue now has118 prerequisite/model/report predicates;26 initial contract failures/replay and explicit design/range observation dispositions retained.  Section9.4 Taylor change now has56 complete-polynomial/input/selector predicates;18 initial numeric/policy failures/replay and scoped saved-case dispositions retained.  Section9.4 single-flow now has118 complete-field/input/context predicates;29 corrected-oracle baseline failures/replay,separate initial zero-sign oracle correction and scoped saved-case dispositions retained.  Section9.4 complete aggregate five-field references and explicit underflowed-leg eligibility now have108scoped predicates;single/portfolio shock contracts remain open.  Section9.4 complete single-flow shock/error reports now have131scoped predicates with explicit retained baseline eligibility;portfolio shock open.  Section9.4collective portfolio-shock reports now have126scoped predicates,aggregate eligibility aligned and complete latent error reporting;broader acceptance open.  Section9.6baselinewhole-report/list/latentnormalizationnowhas141sourcepredicates;parallel/spotprerequisitesandnumericremainopen.  Section9.6parallelcompletechange/errorreportsnowhave112sourcepredicates;fullbaselineprerequisiterestrictionretained,spotcontractsopen. Section 9.6 spot-curve complete reports now have 73 source predicates; spot-shock contracts remain open.  Section 9.6 spot-shock complete changes/errors now have 74 predicates, with baseline eligibility retained; broader review open. | Section9.4 portfolio aggregation/normalization,single/portfolio complete shock reports and broader conditioning,resources,financial/independent review remain open. | [V-152 discounted](chapter-09-discounted-followup.md)  [V-154 demand/portfolio](chapter-09-demand-portfolio-followup.md)  [V-156 point/arc/rate](chapter-09-rational-elasticity-followup.md)  [V-158 models](chapter-09-model-contract-followup.md)  [V-160 centered](chapter-09-centered-contract-followup.md)  [V-162 affine/report](chapter-09-affine-report-followup.md)  [V-164 discounted value](chapter-09-discount-value-followup.md)  [V-166 shock/error reports](chapter-09-shock-report-followup.md)  [V-168 ladder/revenue](chapter-09-ladder-revenue-followup.md)  [V-170 quadratic/selector](chapter-09-quadratic-contract-followup.md)  [V-172 single-flow](chapter-09-single-report-followup.md)  [Aggregate reports](chapter-09-portfolio-report-followup.md)  [Single shocks](chapter-09-single-shock-followup.md)  [Portfolio shocks](chapter-09-portfolio-shock-followup.md)  [Baselinesensitivity](chapter-09-baseline-sensitivity-followup.md)  [Parallelreports](chapter-09-parallel-report-followup.md) [Spot curve](chapter-09-spot-curve-followup-r13.md)  [Spot shock](chapter-09-spot-shock-followup-r14.md) |
| COV-55 | Section10.8 selected begin/end first-order and midpoint second-order timing ratios/coefficient checks,nonzero-PV ratio and applied units/limit/report crosswalk recorded ([V262](ch10-timing-lab-2026-11-22/README.md));[V263](full-runtime-timing-2026-11-22/README.md) full candidate runtime passed. Broader numerical/model/independent acceptance open.  Section10.7 fixed financial-integral/report now has an exact integrated-series oracle,derivative bounds,separate floating allowance and a smooth alias counterexample ([V256](ch10-finance-oracle-2026-11-22/README.md));[V257](full-runtime-quadrature-2026-11-22/README.md) full candidate runtime recorded. Broader numerical/resource/model/independent acceptance open.  Section10.7 complete refinement difference/divisor and explicit finite-sequence/preflight policies checked ([V255](ch10-refinement-2026-11-22/README.md)); finance/general error/resource acceptance remains open.  Section10.7 nominal binary-input grid, collapse/midpoint preflight and declared panel cap now checked ([V254](ch10-quadrature-grid-2026-11-22/README.md)); refinement/finance/general error and resource acceptance remain open.  Section10.7 complete binary-sample weighted sum/step output now has independent constant/symmetry/residual references and explicit final-range policy; grid/refinement/finance/resource acceptance remains open ([V253](ch10-weighted-quadrature-2026-11-22/README.md)).  Section 10.7 checks exact polynomial errors/orders/estimators and selected smooth exponential ratios; three faulty variants detected. | Broader report/error and financial-oracle scope; independent review. | [Quadrature order](chapter-10-quadrature-order-followup.md) |
| COV-59 | Section 11.9 retains limits/allowances and checks isolated gross/name/NAV-gap threshold breaches. | Selected Section 11.7 budget/threshold cases now checked; broader policy scope/units and independent review remain. | [Policy audit](chapter-11-policy-audit-followup.md) |
| COV-60 | Section 11.6 adds fixed residual norms and rational projection/scale/sign/label oracles. | Other report fields, relative-distance/cumulative scope and independent review. | [Projection audit](chapter-11-projection-audit-followup.md) |
| COV-61 | Section 12.5 rank_A no longer depends on target magnitude; column-equilibration policy disclosed; selected scale/zero/near-dependent cases added. | Larger pivot/scaling cases and independent numerical-rank review. | [Rank](chapter-12-rank-target-scaling-followup.md) |
| COV-62 | Section 12.9 retains aligned limits; controlled factor rejection and threshold/constructor/guardrail cases checked. | Broader ranges, source/version provenance and independent review. | [Factor audit](chapter-12-factor-audit-followup.md) |
| COV-64 | Selected Section 13.6 exact normalized-pivot boundaries and reordered-column rational least-squares references checked. | Selected basis-span reconstruction now checked; general near-dependence, Q/R identities and independent review remain. | [QR rank screen](chapter-13-qr-rank-followup.md) |
| COV-65 | Fixed Section 13.8 ridge positions, residuals, objectives, nonoptimal comparisons and selected positive-strength limit checked against exact rational references. | General weighted/regularized derivations, target/coefficient scaling, broader optimality and independent review. | [Ridge optimality](chapter-13-ridge-optimality-followup.md) |
| COV-66 | Section 13.9 direct invalid-input, report-field, standardized residual and repeated strict-JSON checks added. | Complete configuration/provenance, economic unit consistency, broader ranges and independent review. | [Project contract](chapter-13-project-contract-followup.md) |
| COV-67 | Twelve restricted SVD cases assert reconstruction, orthonormality, factor-order/sorted-summary conventions and thresholded solves. | Copied-reference reports, broader integration/range and independent review. | [SVD ordering](chapter-14-svd-order-followup.md) |
| COV-68 | Twelve selected repeated/near-repeated eigenpair cases check scaled closed-form values, projectors, residuals and reconstruction. | Unequal spectra, symmetry/gap boundaries, near-SPD pivots, broader range and independent review. | [Near-repeated spectra](chapter-14-near-repeated-followup.md) |
| COV-69 | Section 14.9 computes/reports covariance eigenpairs; closed-form roots, projectors and direct residual/reconstruction checks added. | Independent review and broader numerical/interface scope. Fixed compression bound and input/unit metadata now asserted. | [Eigenpairs](chapter-14-covariance-eigenpair-followup.md) · [Compression bound](chapter-14-compression-bound-followup.md) |
| COV-70 | Section 15.9 second-order contractions checked by a Decimal path expansion across nine shocks; signed/absolute portfolio errors implemented and asserted. | Final-assessment/shared-dependency coverage and independent derivation/unit review. | [Taylor](chapter-15-taylor-oracle-followup.md) |
| COV-71 | Section 15.2 finite-difference representability and denominator guards aligned with related helpers; boundary tests added. | Perturbation asymmetry, step accuracy/convergence and selected Hessian numerical benchmarks. | [Scalar difference](chapter-15-scalar-difference-followup.md) |
| COV-72 | Section 15.8 directly checks zero/adjacent iso-variance denominator and selected signed-rate/maturity-domain cases. | Applied/manual examples, covariance contracts, units, range and independent review. | [Level-set boundaries](chapter-15-level-set-boundary-followup.md) |
| COV-73 | Nine adjacent exact Armijo boundary cases, backtracking counts and selected stationary/stagnation/budget/no-descent paths checked. | Other optimizer copies, status/report boundaries and independent review. | [Optimizer statuses](chapter-16-optimizer-status-followup.md) |
| COV-74 |Section 16.9 now evaluates metrics, normalized loss/gradient and acceptance per candidate; independent residual metrics and selected failed candidates/holdout/budget cases checked. Sections 16.8–16.10 metric range correction, shared-helper integration and selected invalid inputs checked. Section 16.8 fit/curvature/gradient/weighted-loss range corrected with exact/Decimal references. Sections 16.9/16.10 normalized-rate/curvature/gradient range corrected and independently referenced. Section 16.10 now recomputes candidate metrics/derivatives with explicit provisional gates and failed scenarios. Sections16.9/16.10 normalized-loss overflow/collective-underflow corrected with independent Decimal references. | Broader price/residual/update range, limit sensitivity, configuration/provenance, invalid data, conditioning and independent review. |[Candidate acceptance](chapter-16-candidate-acceptance-followup.md) · [Metric range](chapter-16-residual-metric-followup.md) · [Calibration range](chapter-16-calibration-range-followup.md) · [Normalized range](chapter-16-normalized-calibration-followup.md) · [Final candidate validation](chapter-16-final-candidate-followup.md) · [Normalized loss](chapter-16-normalized-loss-followup.md) |
| COV-75 |Section 16.7 multistart roots/local classification and scaling references; Sections 16.2–16.4 stencil geometry/denominator correction with exact polynomial checks; Section 16.6 exact secant threshold/callback/range correction and combined Newton update range/scaling checks. Section16.10 selected written curvature4/1 objectives and real histories now have distinct exact references. Section16.8 lab step10 now has an exact fixed-model rank/null-family demonstration. | Broader derivative accuracy/range, nonlinear Newton/convergence scope, convexity proofs, exact cumulative objectives and independent review. |[Multistart](chapter-16-multistart-reference-followup.md), [scaling](chapter-16-scaling-reference-followup.md), [derivative boundaries](chapter-16-derivative-boundary-followup.md), [secant boundaries](chapter-16-secant-boundary-followup.md), [Newton range](chapter-16-newton-range-followup.md) · [Cumulative objectives](chapter-16-cumulative-objective-followup.md) · [Identifiability lab](chapter-16-identifiability-followup.md) |
| COV-76 | Section17.9 independent KKT rejection fields; Section17.4 exact adjacent-cap dual/activity references and six cap-zero multiplier families with isolated failures. | Broader tolerance units/scales, general degeneracy and independent review. | [KKT rejection](chapter-17-kkt-rejection-followup.md) · [Active boundaries](chapter-17-active-boundary-followup.md) · [Degenerate family](chapter-17-degenerate-multiplier-followup.md) |
| COV-77 | Section17.9 financial range guards, retained candidate/financial inputs and tolerance/model metadata; strict JSON and selected fresh-process determinism checked. Section17.7 exact represented covariance validity and finite variance/trade reporting checked in 15 targeted cases; 14 allocation-cap feasibility and rounded-weight boundary checks passed after four fixes. | Broader report/data/assumption governance, general input parsing, independent review and platforms. | [Financial range](chapter-17-financial-range-followup.md) · [Report contract](chapter-17-report-contract-followup.md) · [§17.7 boundaries](ch17-allocation-assumptions-2026-12-21/README.md) · [Cap feasibility](ch17-cap-feasibility-2026-12-21/README.md) |
| COV-78 | Section17.10 second-cap multiplier/certificate and false candidates; interval rounding correction; actual fixed-LP helper/certificate integration with exact vertex references and injected wrong-output detection. | Broader applied tasks, convexity/qualification/duality proofs and independent review. | [Final allocation](chapter-17-final-allocation-followup.md) · [LP integration](chapter-17-final-lp-integration-followup.md) |
| COV-79 | Section18.8 cached-sign bracket diagnostics; Section18.9 project trace, strict safeguard, terminal residual and exact callback-accounting checks across ten paths.  Section18.3 selected exact halving/error bounds and iteration/callback counts.  Section18.4 selected local Newton-order and actual hybrid callback/safeguard references. | Other numerical scales/evaluation-error paths, conditional continuity/uniqueness and independent review. | [Bracket audit](chapter-18-bracket-audit-followup.md) · [Project trace](chapter-18-project-trace-followup.md)  · [Bisection bounds](chapter-18-bisection-bounds-followup.md)  · [Newton order](chapter-18-newton-order-followup.md) |
| COV-80 | Section18.5 NPV/grid correction; interpolation/order/step oracles; shared differences/quadrature and scaled continuous-PV range corrections with retained failures/references.  Complete affine and polynomial evaluation now retains selected finite range values; 19 known polynomial references added.  Section18.2 selected tiny discount changes have59 independent Decimal references.  Section 18.2 annuity scaling and result-range checks.  Section 18.1 PV, diagnostics and cent rounding range.  Section 18.2 growth and discount range checks. | Broader interpolation/scale/conditioning,scan completeness,transcendental boundary accuracy and independent review. | [Root scan](chapter-18-root-scan-followup.md) · [Interpolation](chapter-18-interpolation-bound-followup.md) · [Order/step](chapter-18-order-step-followup.md) · [Differences](chapter-18-difference-range-followup.md) · [Quadrature](chapter-18-quadrature-range-followup.md) · [Continuous PV](chapter-18-continuous-pv-range-followup.md)  [Polynomial range](chapter-18-polynomial-range-followup.md)  · [Discount changes](chapter-18-discount-change-followup.md)  · [Annuity range](chapter-18-annuity-range-followup.md)  · [Range](chapter-18-pv-error-range-followup.md) · [Cents](chapter-18-cents-range-followup.md)  · [Compound range](chapter-18-growth-discount-range-followup.md) |
| COV-81 | Section18.9 error contracts; actual final solver/curve/sensitivity/PV integration; shared periodic valuation fixes false endpoint roots while preserving valuation versus discovery input rules. | Broader applied-negative cases,financial/data/model governance,general range and independent review. | [Errors](chapter-18-project-errors-followup.md) · [Methods](chapter-18-final-method-integration-followup.md) · [Studies](chapter-18-final-studies-followup.md) · [Final NPV](chapter-18-final-npv-followup.md) |
| COV-82 | Section 19.6 stage/controller/rejection policy checked with Fraction stability references and callback traces; nine faulty variants detected. Stage range, complete adaptive error/scale and equal half-step representability checked. Fixed-grid horizon alignment checked against independently derived balances and observed callbacks. Adaptive full and doubled trials checked against common represented endpoints and exact elapsed intervals. | Wider floating-time behavior, other adaptive failure modes and independent review. | [Adaptive policy](chapter-19-adaptive-policy-followup.md) · [Section 19.6 RK4 range baseline](chapter-19-rk4-stage-range-baseline.md) · [Section 19.6 RK4 range](chapter-19-rk4-range-followup.md) · [Fixed RK4 horizon baseline](chapter-19-rk4-fixed-grid-baseline.md) · [Fixed RK4 grid correction](chapter-19-rk4-fixed-grid-followup.md) · [Adaptive RK4 clock baseline](chapter-19-rk4-adaptive-grid-baseline.md) · [Adaptive RK4 clock correction](chapter-19-rk4-adaptive-clock-followup.md) |
| COV-83 | Section 19.9 retains validated inputs/schedule and model/policy metadata; selected negative-jump/adjacent-time/log and JSON cases added.  Section 19.7 explicit nonterminal continuation corrected for negative intermediate balances.  Section19.9 signed-flow adapter uses corrected depletion classification for actual event decisions. Section 19.9 complete signed transition range and actual simulator results checked. Section 19.9 depletion/jump ordering now precedes timestamp rounding; checked with actual boundary logs. Section 19.7 terminal ordering and finite crossing interpolation checked, preserving its exact-tie rescue policy. Section 19.7 standalone depletion threshold, finite-range behavior and actual assessment checked. | broader event numerics, cross-section policies and independent review. | [Transition range](chapter-19-project-transition-range-followup.md) · [Provenance](chapter-19-input-provenance-followup.md)  · [Nonterminal jumps](chapter-19-nonterminal-jump-followup.md)  · [Project depletion](chapter-19-project-depletion-range-followup.md) · [Section 19.9 event order baseline](chapter-19-project-event-order-boundary-baseline.md) · [Section 19.9 event ordering](chapter-19-project-event-order-followup.md) · [Section 19.7 terminal jump and interpolation baseline](chapter-19-jump-policy-crossing-baseline.md) · [Section 19.7 terminal jump and interpolation](chapter-19-jump-policy-crossing-followup.md) · [Section 19.7 standalone depletion baseline](chapter-19-standalone-depletion-boundary-baseline.md) · [Section 19.7 standalone depletion](chapter-19-standalone-depletion-boundary-followup.md) |
| COV-84 | Section 19.10 applied target adjustment and timed-deposit comparisons checked against independent analytical references.  Section 19.8 signed contribution-frequency order and Section 19.5 observed Euler stability paths.  Selected time-varying polynomial forcing and coupled RK4 stages independently checked.  Independent piecewise-flow integrals and logistic trajectory references added.  Section19.2 logistic ratio and quadratic singularity range corrections, retaining baseline failures.  Section 19.2 complete integrated-rate and scaled growth corrections.  Section 19.8 nominal/continuous conversion scaling and range corrected.  Section19.8 continuous/discrete balance scaling and large-frequency range corrected.  Section19.8 complete contribution accumulation and signed cancellation corrected.  Section19.8 exact depletion thresholds and finite-time range corrected. Section 19.8 complete affine Euler/RK4 method steps retain selected finite states with independent geometric references. Section 19.10 lab scope reconciled; selected account/depletion/deposit and affine step ranges corrected, with independent references and actual shared-helper/report observations. Section 19.8 extends the end-period exponent domain with selected independent bounds and discrete sums. Section 19.6 account benchmark reuses complete balance arithmetic and preserves its own underflow policy; actual assessment references checked. Section 19.5 complete Euler updates and represented time grids checked against independent balances, callback times and metadata. Section 19.5 strict amplification boundaries, rounded trajectories and complete account benchmark checked with independent references. Section 19.4 mean reversion, half-life, logistic range and assessment checked. Section 19.3 applied linear-account range and assessment checked. Section 19.1 introductory range, rate endpoint and assessment errors checked. | Broader frequency/range, other applied variants and independent review.  End-period abs(rate*years)>5000 remains outside the declared evaluation domain; broader rounding/cancellation work is open. | [Cumulative account](chapter-19-cumulative-account-range-followup.md) · [Cumulative steps](chapter-19-cumulative-step-range-followup.md) · [Cumulative scope](chapter-19-cumulative-scope-command-followup.md) · [Account steps](chapter-19-account-step-range-followup.md) · [Applied C/D](chapter-19-applied-target-timing-followup.md)  · [Frequency](chapter-19-contribution-frequency-followup.md) · [Euler](chapter-19-euler-stability-followup.md)  · [Forcing](chapter-19-time-varying-forcing-followup.md)  · [Piecewise](chapter-19-piecewise-continuity-followup.md) · [Logistic](chapter-19-logistic-trajectory-followup.md)  · [Logistic range](chapter-19-logistic-range-followup.md) · [Quadratic range](chapter-19-quadratic-range-followup.md)  · [Integrated growth](chapter-19-integrated-growth-range-followup.md)  · [Rate conversion](chapter-19-rate-conversion-range-followup.md)  · [Growth balances](chapter-19-growth-balance-range-followup.md)  · [Contribution balances](chapter-19-contribution-balance-range-followup.md)  · [Depletion range](chapter-19-depletion-classification-range-followup.md) · [Section 19.8 end-period extension](chapter-19-end-period-exponent-followup.md) · [Section 19.6 analytical account reference](chapter-19-rk4-account-reference-followup.md) · [Section 19.5 Euler range and grid](chapter-19-euler-range-grid-followup.md) · [Euler analytical boundaries](chapter-19-euler-analytical-boundary-followup.md) · [Section 19.4 transition range](chapter-19-equilibrium-transition-range-followup.md) · [Section 19.3 applied range baseline](chapter-19-linear-applied-range-baseline.md) · [Section 19.3 applied range follow-up](chapter-19-linear-applied-range-followup.md) · [Section 19.1 introductory model baseline](chapter-19-introductory-range-baseline.md) · [Section 19.1 range and assessment](chapter-19-introductory-range-followup.md) |
| COV-85 | Section 20.3 executable matrix/evidence promises narrowed to actual quadratic-form and fixed-assessment scope; independent exact matrix counterexample distinguishes symmetry from quadratic positivity. Section 20.5 selected vector-norm and scaled-residual design cases have exact references and actual scalar-helper checks. | General covariance/orthogonality, variable-rate composition, other lab promises, unit checks and independent review. | [Vector/residual design](chapter-20-vector-residual-design-followup.md) · [Invariant scope](chapter-20-invariant-scope-followup.md) |
| COV-86 | Section 20.7 validates and serializes before exclusive creation; actual retry, collision and pending-field checks retained. Bounded actual worker provenance checked for clean and dirty source observations, interpreter, argv and output. Ordinary write/close interruption and no-replace publication checked. | Crash/durability, wider source/environment/command coverage, evidence authenticity and independent approval remain open. | [Manifest preflight](chapter-20-manifest-preflight-followup.md) · [Section 20.7 execution provenance baseline](chapter-20-execution-provenance-baseline.md) · [Section 20.7 actual provenance](chapter-20-execution-provenance-followup.md) · [Section 20.7 interrupted-write baseline](chapter-20-manifest-interrupted-write-baseline.md) · [Section 20.7 manifest publication](chapter-20-manifest-publication-followup.md) |
| COV-87 | Section 20.5 now raises explicit numerical-range errors for unrepresentable error magnitudes; exact tolerance comparison remains independent; extreme/subnormal cases added. Section 20.2 annuity benchmarks retain exact complete arithmetic until final conversion; selected ranges and assessment values checked independently. Section 20.2 account/depletion and Section 20.3 transition composition now use a chapter-local complete-balance kernel with independent range and actual assessment checks. Section 20.2 complete PV/nominal conversion and Section 20.3 factor/PV/FV scaling corrected with independent direct and actual integration references. Section 20.3 raw quadratic and weight-feasibility range plus Section 20.2 two-by-two solve corrected with independent range and assessment checks. Section 20.4 discrete scaling and Section 20.6 rounded-term accumulation corrected with independent boundary oracles. Section 20.9 complete scaled terms and rounded-term totals checked through actual Section 20.10 delegation. | Section 20.6 now also validates numeric inputs/results and empty-portfolio rates. Other duplicated contracts/ranges, underflow interpretation and independent review remain. | [Project valuation](chapter-20-project-valuation-range-followup.md) · [Discrete range](chapter-20-boundary-discrete-range-followup.md) · [Aggregate range](chapter-20-metamorphic-aggregate-range-followup.md) · [Matrix/feasibility](chapter-20-invariant-matrix-range-followup.md) · [Linear benchmark](chapter-20-benchmark-linear-range-followup.md) · [Valuation benchmark](chapter-20-benchmark-valuation-range-followup.md) · [Invariant valuation](chapter-20-invariant-valuation-range-followup.md) · [Account benchmark](chapter-20-benchmark-account-range-followup.md) · [Invariant account](chapter-20-invariant-account-range-followup.md) · [Annuity benchmark](chapter-20-benchmark-annuity-range-followup.md) · [Error range](chapter-20-error-range-followup.md) · [PV contract](chapter-20-metamorphic-contract-followup.md) |
| COV-88 | F1–F8 traceability map; whole-stream cash-flow input preflight verified in both row orders, with a one-shot iterator check. Actual capstone run receipt binds six source files, argv and output; mutation and child failure checked. Seven selected implemented entry points reconciled with actual signatures, call forms and return fields. CF-04 splitting acceptance reconciled with independent rounded-term oracles and range exclusions. INT-01 convention-factor discrepancy checked against conversion-error propagation and independent factors. | Wider requirement evidence, provenance authentication and manual review. | [Requirements and preflight evidence](chapter-21-capstone-requirements-evidence-map.md) · [Chapter 21 integrated execution baseline](chapter-21-integrated-provenance-baseline.md) · [Chapter 21 integrated run receipt](chapter-21-integrated-provenance-followup.md) · [Implemented-interface baseline](chapter-21-implemented-interface-baseline.md) · [Implemented-interface reconciliation](chapter-21-implemented-interface-followup.md) · [CF-04 splitting-property baseline](chapter-21-splitting-property-baseline.md) · [CF-04 acceptance reconciliation](chapter-21-splitting-property-followup.md) · [INT-01 equivalent-factor baseline](chapter-21-equivalent-factor-property-baseline.md) · [INT-01 factor acceptance](chapter-21-equivalent-factor-property-followup.md) |
| COV-89 | Section 21.9 adds first-derivative finite-difference diagnostics, deterministic JSON, selected schema and injected failure propagation checks. | Broader interfaces, error paths and independent review. | [Integrated diagnostics](chapter-21-integrated-diagnostics-followup.md) |
| COV-90 | Sections 21.3–21.7 retain selected fractional-horizon, conversion, valuation, derivative, Taylor, replication allocation and account checks, including the actual integrated fields. Section 21.4 complete centered stencil range, cancellation and actual diagnostic checked. | Wider sensitivity and account ranges, proofs, units and independent review remain open. | [Rate range](chapter-21-capstone-rate-range-followup.md) · [Sensitivity range](chapter-21-capstone-sensitivity-range-followup.md) · [Replication](chapter-21-capstone-replication-range-followup.md) · [Allocation](chapter-21-capstone-allocation-range-followup.md) · [Account range](chapter-21-capstone-account-range-followup.md) · [Section 21.4 central-difference baseline](chapter-21-central-difference-range-baseline.md) · [Section 21.4 complete central difference](chapter-21-central-difference-range-followup.md) |

The initial seven follow-ups through Section 21.9 are included in the [full runtime refresh](runtime-refresh-2026-10-29.md) at `37aac57a72303a6d4178790f8d172495e2bc0ada`: 444/444 compiled files; 233/233 script exits zero. The subsequent Chapter 14 compression-bound change has a 21-file/11-script scoped pass; Chapter 16 candidate acceptance has a 20-file/10-script scoped pass. Chapter 20 error-range reporting has a 19-file/10-script scoped pass. These follow the earlier full run. This execution evidence does not close the remaining column.

## Next executable and manual work

1. Section 14.9's selected compression-bound assertions are complete; continue the remaining numerical-contract/oracle obligations and independent review.
2. Continue numerical-contract and oracle items from the [prioritized queue](substantive-coverage-index.md), preserving exact expected behavior and scope.
3. Review unasserted exercise/proof, unit, model-assumption and editorial obligations with named independent reviewers.
4. Complete navigation/environment/release gates in the [review checklist](remaining-review-checklist.md).

When closing an item, record the exact sub-obligation, reviewer/evidence and revision; never promote the whole category solely because one selected example passed.

Section 18.8's subsequent bracket-audit change has a 21-file/11-script scoped pass; it is not included in the earlier full-book run.

Section 17.9's subsequent checker-only KKT follow-up has a 20-file/10-script scoped pass and is not included in the earlier full-book run.

Section 17.9's subsequent financial-range change has a 20-file/10-script scoped pass and is not included in the earlier full-book run.

Section 17.10's final-allocation change has a 20-file/10-script scoped pass and follows the earlier full-book run.

Section 12.9's subsequent factor-audit change has a 21-file/11-script scoped pass and follows the earlier full-book run.

## Full execution reconciliation — second refresh

All code follow-ups recorded above through the factor audit are included in the [second full-book refresh](runtime-refresh-2026-10-29-r2.md): 444 sources compiled and 233 scripts exited zero at `7ee99f60d5089510f860a0b6f695f971beb2eac6`, with 445 required sources/fixture blobs verified. Earlier statements about subsequent scoped-only changes remain historical; this shared run now covers them. Fourteen categories remain partially addressed; no independent closure or approval is inferred.

Section 10.7's subsequent checker follow-up has a 21-file/11-script scoped pass and is not included in the second full-book refresh.

Section 8.6's subsequent checker follow-up has a 21-file/11-script scoped pass and follows the second full-book refresh.

Section 8.9's comparator change has a 21-file/11-script scoped pass and follows the second full-book refresh.

Section 8.8's helper changes have a 21-file/11-script scoped pass and follow the second full-book refresh.

Section 8.8's [normalized-sensitivity follow-up](chapter-08-sensitivity-range-followup.md) extends COV-51 with zero-normalizer/nonfinite report guards and independent stencil-ratio checks. Its 21-file/11-script scoped pass follows the second full-book refresh. The selected category count remains eighteen.

Section 11.6's projection-report change has a 21-file/11-script scoped pass and follows the second full-book refresh.

The [Section 11.4 relative-distance follow-up](chapter-11-relative-distance-followup.md) extends COV-60 with independent denominator/norm and boundary checks. Its 21-file/11-script scoped pass follows the second full-book refresh; the selected category count remains nineteen.

Section 11.9's policy-audit change has a 21-file/11-script scoped pass and follows the second full-book refresh.

The [Section 11.7 budget follow-up](chapter-11-budget-boundary-followup.md) extends COV-59 with isolated budget and adjacent constraint-threshold cases; its 21-file/11-script pass follows the second full-book refresh. The selected count remains twenty.

The [Section 11.10 final nonfinite follow-up](chapter-11-final-nonfinite-followup.md) extends COV-60 with direct final-module validation and selected overflow paths. Its 21-file/11-script scoped pass follows the second full-book refresh; twenty selected categories remain partially addressed.

The [third full refresh](runtime-refresh-2026-10-29-r3.md) includes all prior Chapter 8/10/11 code follow-ups: 444 files compiled, 233 scripts passed and 445 required blobs verified before/after. The new Chapter 13 checker follows that full run.

## Selected Chapter 13 QR rank-screen follow-up — 2026-10-29

[New evidence](chapter-13-qr-rank-followup.md): exact selected normalized-pivot boundaries across four common scales and an independently known least-squares solution under column/target-label permutations. All 22 Chapter 13 files compiled and 12 scripts passed. Solver unchanged; COV-64 partially addressed, with general near-dependence, Q/R identities, basis-span reconstruction and independent review still open. This checker follows the third full-book runtime refresh.

## Selected fixed-model ridge follow-up — 2026-10-29

[Exact-objective evidence](chapter-13-ridge-optimality-followup.md) partially addresses COV-65: four positive ridge strengths, twelve nonoptimal objective comparisons and a six-point limit sequence. All 23 Chapter 13 files compiled and 13 scripts passed. The helper remains a fixed two-identical-column model with positive strength required. Broader weighted/regularized, scaling and independent-review obligations remain open; this scoped run follows the third full-book refresh.

## Selected project-contract follow-up — 2026-10-29

[Section 13.9 evidence](chapter-13-project-contract-followup.md) partially addresses COV-66 with direct nonfinite/bool, scale/limit, label/shape/unit-metadata rejection and selected report/strict-JSON checks. All 24 Chapter 13 files compiled and 14 scripts passed. Economic unit consistency, complete retained inputs/provenance, broader ranges and independent review remain open. This scoped run follows the third full-book refresh.

## Selected reordered basis-span follow-up — 2026-10-29

[Section 13.2 evidence](chapter-13-basis-span-followup.md) extends partial COV-64 remediation: eighteen permutation/scale cases with exact selected-basis coordinates reconstruct every original column and a separately chosen exposure. All 25 Chapter 13 files compiled and 15 scripts passed. General near-dependence, Q/R identities and independent review remain open. This scoped run follows the third full-book refresh; twenty-three selected categories remain partially addressed.

## Selected null-basis follow-up — 2026-10-29

[Section 13.3 evidence](chapter-13-null-basis-followup.md) extends COV-64 with 72 selected known-rank cases, exact returned-vector Az=0 identities, free-coordinate independence and unchanged exposures under null-space shifts. All 26 Chapter 13 files compiled and 16 scripts passed. General near-dependence, Q/R identities and independent review remain open. This scoped run follows the third full-book refresh; twenty-three categories remain partially addressed.

## Selected near-repeated spectral follow-up — 2026-10-29

[Section 14.1 evidence](chapter-14-near-repeated-followup.md) partially addresses COV-68 with twelve closed-form value/projector and normalized residual/reconstruction checks. The coordinate-direction fallback below the gap cutoff is explicitly approximate for nonzero off-diagonals. All 22 Chapter 14 files compiled and 12 scripts passed. Broader spectrum/range, symmetry, Cholesky and independent-review obligations remain open. This scoped run follows V-34; twenty-four selected categories are partially addressed.

## Selected near-SPD Cholesky follow-up — 2026-10-29

[Section 14.5 evidence](chapter-14-near-spd-followup.md) extends COV-68 with exact dyadic determinant/pivot references, factor/reconstruction/forward/backward-solve checks and singular/indefinite boundary rejection. All 23 Chapter 14 files compiled and 13 scripts passed. Nondyadic rounding, arbitrary right-hand-side conditioning, broader ranges and independent review remain open. This scoped run follows V-34; twenty-four categories remain partially addressed.

## Selected restricted-SVD ordering follow-up — 2026-10-29

[Section 14.6 evidence](chapter-14-svd-order-followup.md) partially addresses COV-67 with twelve reconstruction, direction-orthonormality, sorted-summary and thresholded-solve cases. Factor-order directions must be paired with original magnitudes, not blindly zipped with the sorted summary. All 24 Chapter 14 files compiled and 14 scripts passed. Reference-report/integration and independent-review scope remains open. This scoped run follows V-34; twenty-five selected categories remain partially addressed.

## Full execution reconciliation — fourth refresh

[V-35 evidence](runtime-refresh-2026-10-29-r4.md) covers all eight subsequent Chapter 13/14 checkers at `3e185649bf53f5a72ad9e1869d17762110444a26`: 452 files compiled, 241 scripts passed and 453 source/fixture blobs verified before/after. Earlier scoped-only wording is historical. Twenty-five categories remain partially addressed; independent review and approval remain pending. Next executable investigation: COV-68 Section 14.1 unequal-spectrum small-eigenvalue cancellation, using an exact/high-precision reference before any correction.

## Unequal-spectrum correction — 2026-10-29

[Section 14.1 evidence](chapter-14-unequal-spectrum-followup.md) records a confirmed representable-small-eigenvalue cancellation defect, its original regression failure and corrected exact/Decimal references. All 25 Chapter 14 files compiled and 15 scripts passed. This source change follows V-35; a new full-book run is not claimed. COV-68 remains partially open and twenty-five categories remain partially addressed. Next executable item: Section 14.2 duplicate spectral path against the unequal-spectrum references; independent review/platform/release gates remain pending.

## Spectral-report integration and correction — 2026-10-29

[Section 14.2 evidence](chapter-14-spectral-report-followup.md) confirms the shared Section 14.1 solver path and corrects one-shot input reuse and squared-norm underflow. The original checker failure and tiny-error probe are retained; all 26 chapter files compiled and 16 scripts passed after correction. This scoped change follows V-35. Twenty-five categories remain partially addressed. Next executable item: Section 14.1 off-diagonal averaging/symmetry boundary; broader numerical, platform and independent-review gates remain open.

## Symmetry-policy boundary follow-up — 2026-10-29

[Chapter 14 evidence](chapter-14-symmetry-policy-followup.md) adds nine adjacent represented-threshold cases, exact-versus-tolerant symmetry contrast and three subnormal midpoint cases. No implementation change was justified; the manuscript now states the policies and absolute floor. All 27 chapter files compiled and 17 scripts passed. This checker addition follows V-35; twenty-five categories remain partially addressed. Next executable item: Section 14.5 tiny nondyadic reconstruction norms, then full-book runtime refresh after related fixes. Independent review, environment and release gates remain pending.

## Tiny Cholesky diagnostic correction and V-36 — 2026-10-29

[Correction evidence](chapter-14-cholesky-norm-followup.md) retains an original zero-error underflow failure and five Decimal norm/solve-report cases; all 28 Chapter 14 files compiled and 18 scripts passed. [V-36 full execution](runtime-refresh-2026-10-29-r5.md) subsequently compiled 456 sources and passed 245 scripts with 457 verified blobs at `82ec4d155b0b370008fab16f42a9781b7c4cd322`, covering all four recent checker additions and spectral/Cholesky corrections. Twenty-five categories remain partially addressed; independent review and release gates stay open. Next executable item: COV-67 Section 14.8/14.10 literal-report versus computed-factor integration and meaningful fault detection.

## Computed diagnostic integration follow-up — 2026-10-29

[Section 14.8 evidence](chapter-14-diagnostic-integration-followup.md) replaces literal-factor diagnostics with actual helper calls and independently recomputed errors, retaining known numeric checks. Four helper calls are observed and five wrong outputs detected. All 29 chapter files compiled and 19 scripts passed. This source/checker change follows V-36; twenty-five categories remain partially addressed. Next executable item: Section 14.10 reference-report integration under COV-67. Broader numerical, independent-review, environment and release gates remain pending.

## Final-assessment integration follow-up — 2026-10-30

[Section 14.10 evidence](chapter-14-final-integration-followup.md) propagates computed helper results and recomputes factor/matrix diagnostics. Four helper calls and five corrupted outputs are checked; all 30 chapter files compiled and 20 scripts passed. This source/checker change follows V-36; twenty-five categories remain partially addressed. The selected 14.8/14.10 wiring obligation is addressed, while COV-67 and independent review remain open. Next executable item: Chapter 15 COV-71 Hessian finite-difference accuracy/convergence and representability, beginning with its coverage map. Environment and release gates remain pending.

## Selected Hessian accuracy follow-up — 2026-10-30

[Chapter 15 evidence](chapter-15-hessian-accuracy-followup.md) checks 18 analytic Hessian entries against independent 90-digit direct-valuation stencils at one interior input, with selected second-order ladders and rate-time block integration. These stencils are supplemental references, not a production numerical Hessian API. All 22 chapter files compiled and 12 scripts passed; implementation unchanged. COV-71 remains partially open and twenty-five categories remain partially addressed. This checker follows V-36; next executable item is Section 15.9 centered Jacobian-column convergence and selected cancellation/asymmetry. Independent-review, platform and release gates remain pending.

## Production-float Jacobian accuracy follow-up — 2026-10-30

[Section 15.9 evidence](chapter-15-jacobian-accuracy-followup.md) checks eighteen float-column/reference pairs, four selected second-order ladders, three tiny-step cancellation cases and one unequal represented-offset case. The manuscript clarifies approximation limits; implementation unchanged. All 23 chapter files compiled and 13 scripts passed. This follows V-36; twenty-five categories remain partially addressed. Next executable item: COV-72 Section 15.8 zero iso-variance denominator and rate-sign-crossing/domain rejection, followed by full-book reconciliation. Independent-review, environment and release gates remain pending.

## Level-set boundary follow-up and V-37 — 2026-10-30

[Section 15.8 evidence](chapter-15-level-set-boundary-followup.md) adds selected zero/adjacent iso-variance and signed-rate/maturity-domain cases; implementation unchanged. All 24 Chapter 15 files compiled and 14 scripts passed. [V-37 full evidence](runtime-refresh-2026-10-30.md) subsequently compiled 461 sources and passed 250 scripts with 462 hashes verified before/after at `28af429b7695520536cf4a3384af1318614e31aa`. This covers all recent scoped integrations and accuracy checkers. Twenty-six categories are partially addressed; independent review and approval remain pending. Next executable item: Section 15.8 finite rate-shock addition and extreme intermediate range with independent level-preservation references.

## Adjusted-maturity range correction — 2026-10-30

[Section 15.8 evidence](chapter-15-maturity-range-followup.md) retains three original range-failure probes and the regression failure; the correction preserves the represented quotient through exact rational intermediates and states final range/underflow rejection. Eight Decimal references and five rejection cases pass; all 25 chapter files compiled and 15 scripts passed. This source/checker change follows V-37; twenty-six categories remain partially addressed. Next executable item: COV-72 Sections 15.4/15.6 covariance symmetry/PD and gradient/Hessian consistency. Independent-review, platform and release gates remain pending.

## Covariance derivative consistency correction — 2026-10-30

[Sections 15.4/15.6 evidence](chapter-15-covariance-consistency-followup.md) retains a confirmed accepted-asymmetry derivative inconsistency and original regression failure. Shared symmetric normalization/finite PD screening now passes three covariance cases, nine exact-quadratic references and selected rejection cases; all 26 chapter files compiled and 16 scripts passed. This source/checker change follows V-37. Twenty-six categories remain partially addressed. Next executable item: covariance determinant underflow/cancellation benchmarks, then full-book reconciliation of the maturity/covariance changes. Independent-review, platform and release gates remain pending.

## Covariance screen benchmarks and V-38 — 2026-10-30

[Exact-reference screen evidence](chapter-15-covariance-screen-followup.md) records three exact-PD exclusions from the limited float determinant contract, three accepted near-PD cases and two non-PD cases. Implementation unchanged; all 27 Chapter 15 files compiled and 17 scripts passed. [V-38 full evidence](runtime-refresh-2026-10-30-r2.md) subsequently compiled 464 sources and passed 253 scripts with 465 hashes verified before/after at `378775bc25034f5551f1d1efa51d836da77d6737`, including all maturity/covariance corrections. Twenty-six categories remain partially addressed. Next executable item: Chapter 16 COV-73/75 optimizer status/scaling obligations from its coverage map; independent-review, platform and release gates remain open.

## Optimizer status and Armijo follow-up — 2026-10-30

[Chapter 16 evidence](chapter-16-optimizer-status-followup.md) adds nine adjacent sufficient-decrease cases, objective/backtracking counts and selected stationary/stagnation/budget/no-descent states. All 21 chapter files compiled and 11 scripts passed; implementation unchanged. This checker follows V-38; twenty-seven categories are partially addressed and COV-73 remains open. Next executable item: Section 16.7 multistart/best-observed independent stationary-cubic roots and local classification; no global-optimum certification. Independent-review, platform and release gates remain pending.

## Independent multistart reference follow-up — 2026-10-30

[Section 16.7 evidence](chapter-16-multistart-reference-followup.md) checks four default starts against independent 80-digit stationary roots/objectives and curvature classification, plus real failed/mixed pools. Gradient-tolerance at the middle local maximum explicitly preserves the distinction from a minimum/global certificate. All 22 chapter files compiled and 12 scripts passed; implementation unchanged. This follows V-38; twenty-eight categories are partially addressed. Next executable item: Section 16.7 scaling transforms, Hessian condition and stable-step bounds with units explicit. Independent-review, platform and release gates remain pending.

## Scaling references and V-39 — 2026-10-30

[Section 16.7 evidence](chapter-16-scaling-reference-followup.md) independently checks Hessian transforms/condition numbers, four coordinate round trips, twelve curvature stencils and six real scalar stable/boundary/unstable mode runs. All 23 Chapter 16 files compiled and 13 scripts passed; implementation unchanged. [V-39 full evidence](runtime-refresh-2026-10-30-r3.md) then compiled 467 sources and passed 256 scripts with 468 hashes verified before/after at `18be350b40cc2a0a963e0c5fd91b793cf0c3c634`, covering all three Chapter 16 follow-ups. Twenty-eight categories remain partially addressed. Next executable item: COV-75 Sections 16.2–16.4 derivative representability and denominator extremes. Independent-review, environment and release gates remain pending.

## Derivative boundary correction and V-40 — 2026-10-30

[Sections 16.2–16.4 evidence](chapter-16-derivative-boundary-followup.md) retains collapsed-stencil/denominator failures, adds pre-callback geometry/range validation and finite callback checks, and passes 35 guard cases, nine exact polynomial pairs, one unequal-offset case and three nonfinite-result cases. All 24 Chapter 16 files compiled and 14 scripts passed. [V-40 full execution](runtime-refresh-2026-10-30-r4.md) then compiled 468 sources and passed 257 scripts with 469 required hashes verified before/after at `fe24a814a26fb542c7b5d6e0f34a0df8ff6eb6a7`. This covers the three source corrections and new checker after V-39. Twenty-eight categories remain partially addressed; none is closed by the register. Next executable item: COV-75 Section 16.6 scalar secant-curvature product/threshold and callback boundaries, with exact represented-number expectations. Independent-review, supported-platform and release gates remain pending.

## Scalar secant boundary correction — 2026-10-30

[Section 16.6 evidence](chapter-16-secant-boundary-followup.md) preserves four original probes and a failing regression, corrects exact represented-product threshold comparison and callback/quotient validation, and passes twelve exact quadratic pairs, six adjacent-threshold gates, one rounded-product boundary, two absolute-threshold rejections and nineteen callback/range cases. All 25 Chapter 16 files compiled and 15 scripts passed at `af766375b896e5742389d343580dbd8d426afd33`; the complete scoped manifest matches the published tree. Fresh full-book inventory is 469 Python files and 258 check/test scripts, not new full-book execution counts. This source/checker change follows V-40; the last full run remains 468/257/469 at its earlier pin. Twenty-eight categories remain partially addressed, none closed by the register. Next executable item: COV-75 Section 16.6 Newton/quasi-Newton update scaling and represented-range boundaries with exact rational quadratic updates. Independent-review, supported-platform and release gates remain pending.

## Newton range correction and V-41 — 2026-10-30

[Section 16.6 evidence](chapter-16-newton-range-followup.md) retains underflow/overflow failures and the original regression, combines Newton/quasi-Newton updates before final rounding, and checks six range cases, twenty-eight scaled updates, seven one-step solves, rounding/stopping limits and twenty-three invalid cases. All 26 Chapter 16 files compiled and 16 scripts passed. [V-41 full execution](runtime-refresh-2026-10-30-r5.md) subsequently compiled 470 sources, passed 259 scripts and verified 471 required hashes before/after at `a10a3efdbc8c69abb68089855216f70f070996da`, covering both recent Section 16.6 changes and new checkers after V-40. Twenty-eight categories remain partially addressed; none is closed by the register. Next executable item: COV-74 Section 16.8 observation/weight/metric validation and extreme residual-metric range, beginning with independent exact/Decimal references. Independent-review, supported-platform and release gates remain pending.

## Residual metric correction and V-42 — 2026-10-30

[Sections 16.8–16.10 evidence](chapter-16-residual-metric-followup.md) preserves two initial failures and eight probes, corrects exact represented means/scaled RMS and shares the checked arithmetic with project/final report paths. Thirty-two metric/reference pairs, six cancellation permutations, thirty-nine invalid cases, two weighted/residual references and six entry-point reference sets pass; two shared-helper calls and strict JSON are checked. The final scoped run compiled 28 chapter files and passed 18 scripts. [V-42 full execution](runtime-refresh-2026-10-30-r6.md) compiled 472 sources, passed 261 scripts and verified 473 required hashes before/after at `c42fb1965a8febe91dc9ed310b2db9b0d0cb9ca2`, covering all three source changes and two new checkers. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-74 Section 16.8 fit-rate/curvature/gradient/weighted-loss range boundaries, with exact represented-observation references. Independent-review, supported-platform and release gates remain pending.

## Calibration arithmetic range correction — 2026-10-30

[Section 16.8 evidence](chapter-16-calibration-range-followup.md) preserves seven original probes and an exit-1 regression, corrects complete fit/curvature/gradient/weighted-loss expression range handling and rejects nonzero-to-zero results. Nine independent Decimal fits, eight gradient references, five curvature references, four weighted-loss references and eight final-range rejections pass. All 29 chapter files compiled and 19 scripts passed at `7968be83604ba6d801b05e6d61ba9fec8726e7b6`; all corrected scoped hashes match the published tree. Current inventory is 473 Python files and 262 check/test scripts, not new full-runtime counts. This source/checker change follows V-42; its full pass remains historical for changed code. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-74 Sections 16.9/16.10 normalized analytic-rate, curvature and gradient copies; preserve their distinct normalized objective scale and avoid scaling an already-rounded raw result. Independent-review, supported-platform and release gates remain pending.

## Normalized calibration correction and V-43 — 2026-10-30

[Sections 16.9/16.10 evidence](chapter-16-normalized-calibration-followup.md) preserves eight probes and the original regression, corrects analytical-rate/curvature/gradient expression range while retaining normalized scale and residual-rounding policies. Sixteen Decimal fit pairs, ten curvature references, six gradients, eighteen rejections and three scale/policy checks pass. All 30 chapter files compiled and 20 scripts passed. [V-43 full execution](runtime-refresh-2026-10-30-r7.md) then compiled 474 files, passed 263 scripts and verified 475 required hashes before/after at `b5b04e9fbee6367d5d81136d47d9475c96a2dea5`, covering this and the preceding Section 16.8 correction/checker. Manuscript candidate-runtime wording is reconciled; independent/platform/release claims are not granted. Twenty-eight categories remain partially addressed, none closed by the register. Next executable item: COV-74 Section 16.10 per-candidate training/holdout metrics and acceptance at each returned optimizer rate; current final assessment retains benchmark metrics. Objective/loss range and broader conditioning/review obligations remain open.

## Final per-candidate assessment follow-up — 2026-10-30

[Section 16.10 evidence](chapter-16-final-candidate-followup.md) retains the benchmark-only baseline and original failed check, adds actual-rate training/holdout residuals/metrics, recomputed loss/gradient, retained limits and named provisional acceptance gates. Six candidate reference sets (48 metric fields), six deliberately failed status/rate/gradient/loss/holdout/budget scenarios, a nonfinite rejection and stale-rate exact values pass. An intermediate reference-checker error and its correction are retained separately. All 31 chapter files compiled and 21 scripts passed at `2d61bd212ca245578b0f6d192dbe824a71132d6c`; scoped hashes match the published tree. Current inventory is 475 Python files/264 check-test scripts, not a new full run. This source/checker change follows V-43. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-75 Section 16.10 exact Exercise1–5 (curvature4) and Exercise11–13 (curvature1) objective/history references, kept distinct from three-observation curvature14. Broader threshold/configuration, range, manual proof, independent-review, supported-platform and release obligations remain open.

## Exact cumulative-objective follow-up and V-44 — 2026-10-30

[Section16.10 evidence](chapter-16-cumulative-objective-followup.md) preserves the missing-scope baseline failure, adds distinct computed curvature4/1 exercise evidence alongside aggregate curvature14, and checks eight expanded-polynomial fields, thirty-three exact gradient-descent history fields, one-step Newton and two wrong-scope variants. This addresses a selected coverage gap, not a demonstrated original arithmetic defect. All 32 chapter files compiled and 22 scripts passed. [V-44 full execution](runtime-refresh-2026-10-30-r8.md) compiled 476 files, passed 265 scripts and verified 477 required hashes before/after at `692e8ffd8425c2fab1a0695f8c647b4fc5a128d7`, also covering the preceding candidate-assessment change/checker. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-74 Sections16.9/16.10 normalized objective/loss intermediate range and false-zero cases, using exact represented-residual expectations. Remaining exercise proofs, thresholds/configuration, conditioning, independent-review, supported-platform and release obligations stay open.

## Normalized loss range correction — 2026-10-30

[Sections16.9/16.10 evidence](chapter-16-normalized-loss-followup.md) preserves eight baseline probes and the original regression, corrects complete normalized half-square sums and rejects nonzero-to-zero normalization/loss results. Fourteen independent Decimal loss pairs, fourteen range/input rejections, the representable collective-subnormal case and a direct normalization-underflow rejection pass. All 33 chapter files compiled and 23 scripts passed at `4c122d5aea349f6e4802ce9201814008d2252b70`; corrected scoped hashes match the published tree. Current inventory is 477 Python files/266 check-test scripts, not a new full run. This two-source/one-checker batch follows V-44; its earlier full-runtime counts remain historical for changed sources. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-75 Section16.8 lab step10 rank-deficient two-parameter `m(a,b)=a+b` example, absent in the original coverage map's executable scope; add rank/null-direction/unchanged-prediction references. Broader price/residual/update range, acceptance/configuration, conditioning, independent-review, supported-platform and release obligations remain open.

## Rank-deficient lab follow-up and V-45 — 2026-10-30

[Section16.8 evidence](chapter-16-identifiability-followup.md) preserves the absent-lab baseline failure and adds the fixed `m(a,b)=a+b` example with computed minors/rank/normal matrix. Eleven exact parameter cases, three rank minors, five null-vector products, strict JSON and two wrong-output variants pass. This supplies the selected missing lab-step example, not a general numerical-rank method or independent sign-off. All 34 chapter files compiled and 24 scripts passed. [V-45 full execution](runtime-refresh-2026-10-30-r9.md) compiled 478 files, passed 267 scripts and verified 479 required hashes before/after at `0e2f5e4eebc9b3e0328a3bba2c6e0d7f88954db3`, also covering preceding normalized-loss changes/checker. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-76 Section17.4 adjacent-float active-set transition/endpoints around the exact rational uncapped optimum, with independent weights/multiplier/value references. Preserve tiny-empty rejection and leave broader tolerance/degeneracy, manual proof, independent-review, supported-platform and release obligations open.

## Adjacent active-set boundary correction — 2026-10-30

[Section17.4 evidence](chapter-17-active-boundary-followup.md) preserves adjacent probes and the original failed check, corrects near-transition dual cancellation with exact decimal-model formulas, and separates rounded display, exact model geometry and numerical activity. Nine cap sets yield63 weight/dual/value/geometry checks and27 activity reports across three tolerances. All21 Chapter17 files compiled and11 scripts passed, including existing tiny-empty-interval regressions, at `bf81791b09530e2711c89ca4960d62bd571bb9b9`; corrected scoped hashes match the published tree. Current inventory is479 Python files/268 check-test scripts, not a new full run. This helper/checker change follows V-45. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-76 Section17.4 cap-zero nonunique lower-bound/cap multiplier families, exact stationarity/complementarity and isolated sign failures. Broader tolerance units/scales, conditioning, independent-review, supported-platform and release obligations remain open.

## Degenerate multiplier family and V-46 — 2026-10-30

[Section17.4 evidence](chapter-17-degenerate-multiplier-followup.md) derives the cap-zero family (a,0,a+4/25), checks six parameter sets, three isolated dual-sign/stationarity/complementarity failures and three omitted-family rules. The first run passed against the unchanged helper; no numerical defect was demonstrated. Tiny-negative and zero-tolerance cases distinguish numerical acceptance from exact feasibility. All22 Chapter17 files compiled and12 scripts passed. [V-46 full execution](runtime-refresh-2026-10-30-r10.md) compiled480 files, passed269 scripts and verified481 required hashes before/after at `df656dbbe59bda073bf662392c9f0348fc18cc83`, covering the preceding active-boundary correction/checker too. The manuscript now explains multiplier choice and its escaped lab-command markup is repaired. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-77 Section17.9 retained report inputs/model/tolerance metadata and deterministic strict-JSON contract; distinguish synthetic model provenance from real-market validation. Broader tolerance units/scales, independent-review, supported-platform and release obligations stay open.

## Allocation report audit contract — 2026-10-30

[Section17.9 evidence](chapter-17-report-contract-followup.md) preserves the initial missing-input-metadata failure and adds candidate/financial inputs, declared tolerances and residual units, fixed synthetic model metadata and schema version1. Four financial sets yield24 independently derived metric checks; six certificate/tolerance cases, strict JSON round-trip and two fresh-process outputs pass. Numerical allocation, financial arithmetic and acceptance rules are unchanged. All23 chapter sources compiled and13 scripts passed at `e5bf5f753a12e8b83f98933682c97f0a55ea9805`; all23 source hashes match the pinned tree and remain unchanged after execution. Current inventory is481 Python files/270 check-test scripts, not a full runtime run. V-46's480/269 full execution is historical for the changed Section17.9 source. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-78 Section17.10 actual Section17.5 LP-helper integration, independent vertex/objective/certificate references and false-certificate checks; do not call the fixed LP a general solver. Broader report/data governance, mixed-unit tolerance scaling, independent-review, supported-platform and release obligations remain open.

## Final LP integration and V-47 — 2026-10-30

[Section17.10 evidence](chapter-17-final-lp-integration-followup.md) preserves the missing-certificate baseline failure, replaces literal LP assessment inputs with actual Section17.5 computation/certificate calls and independently checks six boundary intersections, four feasible vertices and six certificates (five rejected). Two actual helper calls and five injected wrong outputs are checked. All24 chapter sources compiled and14 scripts passed. [V-47 full runtime](runtime-refresh-2026-10-30-r11.md) compiled482 files, passed271 scripts and verified483 required hashes before/after at `60cd09c1072aec6d6f437b62961d0b4e50cad50c`, including preceding Section17.9 report changes/checker. Twenty-eight selected categories remain partially addressed; none closed by the register. Next executable item: COV-79 Section18.9 project safeguarded-Newton trace endpoint signs, middle-half proposal safeguards, returned-root residuals and exact objective/derivative call accounting; Section18.8 bracket audit is already recorded. Broader mathematical proof, report/data governance, tolerance scaling, independent-review, supported-platform and release obligations remain open.

## Project safeguarded-Newton trace audit — 2026-10-30

[Section18.9 evidence](chapter-18-project-trace-followup.md) logs ten selected pure-polynomial solver paths and independently audits87 trace rows,200 objective calls and87 derivative calls, strict middle-half safeguards, endpoint signs/updates, returned residuals and terminal conditions. Two quadratic paths have100-digit Decimal containment/half-width references; five altered reports are detected. The first new checker run passed against the unchanged helper. All22 Chapter18 files compiled and12 scripts passed at `f431e9daabc74a3cb25b254a2c219573f1267144`; all22 source hashes match the pinned tree and remain unchanged after execution. Current inventory is483 Python files/272 check-test scripts, not a new full runtime pass; V-47 remains the earlier482/271 full execution. Twenty-eight categories remain partially addressed; none closed by the register. Next executable item: COV-80 Section18.5 exact-grid repeated roots, scan/refinement deduplication threshold and nearby distinct-root separation, with polynomial references and explicit nonexhaustive flags. Continuity/uniqueness proofs, project evaluation-error paths, broader financial range/applied scope, independent-review, supported-platform and release obligations remain open.

## Root-scan correction and V-48 — 2026-10-30

[Section18.5 evidence](chapter-18-root-scan-followup.md) preserves false-zero NPV probes, an original regression failure, finite-grid intermediate overflow and an intermediate missing-grid-metadata failure. Complete rational NPV/grid evaluation now prevents those false roots/range failures; nonzero NPV underflow and collapsed grids reject explicitly. Declared configurable merging retains candidates and the default1e-9 threshold; zero threshold preserves selected nearby roots. Thirteen rational NPV references, four repeated-root grids, five merging boundaries, four grid sets and selected range/input cases pass. All23 chapter sources compiled and13 scripts passed. [V-48 full execution](runtime-refresh-2026-10-30-r12.md) compiled484 files, passed273 scripts and verified485 required hashes before/after at `f02d9dc8de4198e2804737313a0ef9e05dcff50d`, including the preceding project-trace checker. COV-80 is newly partially addressed:29 selected categories remain partially addressed, none closed by the register. These are gap categories, not defect counts or completion percentages. Next executable item: COV-80 Section18.6 interpolation curvature-bound and half-width/factor-four references, with extrapolation kept outside the interpolation guarantee. Broader scan completeness, numerical range, independent-review, supported-platform and release obligations remain open.

## Interpolation curvature-bound oracle — 2026-10-30

[Section18.6 evidence](chapter-18-interpolation-bound-followup.md) checks the exact quadratic identity L(q)-f(q)=a(q-A)(B-q), curvature bound and midpoint equality across100 selected quarter-grid queries;16 additional midpoint queries verify factor-four error reduction on interval halving. An extrapolation counterexample keeps the bound's interval hypothesis explicit; three wrong methods are detected. The first checker run passed against the unchanged helper. All24 chapter files compiled and14 scripts passed at `7678af6b436748470a1a1798256d8fd546bcbade`; all24 source hashes match the pinned tree and remain unchanged after execution. Current inventory is485 Python files/274 check-test scripts, not a new full run; V-48 remains the earlier484/273 full execution. Twenty-nine selected categories remain partially addressed; none closed by the register. Next executable item: COV-80 Section18.7 selected exact signed trapezoid/Simpson error/order ladders and three-step first/second derivative sensitivity evidence, rather than error decrease alone. Broader smoothness/conditioning, input/result range, financial model review, independent-review, supported-platform and release obligations remain open.

## Quadrature-order and derivative-step oracle — 2026-10-30

[Section18.7 evidence](chapter-18-order-step-followup.md) adds48 rounded exact rule references,36 measured order checks, three polynomial difference steps and a100-digit Decimal three-step bond study with explicit callback/rounding allowances. Three wrong methods are detected. The first checker run passed against the unchanged helper. All25 chapter sources compiled and15 scripts passed at `497e1892a8bc08b353d711a092f40ddada9531bf`; hashes match the pinned tree and remain unchanged after execution. Current inventory486 Python files/275 check-test scripts is not a full runtime pass; V-48 remains the earlier484/273 run. Twenty-nine categories remain partially addressed; none closed by the register. Next executable item: COV-80 Sections18.7/18.10 finite-difference range contracts, including finite samples, combined numerator/denominator arithmetic and nonzero-to-zero results. Broader conditioning/model, independent-review, supported-platform and release obligations stay open.

## Complete-stencil range correction and V-49 — 2026-10-30

[Sections18.7/18.10 evidence](chapter-18-difference-range-followup.md) preserves five original false-zero/range probes and a failed first regression. Shared complete rational stencils now avoid intermediate numerator/denominator range loss, reject nonfinite/collapsed sample points before callbacks and reject unrepresentable nonzero/final results. Thirteen2500-digit Decimal references,11 point guards,12 callback-value guards,four final-range rejections and a shared-call observation pass. All26 chapter sources compiled and16 scripts passed. [V-49 full execution](runtime-refresh-2026-10-30-r13.md) compiled487 files,passed276 scripts and verified488 required hashes before/after at `e5780915662a4c69e0ef7acbbb961eadc16f2237`, including all three checkers added since V-48. Twenty-nine categories remain partially addressed; none closed by the register. Next executable item: COV-81 Section18.9 project nonfinite-derivative/evaluation-error contract, invalid relative tolerances/iteration controls and callback sequencing, preserving zero-derivative fallback. Broader final applied-scope, conditioning/model, independent-review, supported-platform and release obligations stay open.

## Project evaluation-error contract — 2026-10-30

[Section18.9 evidence](chapter-18-project-errors-followup.md) directly checks9 pre-callback invalid controls,5 derivative-error cases,15 objective-error positions,3 unneeded-derivative paths,2 affine fallbacks,unchanged callback exception propagation and eager endpoint validation. Two wrong policies are detected; the first checker run passed against the unchanged solver. All27 chapter sources compiled and17 scripts passed at `0939286f031fc23b7b86f25b2f6dc80cb0bda807`; hashes match the pinned tree and remain unchanged after execution. Current inventory488 Python files/277 scripts is not a new full run; V-49 remains the earlier487/276 full execution. COV-81 is newly partially addressed:30 selected categories remain partially addressed,none closed by the register; these are gaps,not defect counts or percentages. Next executable item: COV-81 Section18.10 actual safeguarded-Newton/bisection and three-convention interpolation report integration, with independent references and injected wrong outputs. Broader applied-study, financial/model, independent-review,supported-platform and release obligations stay open.

## Final solver/curve integration and V-50 — 2026-10-30

[Section18.10 evidence](chapter-18-final-method-integration-followup.md) preserves the initial missing-comparison failure and integrates actual Section18.9 safeguarded Newton plus Section18.6 three-convention curve output. Common absolute width thresholds,100-digit Decimal references,independent callback counts,two helper calls and five injected wrong outputs are checked. The recorded Newton implementation uses more callbacks than bisection; no speed claim is made. All28 chapter files compiled and18 scripts passed. [V-50 full execution](runtime-refresh-2026-10-30-r14.md) compiled489 files,passed278 scripts and verified490 required hashes before/after at `54c73a8f98043676edad54efc5725e80f4af883c`, including the preceding project-error checker. Thirty categories remain partially addressed; none closed by the register. Next executable item: COV-81 Section18.10 actual three-step first/second sensitivity and trapezoid/Simpson PV report integration using Section18.7 helpers; the supplemental checker is not itself an integrated final-report field. Broader multiple-IRR input/range,applied/model,independent-review,supported-platform and release obligations stay open.

## Final sensitivity/quadrature integration — 2026-10-30

[Section18.10 evidence](chapter-18-final-studies-followup.md) preserves the missing-study baseline failure and a separate corrected checker-import error. The final report now uses actual Section18.7 price/difference/quadrature/analytic-PV helpers for three sensitivity steps and20/40/80 panels, with units,rounded-reference errors and refinement limits. Decimal/geometric-series references,observed helper calls,seven wrong outputs and strict JSON are checked. All29 chapter sources compiled and19 scripts passed at `015137295af393e4f1783474fc1d24a7cb1c1c7b`; hashes match the pinned tree and remain unchanged after execution. Current inventory490 Python files/279 scripts is not a full run; V-50 remains the earlier489/278 full execution. Thirty categories remain partially addressed; none closed by the register. Next executable item: COV-81 Section18.10 multiple-IRR valuation/input/range and false-root rejection, sharing corrected finite-period arithmetic while preserving single-flow/all-zero valuation and stricter discovery contracts. Broader model/conditioning,independent-review,supported-platform and release obligations stay open.

## Final NPV correction and V-51 — 2026-10-30

[Section18.10 evidence](chapter-18-final-npv-followup.md) preserves two false endpoint-root reports and a failed first regression. Shared exact periodic valuation now rejects those non-root brackets,preserves generic single/all-zero valuations and keeps the IRR-specific flow rules strict. Twenty-one rational references,six discovery rejections,two final-range and seven invalid-input cases,true roots,shared-call observation and a false-zero variant are checked. All30 chapter files compiled and20 scripts passed. [V-51 full execution](runtime-refresh-2026-10-30-r15.md) compiled491 files,passed280 scripts and verified492 required hashes before/after at `ae81661567a38edf78cac3a8c95bc0897819989a`,including final sensitivity/PV integration and both new checkers. Thirty categories remain partially addressed; none closed by the register. Next executable item: COV-80 Sections18.7/18.10 quadrature grid/result range,underflowed/collapsed steps and weighted-sum/intermediate overflow,preserving the retained order/financial oracles. Broader financial/model,applied-negative-case,independent-review,supported-platform and release obligations stay open.

## Quadrature grid/range correction — 2026-10-31

[Sections18.7/18.10 evidence](chapter-18-quadrature-range-followup.md) preserves nine original false-zero/range probes and a failed regression. Exact nominal grids now reject collapsed queries before callbacks; complete rational weighted sums avoid intermediate width/sum loss,and final Simpson shares the corrected helper. Thirty-two2500-digit Decimal rule/grid references,six grid guards,nine callback guards,six final-range rejections and one shared call pass. All31 chapter sources compiled and21 scripts passed at `bb4535d9b6692b7e33430e91b33a6808ded5e4b4`; hashes match the pinned tree and remain unchanged after execution. Inventory492 Python files/281 scripts is not a full execution; V-51 remains the earlier491/280 full pass. Thirty categories remain partially addressed; none closed by the register. Next executable item: COV-80 continuous_cashflow_pv combined product/quotient and small-exponent range,with explicit large-growth-factor limits. Broader smoothness/model,independent-review,supported-platform and release obligations stay open.

## Continuous-stream PV correction and V-52 — 2026-10-31

[Section18.7 evidence](chapter-18-continuous-pv-range-followup.md) preserves five original wrong-value/range probes and a failed regression. Complete product/quotient arithmetic,bounded small-exponent exprel evaluation and an approximate log-growth fallback now retain selected representable PVs; finite inputs validate before zero shortcuts. Eighteen2500-digit Decimal/decay-limit references,five final-range and five invalid-input cases pass. All32 chapter sources compiled and22 scripts passed. [V-52 full execution](runtime-refresh-2026-10-31.md) compiled493 files,passed282 scripts and verified494 required hashes before/after at `5396db3f4b64acb358f08ccfd89b13427ae33268`,including quadrature corrections and both new checkers. Thirty categories remain partially addressed; none closed by the register. Next executable item: COV-80 Section18.6 piecewise-linear/Section18.10 interpolation accepted-input and result range,complete affine quotients and extrapolation policy,with independent affine references. Broader scale/conditioning,financial/model,independent-review,supported-platform and release obligations stay open.

## Complete affine interpolation correction — 2026-10-31

[Sections18.6/18.10 evidence](chapter-18-linear-range-followup.md) preserves five initial probes (including one control) and a failed regression. Complete rational affine evaluation now prevents nonfinite/wrong/false-zero results from intermediate differences or ratios; the final helper shares this implementation. Twelve two-entrypoint2500-digit Decimal reference sets,five multisegment values,explicit extrapolation policies,range/input rejections and a shared call pass. All33 chapter sources compiled and23 scripts passed at `0c6adb3eee831bb109290c5c9e093a05cbdce19a`; hashes match the pinned tree and remain unchanged after execution. Inventory494 Python files/283 scripts is not a new full run; V-52 remains the earlier493/282 full pass. Thirty categories remain partially addressed; none closed by the register. Next executable item: COV-80 Section18.6 Lagrange polynomial normalization/product/sum range and knot recovery,with independent polynomial references. Financial curve suitability,conditioning,independent-review,supported-platform and release obligations stay open.

## Complete polynomial interpolation correction and V-53 — 2026-10-31

[Section18.6 polynomial evidence](chapter-18-polynomial-range-followup.md) retains four baseline probes and the original failed regression. Complete rational basis/product/sum evaluation now rounds once; exact zero is accepted and final overflow or nonzero underflow raises ValueError. Nineteen independently known polynomial/2500-digit Decimal values, two range and four invalid-input cases pass. All34 Chapter18 sources compiled and24 scripts passed at `4d90b8d6a3fdd397c7d071582829d5384fa410ab`.

[V-53 full refresh](runtime-refresh-2026-10-31-r2.md) includes both interpolation corrections/checkers: **495 compiled,284 scripts passed,496 required hashes verified before/after** at `4d90b8d6a3fdd397c7d071582829d5384fa410ab`. Thirty selected categories remain partially addressed; none closed by the register. Next substantive executable item: COV-79 Section18.3 per-iteration bisection halving, midpoint error bounds and the documented iteration-count exercise, using observed callbacks and independent exact bounds. Do not repeat the completed Section18.9 trace audit. Financial/model suitability, conditioning, independent review, supported-platform and release obligations remain open.

## Bisection halving and iteration-count references — 2026-10-31

[Section18.3 evidence](chapter-18-bisection-bounds-followup.md) checks observed callback points against known rational roots on five convergence/exhaustion paths. Dyadic midpoint/width/error bounds are exact; the0.2-to1e-6 exercise uses disclosed binary-rounding allowances and confirms eighteen reductions. Exact N+3 objective-call accounting and five altered records are checked. Initial audit passed; implementation unchanged. All35 Chapter18 files compiled and25 scripts passed at `aa176cb320bc21daf02b18bafa4fde1ec93bbfba`; scoped hashes match the pinned tree and remain unchanged after execution.

Inventory496 Python files/285 scripts is not a new full run; V-53 remains the495/284 full pass with496 required hashes. Thirty selected COV categories remain partially addressed; none closed by the register. Next substantive executable item: Section18.4 observed local Newton convergence-order evidence using an independent root/error reference and actual proposal/callback observations, preserving safeguard conditions; the completed Section18.9 trace audit is separate. Broader continuity/uniqueness, numerical ranges, independent review, supported-platform and release obligations remain open.

## Newton order, tiny discount changes and V-54 — 2026-10-31

[Section18.4 evidence](chapter-18-newton-order-followup.md) records24 accepted isolated Newton proposals,21 local error-order ratios (1.940–1.999), three complete hybrid traces and three altered records. The local simple-root identities use independent100-digit square roots. Each full hybrid accepts one Newton step then34 midpoint fallbacks; quadratic order is not claimed for the hybrid. The initial harness midpoint-assumption failure and corrected reruns are retained; the implementation is unchanged. All36 Chapter18 files compiled and26 scripts passed at `51abbe74562487aed5b14fb4fc84ee4f0b6dc30c`.

[Section18.2 evidence](chapter-18-discount-change-followup.md) adds59 selected1200-digit Decimal power references for tiny discount changes, with a four-ulp allowance and explicit sign/zero checks. Forty-six naive false zeros and three wrong variants are detected. Initial audit passed; implementation unchanged. All37 chapter files compiled and27 scripts passed at `228a2ce79ca4d14cd4c6196238ba2e5a112ea8f5`.

[V-54 full refresh](runtime-refresh-2026-10-31-r3.md) compiled498 files,passed287 scripts and verified499 required hashes before/after at `228a2ce79ca4d14cd4c6196238ba2e5a112ea8f5`,including all three checkers added since V-53. Thirty selected COV categories remain partially addressed; none closed by the register. Next substantive executable item: Section18.2 annuity PV accepted-input and complete product/quotient range,including tiny-rate/period scaling,zero-rate branch and representable versus unrepresentable final values,with independent cash-flow/analytic references. Broader local-convergence proof,continuity/uniqueness,conditioning,financial/model,independent-review,supported-platform and release obligations remain open.

## Annuity PV range and V-55 — 2026-11-04

[Section 18.2 annuity evidence](chapter-18-annuity-range-followup.md) retains 14 initial failed numerical cases and the successful rerun of all 22 numerical and five invalid-input cases. Complete discount and payment scaling now preserves selected representable results and rejects final overflow or nonzero underflow. [V-55](runtime-refresh-2026-11-04.md) compiled 499 files, passed 288 scripts and verified 500 required hashes before and after at `eac8f8da5643d573ad9f5946c09b12622c422c7e`. Thirty COV categories remain partially addressed; none closed. Next substantive item: Section 18.1 Exercise 16, independently bound the exponential Taylor remainder and compare the reported approximation error across selected magnitudes. Independent review, supported platforms and release acceptance remain pending.

## Taylor remainder oracle — 2026-11-04

[Section 18.1 evidence](chapter-18-taylor-remainder-followup.md) compares 11 actual reports with independent positive and alternating-series bounds and high-precision references. Two rounded zero differences are distinguished from nonzero mathematical remainders. The first audit passed; the numerical helper is unchanged. All 39 Chapter 18 sources compiled and 29 scripts passed at `9c77e189563fd2fc7bbcee7b43d2ee0c8a82b191`. V-55 remains the latest full pass (499 files, 288 scripts, 500 hashes); this subsequent checker has scoped evidence. Thirty COV categories remain partially addressed; none closed. Next substantive item: Section 18.1 present-value and error-report range, including false zero from an overflowing discount denominator and representable versus out-of-range diagnostics. Independent review, supported platforms and release approval remain pending.

## Present-value, error-report and cent rounding range — 2026-11-04

[PV and error-report checks](chapter-18-pv-error-range-followup.md) preserve 13 initial failures and a 26-case pass at `5504f2cf019487dae61912e6b01bdb6440931307`. [V-56](runtime-refresh-2026-11-04-r2.md) compiled 501 files, passed 290 scripts and matched 502 required hashes before and after execution. The subsequent [cent rounding checks](chapter-18-cents-range-followup.md) preserve 18 initial failures and pass all 32 observations at `7b779924a288286a39a55a98f7383bdc4310989d`; 41 Chapter 18 files compiled and 31 scripts passed. Thirty COV categories remain partially addressed; none closed. Next substantive item: Section 18.2 growth factor, growth increment and discount-change range and saturation policy with independent power references. Independent review, supported platforms and release approval remain pending.

## Compound growth and discount range — 2026-11-04

[Section 18.2 range checks](chapter-18-growth-discount-range-followup.md) preserve 27 initial failures and a 75-case pass at `1cdc4c891bd443dbbc5303d2f5715b26350da7bc`. [V-57](runtime-refresh-2026-11-04-r3.md) compiled 503 files, passed 292 scripts and verified 504 required hashes before and after execution. Thirty COV categories remain partially addressed; none closed. Next substantive item: Section 18.2 decimal-text cent rounding, including caller context isolation, half-even ties and explicit accepted magnitude/output limits. Independent review, supported platforms and release approval remain pending.

## Decimal-text cents — 2026-11-04

[Section 18.2 evidence](chapter-18-decimal-text-cents-followup.md) preserves 16 initial failures and a 32-observation pass at `3bb510f1715d9f734bc5e73ea19783e73f0ac4bf`. The formatter now isolates caller context and documents the original default output limit. All 43 Chapter 18 sources compiled and 33 scripts passed. V-57 remains the latest full run; this later change has scoped evidence. Thirty COV categories remain partially addressed; none closed. Next substantive item: Section 18.1 exponential approximation and cancellation-report range contracts, separating true saturation from a rounded zero and checking error behavior at extreme exponents. Independent review, supported platforms and release approval remain pending.

## Exponential reports and Chapter 19 applied cases — 2026-11-04

[Section 18.1 evidence](chapter-18-exponential-report-range-followup.md) preserves eight initial failures and a 44-case pass. [V-58](runtime-refresh-2026-11-04-r4.md) compiled 505 Python files, passed 294 scripts and verified 506 required hashes before and after at `46aa9c5a32f9a3293bcd7926efa4c04c984a3258`. Subsequent [Section 19.10 evidence](chapter-19-applied-target-timing-followup.md) preserves the missing applied outputs and passes all 11 observations at `62691beb94b8747787990a187ea5925eaeb9208d`; all 22 Chapter 19 sources compiled and 12 scripts passed. COV-84 is newly partially addressed, bringing the register to 31 selected categories partially addressed and none closed. Next substantive item: Section 19.8 discrete-to-continuous contribution frequency convergence, with independent finite cash-flow and integral references. Independent review, supported platforms and release approval remain pending.

## Contribution frequency, Euler stability and V-59 — 2026-11-05

[Section 19.8 evidence](chapter-19-contribution-frequency-followup.md) checks 20 finite-sum references, six identity controls, 16 observed/reference order ratios and three wrong variants. The initial harness failure and corrected rounding allowance are retained; the numerical helper is unchanged. [Section 19.5 evidence](chapter-19-euler-stability-followup.md) checks six observed four-step decay paths against exact amplification references and detects three altered records. All 24 Chapter 19 sources compiled and 14 scripts passed at `36006c921c0c005f2812e0589f2b68e64dfc17b4`.

[V-59](runtime-refresh-2026-11-05.md) compiled 508 Python files, passed 297 scripts and matched 509 required source/fixture hashes before and after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section 19.5/19.6 arbitrary time-varying forcing, with independent polynomial solution/stage references and actual callback-time observations; selected constant-flow and decay cases are already covered. Independent review, supported platforms and release approval remain pending.

## Time-varying forcing, nonterminal jumps and V-60 — 2026-11-05

[Forcing evidence](chapter-19-time-varying-forcing-followup.md) covers20 Euler/RK4 grids, six observed order ratios and a coupled four-stage rational reference; the initial checker allowance failure and rerun are retained. [Section19.7 nonterminal evidence](chapter-19-nonterminal-jump-followup.md) preserves two initial failed policy cases and an eight-case pass, plus unchanged public-domain validation. Signed continuation now works across negative intermediate balances only in explicit nonterminal mode. All26 Chapter19 sources compiled and16 scripts passed at `9f2f2ae7297b44fa443a0fe70a5e2616a74a4536`.

[V-60](runtime-refresh-2026-11-05-r2.md) compiled510 Python files,passed299 scripts and matched511 required source/fixture hashes before/after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section19.3 piecewise contribution-transition continuity and independent segment-integral references, rather than reusing the account primitive for expected values. Independent review, supported platforms and release approval remain pending.

## Piecewise continuity, logistic trajectories and V-61 — 2026-11-05

[Piecewise evidence](chapter-19-piecewise-continuity-followup.md) passes nine independent prefix references,18 two-sided transition probes and zero/split-segment controls. [Logistic evidence](chapter-19-logistic-trajectory-followup.md) passes54 reciprocal-coordinate references and five split-time controls, including above-capacity trajectories. Both initial audits passed; numerical helpers are unchanged. All28 Chapter19 files compiled and18 scripts passed at `9f66a3c24a0c66a7afc6605a6ccd0b04ac334b0c`.

[V-61](runtime-refresh-2026-11-05-r3.md) compiled512 Python files,passed301 scripts and matched513 required source/fixture hashes before/after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section19.2 logistic accepted-input and result range, including t=0 identity at extreme initial/capacity ratios, positive subnormal results and large-exponent saturation, with independent reciprocal/rational references. Independent review, supported platforms and release approval remain pending.

## Logistic and quadratic growth range — 2026-11-05

[Logistic evidence](chapter-19-logistic-range-followup.md) preserves ten initial failures and a25-case pass with independent reciprocal-coordinate references. [Quadratic evidence](chapter-19-quadratic-range-followup.md) preserves two initial failures and a22-case pass against an exact reciprocal-state oracle. All30 Chapter19 files compiled and20 scripts passed at `9b4ae81bb9d057d7a904083f34f7586dcf3ec301`.

[V-62](runtime-refresh-2026-11-05-r4.md) compiled514 Python files,passed303 scripts and matched515 required source/fixture hashes before/after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section19.2 pure growth, affine-time-rate growth and proportional-withdrawal accepted-input/result range, including complete exponent cancellation and finite scaled outputs, with independent integrated-rate references. Independent review, supported platforms and release approval remain pending.

## Integrated growth range and V-63 — 2026-11-05

[Section 19.2 evidence](chapter-19-integrated-growth-range-followup.md) preserves 18 initial failed cases, an intermediate rerun with six remaining affine-rate failures, and a final 36-case pass. Complete exact integrated rates and wider scaled exponential evaluation now retain selected finite amounts; nonzero final underflow and overflow reject explicitly. All 31 Chapter 19 sources compiled and 21 scripts passed at `ea55f5efc6c94d8e8f64b791641c48e7a064947e`.

[V-63](runtime-refresh-2026-11-05-r5.md) compiled 515 Python files, passed 304 scripts and matched 516 required source/fixture hashes before/after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section 19.8 nominal/continuous rate-conversion accepted-input and result range, including tiny rate-to-frequency quotients, large integer frequencies and finite inverse conversions, with independent logarithm/power references. Independent review, supported platforms and release approval remain pending.

## Nominal/continuous rate-conversion range and V-64 — 2026-11-05

[Section 19.8 evidence](chapter-19-rate-conversion-range-followup.md) preserves 24 initial failed checks and a final 52-case pass, including tiny quotients, 1,001-digit frequency inputs, inverse conversion range and invalid-frequency controls. Complete scaling now retains selected finite rates; negative nominal saturation and the loss of round-trip invertibility at the rounded boundary are documented. All 32 Chapter 19 sources compiled and 22 scripts passed at `29e2c8fc93087cb58cf08f641f49c58e9ac33a05`.

[V-64](runtime-refresh-2026-11-05-r6.md) compiled 516 Python files, passed 305 scripts and matched 517 required source/fixture hashes before/after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section 19.8 continuous/discrete growth balance range, including complete nominal-period exponent and initial-amount scaling, time-zero identities and representable final results, with independent finite-power/integrated-rate references. Independent review, supported platforms and release approval remain pending.

## Continuous/discrete growth-balance range and V-65 — 2026-11-05

[Section19.8 evidence](chapter-19-growth-balance-range-followup.md) preserves15 initial failures and a31-case pass. Complete nominal-period scaling and shared final exponential evaluation now retain selected representable balances; two observed calls check actual shared-helper use. All33 Chapter19 sources compiled and23 scripts passed at `47511f620984be32b808cd5b50897fbf18eb9f19`.

[V-65](runtime-refresh-2026-11-05-r7.md) compiled517 Python files,passed306 scripts and matched518 required source/fixture hashes before/after at the same pin. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section19.8 continuous/end-period contribution balance range, including complete weighted accumulation, signed-flow cancellation, zero-rate/time identities and representable final values, with independent finite-payment/integral references. The contribution-frequency order oracle is already complete for its selected scope. Independent review, supported platforms and release approval remain pending.

## Contribution-balance range and V-66 — 2026-11-05

[Section19.8 evidence](chapter-19-contribution-balance-range-followup.md) preserves17 original failed cases, the first correction's pass, an intermediate false-finite large-period probe and a final33-case pass. Complete accumulation, exact zero-rate arithmetic and retained tiny period corrections now preserve selected balances. The declared end-period exponent evaluation limit remains an explicit open scope boundary. All34 Chapter19 files compiled and24 scripts passed at `552d14965ec893cb3022e7f9d1ee6e6596f9f7e5`.

[V-66](runtime-refresh-2026-11-05-r8.md) compiled518 Python files,passed307 scripts and matched519 required source/fixture hashes before/after at the same pin. A15-second scoped timeout in the unchanged rate-conversion checker is retained separately; scoped and full reruns used60 seconds per script. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section19.8 depletion-time accepted-input/classification range, including complete rate*balance/withdrawal ratios near the nondepletion threshold and zero-rate quotient representability, with independent reciprocal/logarithmic references. Do not repeat the already-retained small-rate depletion cases. Independent review, supported platforms and release approval remain pending.

## Depletion classification, project event range and V-67 — 2026-11-05

[Section19.8 evidence](chapter-19-depletion-classification-range-followup.md) preserves seven initial failures and a24-case pass using independent reciprocal/logarithmic references. Exact threshold classification and complete scaling now preserve selected finite depletion times and reject unrepresentable nonzero times. [Section19.9 project evidence](chapter-19-project-depletion-range-followup.md) preserves four original failed simulator scenarios and passes all four after signed-flow delegation; one injected call verifies actual shared use. All36 chapter files compiled and26 scripts passed at `95dcc535a881a90fad323f8a2528cd2caf7f0fff`.

[V-67](runtime-refresh-2026-11-05-r9.md) compiled519 Python files,passed308 scripts and matched520 required source/fixture hashes before/after at `175c27e55a4eb0d48011937661f3295363d2c890`. The project adapter/checker are subsequent scoped evidence; current520-file/309-script inventory is not a new full run. Thirty-one selected COV categories remain partially addressed; none closed. Next substantive item: Section19.9 signed continuous-transition range and resulting project report consistency, including equilibrium cancellation and finite scaled balances between jumps. The exact depletion/classification scenarios above are complete for their selected scope. Independent review, supported platforms and release approval remain pending.

## Project transition, affine method steps and V-68 — 2026-11-05

[Project transition evidence](chapter-19-project-transition-range-followup.md) preserves 14 initial failures and a 19-case pass, plus an observed shared-helper call. Actual simulator balances, jump logs, post-jump depletion and result metadata use independent exponential/integral references. All 37 chapter sources compiled and 27 scripts passed at `908a65f2cd68240d65ef70f8a86c63078660218e`.

[V-68](runtime-refresh-2026-11-05-r10.md) compiled 521 Python files, passed 310 scripts and matched 522 required source/fixture hashes before and after at the same pin. Subsequent [affine account-step evidence](chapter-19-account-step-range-followup.md) preserves 12 initial failures and a 30-case pass using whole-horizon rational geometric method references. Complete Euler/RK4 affine increments now retain selected finite states; all 38 chapter files compiled and 28 scripts passed at `f60205d5025a2eb4a4055ad746074fe3a198f3c7`. Current 522-file/311-script inventory is not a new full run. Thirty-one selected COV categories remain partially addressed; none closed.

Next substantive item: Section 19.10 cumulative exact-account, depletion and timed-deposit range/integration contracts. Its copied helpers still evaluate naive exponential/ratio expressions; independently check complete balances, exact withdrawal thresholds and jump scaling before sharing corrected implementations. Do not repeat the completed Section 19.8/19.9 fixtures as a new result without exercising the actual cumulative helper/report paths. Section 19.8 end-period abs(rate*years)>4000 remains an explicit evaluation limit. Independent review, supported platforms and release approval remain pending.

## Cumulative lab scope and command markup — 2026-11-05

[Scope and command evidence](chapter-19-cumulative-scope-command-followup.md) reconciles Section 19.10's scalar steppers, separate depletion calculation and signed analytical jump helper with the promised lab scope. Terminal scheduling/event logs belong to Section 19.9; no numerical implementation changed. All ten Chapter 19 manuscripts had escaped bash fences; initial static failures are retained. At `f4144ee674ed49fcbebb460426cc1986d24ba14d`, ten corrected command blocks contain twenty existing source/checker targets; all 59 recognized local manuscript destinations exist and all ten published manuscripts were re-fetched exactly.

Runtime blocker: the execution tool returned "No usable execution environment is available. Wait for an environment to become available before using this tool." No Python compilation/execution or full refresh occurred. GitHub/static manuscript work proceeded. Current pinned inventory remains 522 Python files, 311 scripts and 523 required source/fixture blobs; V-68's 521/310/522 full pass and later Section 19.8 38/28 scope remain historical and distinct. Thirty-one selected COV categories remain partially addressed; none closed.

Resume next: when execution is available, run the retained Section 19.10 baseline range probes before modifying its copied exact-account, depletion or timed-deposit helpers; preserve initial results and extend exact threshold and actual integration expectations. The numerical obligation is not completed by this manuscript batch. A runnable unexecuted handoff and exact source blobs are retained in the report. If runtime remains unavailable, continue other tracked manuscript/navigation work; do not repeat this completed Chapter 19 fence audit or report a new runtime pass. Independent review, supported platforms and release approval remain pending.

## Invariant lab scope and exact matrix counterexample — 2026-11-05

[Section 20.3 scope evidence](chapter-20-invariant-scope-followup.md) reconciles the advertised covariance/evidence lab with the actual scalar 2×2 quadratic helper and fixed-scenario assessment. The manuscript now states that symmetry, general PSD/orthogonality, variable-rate curves and source/command provenance are not implemented by this companion. An independently derived nonsymmetric-matrix counterexample has exactly the same positive quadratic form as a symmetric positive-definite matrix. Six direct matrix-vector calculations, sum-of-squares identities, symmetry controls and the Applied D negative value passed exact BigInt checks in JavaScript; Python helper execution is not claimed.

COV-85 is newly partially addressed for this selected manuscript/counterexample scope: 32 selected categories now partially addressed, none closed. This count is not a defect total or completion percentage. No Python source/checker changed; V-68 and the later Section 19.8 scoped run remain the established runtime evidence. The execution environment is unavailable, so no new compile/script/full-book pass is claimed.

Resume Section 19.10's retained baseline range/integration probes once Python execution returns. If it remains blocked, next independent manuscript task: reconcile Section 20.5's vector/scaled-residual lab promises with its source and actual assertions. Chapter 19 command fences and Section 20.3 scope are completed for their recorded static boundaries; do not repeat them as new numerical results. Independent review, supported platforms and release approval remain pending.

## Cumulative account/step range and V-69 — 2026-11-05

Python execution is available again; the earlier environment blocker is resolved for this run. [Cumulative account evidence](chapter-19-cumulative-account-range-followup.md) preserves 17 baseline failed cases and a 44-case pass against independent integral/reciprocal-log/separately compounded payment references. Actual deposit and depletion shared-helper use is observed; signed analytical jump scope and finite intermediate-state requirements remain explicit. All 39 chapter files compiled and 29 scripts passed at `baf06212851ca7949fad4376e4b9857184fb1cb9`.

[Cumulative step evidence](chapter-19-cumulative-step-range-followup.md) preserves nine baseline failed cases and a 30-case pass with rational whole-horizon geometric method expectations and actual report fields. Six observed shared-method calls verify assessment integration. All 40 chapter files compiled and 30 scripts passed at `e747c068bfebd0959444b62b31fe25fe784cfa46`.

[V-69](runtime-refresh-2026-11-05-r11.md) compiled all 524 Python files, passed all 313 discovered scripts and matched all 525 required source/fixture hashes before/after at that same pin. It includes the prior Section 19.8 account-step change and both cumulative corrections/checkers. The baseline snapshot newline-transfer failure/correction is retained separately from numerical failures. Thirty-two selected COV categories remain partially addressed; none closed. Independent review, supported platforms and release approval remain pending.

Next substantive numerical item: Section 20.2 known-value benchmark helper range, starting with the closed annuity's complete payment/geometric scaling and explicit-sum comparison. The source still evaluates payment*expm1 before its final division; independently classify finite final values, genuine overflow/underflow and valid zero identities before changing behavior. Exercise the actual Section 20.2 helpers, not only already-tested Section 20.4 counterparts. Section 20.5 vector/scaled-residual manuscript scope remains a separate pending task. Section 19.10's selected range/integration obligations above are complete for the retained fixtures, not general numerical certification. Section 19.8 end-period abs(rate*years)>4000 remains an open evaluation boundary.

## Benchmark annuity range, vector/residual design and V-70 — 2026-11-05

[Section 20.2 annuity evidence](chapter-20-benchmark-annuity-range-followup.md) retains 20 original failed cases and a 62-case pass against an independent backward cash-flow recurrence. Exact represented-input arithmetic now preserves selected tiny payments, small rates and finite sums hidden by large powers; true final overflow/nonzero underflow rejects. The initial summary-only KeyError after result capture is recorded separately. Exact rational numerator/denominator sizes and memory/time grow with period count; these are reference benchmarks, not a constant-cost arbitrary-horizon pricing implementation. All 20 chapter sources compiled and 11 scripts passed at `825bca6fb21fec89f5598a26de3ee0c7745f1202`.

[Section 20.5 design evidence](chapter-20-vector-residual-design-followup.md) passes six initial cases: two componentwise-versus-vector-norm counterexamples and four exact diagonal-system scaled-residual/forward-error examples. Actual scalar comparator/error functions are exercised; the scalar implementation is unchanged. The manuscript separates selected design work from a general vector/solver API and distinguishes signed constraint residual from nonnegative violation. All 21 chapter sources compiled and 12 scripts passed at `e1364e25cf09cadb7210372c24d2cf8ef4ab0f67`.

[V-70](runtime-refresh-2026-11-05-r12.md) compiled all 526 Python files, passed all 315 discovered scripts and matched all 527 required source/fixture hashes before/after at the same final executable pin. Thirty-two selected COV categories remain partially addressed; none closed. Independent review, supported platforms and release approval remain pending.

Next substantive numerical item: Section 20.2's remaining continuous-account and depletion accepted-input/result-range contracts, including actual assessment integration. Its account still forms separate exponential/flow terms and its depletion helper still forms the rounded rate*balance/withdrawal ratio; compare independent complete-balance and exact threshold/reciprocal-log expectations before sharing or changing implementations. The annuity cases above are complete for their selected scope and must not be repeated as new progress. Present-value/rate-conversion copies and broader matrix/vector/unit work remain separate obligations. Section 19.8 end-period abs(rate*years)>4000 remains an open evaluation boundary.

## Benchmark/invariant account range and V-71 — 2026-11-05

[Section 20.2 account/depletion evidence](chapter-20-benchmark-account-range-followup.md) retains 16 initial failed cases and a 36-case pass against independent complete-balance, exact-threshold and reciprocal-log references, including two exact half-subnormal rounding controls. Actual assessment account/depletion calls are observed. The new chapter-local kernel adapts selected pinned Section 19.8 calculation bodies without cross-chapter imports or sys.path mutation; public guards and signed analytical scope remain. All 23 chapter files compiled and 13 scripts passed at `1008849303f6317fcaa343dde97ee8b9fc73216a`.

[Section 20.3 composition evidence](chapter-20-invariant-account-range-followup.md) retains 11 original failed cases and a 20-case pass. Direct, prefix and split balances use independent references, and four observed assessment calls verify actual prefix/resume/reconciliation integration. All 24 chapter files compiled and 14 scripts passed at `d0266c34257e717c964b8bc8c8a145c9d8448e53`.

[V-71](runtime-refresh-2026-11-05-r13.md) compiled all 529 Python files, passed all 317 discovered scripts and matched all 530 required source/fixture hashes before/after at that same pin. Thirty-two selected COV categories remain partially addressed; none closed. Case failures are not defect totals or completion percentages. Independent review, supported platforms and release approval remain pending.

Next substantive numerical item: Section 20.2 present-value and nominal-to-continuous benchmark range, including complete rate*time scaling, tiny rate/frequency quotients, valid zero identities, actual assessment use and independently derived valuation/conversion expectations. Those copied helpers still use separate float exponent/rate-quotient arithmetic. The selected account/depletion/composition cases above are complete for their retained scope; do not repeat them as a new result. Other Section 20.3 discount/FV, matrix/portfolio and provenance/manual work remain open. Section 19.8 end-period abs(rate*years)>4000 remains an explicit evaluation boundary.

## Benchmark/invariant valuation range and V-72 — 2026-11-05

[Section 20.2 valuation/conversion evidence](chapter-20-benchmark-valuation-range-followup.md) retains 15 original failed cases and a 39-case pass against independent complete-discount and periodic-gross/logarithm references. Selected tiny quotients, positive-gross boundary cases and 1,001-digit frequencies are covered; actual assessment valuation/conversion calls and the derived growth field are observed. A chapter-local kernel adapts pinned Section 19.2/19.8 calculation bodies without cross-chapter runtime imports or sys.path changes. All 26 chapter files compiled and 15 scripts passed at `df88087d11b755fa379796ad1efdd2932a7f2811`.

[Section 20.3 factor/PV/FV evidence](chapter-20-invariant-valuation-range-followup.md) retains 16 initial failed cases and a 40-case pass with direct, actual inverse, cash-flow and report references. Eleven observed shared calls verify composition, split payments and returned FV feeding PV. Nonzero final underflow and overflow reject; a separately unrepresentable factor does not by itself invalidate a finite scaled amount. Term rounding and aggregate-range limits remain explicit. All 27 chapter files compiled and 16 scripts passed at `ec2d14291906ca137698e6716779a4634495b18b`.

[V-72](runtime-refresh-2026-11-05-r14.md) compiled all 532 Python files, passed all 319 discovered scripts and matched all 533 required source/fixture hashes before/after at the same pin. Thirty-two selected COV categories remain partially addressed; none closed. Case failures are not defect totals or completion percentages. Independent review, supported platforms and release approval remain pending.

Next substantive numerical item: Section 20.3 raw quadratic-form and portfolio-feasibility accepted-input/result-range contracts. Derive complete rational quadratic-form and weight-sum/threshold expectations before changing behavior; distinguish numerical arithmetic/classification from unimplemented general symmetry/PSD validation. The scalar helper still forms b+c and its products separately, and feasibility still depends on a rounded floating-point sum. The selected valuation/conversion cases above are complete for their retained scope and must not be repeated as new progress. Other benchmark linear-system/provenance/manual obligations remain open. Section 19.8 end-period abs(rate*years)>4000 remains an explicit evaluation boundary.


## Matrix/feasibility and two-by-two benchmarks — V-73 (2026-11-05)

[Section 20.3 matrix range](chapter-20-invariant-matrix-range-followup.md) retains 12 original failed cases and a 36-case pass. Decimal row-product references and exact integer-scale feasibility expectations cover complete arithmetic, cancellation, range limits and actual assessment integration. Exact budget checks use the represented inputs; symmetry, PSD and optimality remain separate. Chapter scope: 28 files compiled and 17 scripts passed at `c8110de2a09da05fca5591c5a70c0d9278f51df4`.

[Section 20.2 linear benchmark range](chapter-20-benchmark-linear-range-followup.md) retains seven original failed cases and a 19-case pass. Independent exact pivoted elimination, equation residuals and assessment observation cover determinants lost to intermediate range or cancellation and final solution range rejection. Chapter scope: 29 files compiled and 18 scripts passed at `5988dee92cf70f48f718bf8b96e0ae465d22ee42`.

[V-73](runtime-refresh-2026-11-05-r15.md) compiled all 534 Python files, passed all 321 discovered scripts and matched all 535 required source/fixture hashes before and after at that executable pin. Thirty-two selected COV categories remain partially addressed; none closed. Independent review, supported platforms and release approval remain pending.

Next substantive item: Section 20.4 discrete present-value and annuity result-range boundaries beyond the retained subnormal-payment fix. Derive independent represented-gross power and finite payment-sum expectations; preserve the declared rate/period domains and assess the existing OverflowError contract separately from Section 20.2. Probe valid zero identities, full amount scaling and final range rejection before changing the helpers. The selected matrix, feasibility and two-by-two fixtures above are complete for their retained scope. Section 19.8's end-period exponent boundary and other manual/provenance obligations remain open.


## Discrete valuation and rounded-term aggregation — V-74 (2026-11-05)

[Section 20.4 discrete range](chapter-20-boundary-discrete-range-followup.md) retains 22 original mismatches across 60 cases and three intermediate failures from expanded exact half-subnormal probes. All 64 final cases pass. Independent represented-gross powers, payment recurrence and huge-count bounds check complete scaling, zero identities and rounding behavior. Genuine overflow still raises OverflowError and genuine underflow may return signed zero; the longer non-dyadic evaluation is not a general correct-rounding proof.

[Section 20.6 aggregate range](chapter-20-metamorphic-aggregate-range-followup.md) retains seven failed baseline cases and a 27-case pass. A common-scale dyadic oracle and observed calls verify complete accumulation of rounded terms, permutation stability and final overflow. Per-term discounting and its validation/range rules are unchanged.

[V-74](runtime-refresh-2026-11-05-r16.md) compiled all 536 Python files, passed all 323 discovered scripts and matched all 537 required source/fixture hashes before and after at `8795c02e5bbe873cd6db42a26564cc9adc7a070e`. Final Chapter 20 scope: 31 files compiled and 20 scripts passed. Thirty-two selected COV categories remain partially addressed; none closed. Independent review, supported platforms and release approval remain pending.

Next substantive item: Section 20.9 project valuation result-range and Section 20.10 delegation checks. The project still forms its discount factor separately from the monetary term and uses a potentially overflowing partial sum. Derive independent complete-term and final-aggregate expectations, distinguish its existing domain and exception contract, and verify the actual Section 20.10 assessment path. The pending dossier must remain separate from runtime evidence and approval. Do not repeat the completed Section 20.4 or 20.6 fixtures as new coverage. Section 19.8's end-period exponent boundary and other manual/provenance obligations remain open.


## Project valuation and manifest preflight — V-75 (2026-11-05)

[Project valuation and Section 20.10 delegation](chapter-20-project-valuation-range-followup.md) retains 17 baseline mismatches and a 48-case pass using independent scaled-term and represented-total references. The actual assessment callable, assessment suite and pending dossier were exercised. The project permits genuine underflow and retains OverflowError for unrepresentable terms or totals; existing shared-kernel defaults are unchanged. Project scope: 32 files compiled and 21 scripts passed at `503edbdc3e622f98acabea861a53ac1581b9132f`.

[Manifest preflight](chapter-20-manifest-preflight-followup.md) retains seven failed baseline rows and a ten-case pass for validation/serialization before exclusive creation, valid retry, preserved collision bytes and pending fields on disk. This adds selected partial COV-86 evidence. Actual provenance, authenticity, independent review and filesystem failure recovery remain open.

[V-75](runtime-refresh-2026-11-05-r17.md) compiled all 538 Python files, passed all 325 discovered scripts and matched all 539 required source/fixture hashes before and after at `081a73dce77591e11377df37ff7b23c5d1836674`. Final Chapter 20 scope: 33 compiled files and 22 passing scripts. Thirty-three selected COV categories are partially addressed; none closed. Independent review, supported platforms and release approval remain pending.

Next substantive item: Section 21.3 effective/continuous conversion and fractional-horizon valuation boundaries from the Chapter 21 map. Derive independent effective gross-power and continuous exponential expectations, check negative rates and the rounded effective-minus-one rejection boundary, and verify distinct convention and input rules before editing. Do not count repeated Chapter 20 fixtures as new coverage. Chapter 21 actual provenance and independent review, Section 19.8's end-period exponent boundary, and other manual obligations remain open.


## Capstone valuation and analytic sensitivity — V-76 (2026-11-05)

[Section 21.3 rate and valuation evidence](chapter-21-capstone-rate-range-followup.md) retains ten baseline mismatches and a 53-case pass. Independent effective gross-power, continuous exponential and conversion references cover fractional horizons, negative rates, the rounded-minus-one boundary, complete term scaling and the actual capstone cash-flow field. Conversion code is unchanged. Chapter scope at `239085a0580b7a97db6787e415c36f20d11f706c`: 20 files compiled and 11 scripts passed.

[Section 21.4 sensitivity evidence](chapter-21-capstone-sensitivity-range-followup.md) retains 17 baseline mismatches and a 32-case pass. Selected independent complete PV, derivative and Taylor references and the actual capstone analytic field verify the corrected scaling; finite-difference stencil guards are unchanged. This adds selected partial COV-90 evidence, not a general range proof.

[V-76](runtime-refresh-2026-11-05-r18.md) compiled all 540 Python files, passed all 327 discovered scripts and matched all 541 required source/fixture hashes before and after at `77a943c4ee6551431485c3a53d71f789691c2392`. Final Chapter 21 scope: 21 compiled files and 12 passing scripts. Thirty-four selected COV categories are partially addressed; none closed. Independent review, supported platforms and release approval remain pending.

Next substantive item: Section 21.5 replication screening, solve and residual ranges. Derive independent normalized determinant and pivoted-solve expectations, check the declared screening threshold separately from singularity, and check residuals on the returned represented holdings. Include selected finite results hidden by overflowing intermediate products and the actual integrated report path. Preserve the limited 2x2 interface and do not repeat the Section 20.2 benchmark fixtures as new coverage. Chapter 21 actual provenance and independent review, Section 19.8's end-period exponent boundary, and other manual obligations remain open.

## Capstone replication and allocation — V-77

[Replication](chapter-21-capstone-replication-range-followup.md) records five baseline mismatches and a 14-case pass against independent pivoted elimination, exact screening and residual checks on returned holdings. [Allocation](chapter-21-capstone-allocation-range-followup.md) records seven baseline mismatches and a 20-case pass against a high-precision projection and represented-weight feasibility reference. Both check the actual integrated report fields. Section 21.5 keeps its two-by-two screen; Section 21.6 keeps its two-weight teaching objective. These are selected additions to COV-90. Thirty-four selected COV categories are partially addressed; none closed.

[V-77](runtime-refresh-2026-11-05-r19.md) compiled 542 files, passed 329 scripts and matched 543 required blobs before and after at `bc29b0d67dfd61b3d522d36d956b768101fee0ab`. Chapter 21 scope: 23 compiled files, 14 passing scripts. Independent review, supported-platform evidence and release approval remain pending.

Next substantive item: [Section 21.7 baseline probes](chapter-21-capstone-account-range-baseline.md) reproduced four false overflow results in the unconstrained transition. Retain that initial evidence and build an independent account oracle for equilibrium, scaled growth and flow, cancellation and genuine overflow. Check the actual Section 21.9 account field and document the output underflow policy. Section 19.8's end-period exponent boundary, COV-88 provenance and requirement fulfillment, and wider manual obligations remain open.

## Capstone account and requirements traceability — V-78

[Account range](chapter-21-capstone-account-range-followup.md) retains 17 initial mismatches and a 29-case pass for the complete account transition and actual integrated field. It covers equilibria, scaled growth and flow, cancellation, signed zero, and genuine overflow while keeping the unconstrained final-state contract.

[Requirements and preflight evidence](chapter-21-capstone-requirements-evidence-map.md) maps F1–F8 to implemented evidence and manual obligations. It retains the cash-flow preflight failure and the 16-test pass: both row orders now report the invalid date before discounting, and a valid one-shot iterator still works. The map distinguishes proposed diagnostics from the actual report and its pending placeholders. COV-88 is newly partially addressed; COV-90 gains selected account evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-78](runtime-refresh-2026-11-05-r20.md) compiled 543 files, passed 330 scripts and matched 544 required blobs before and after at `59f713d346fbcbf14e7125902637cd2f6e2c56e4`. Chapter 21: 24 compiled files and 15 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.8 end-period exponent baseline](chapter-19-end-period-exponent-baseline.md) records four finite-payment cases rejected under the documented exponent limit. Evaluate a bounded extension against independently derived end-period sums and genuine range failures; keep the Chapter 19 underflow contract. Wider Chapter 21 provenance, proofs and review remain open.

## End-period exponent extension — V-79

[Section 19.8 end-period extension](chapter-19-end-period-exponent-followup.md) preserves 15 baseline mismatches, separates a checker exception-classification issue, and records a 23-case pass against separately timed sums and analytical bounds. The nontrivial end-period domain extends through abs(rate*years)=5000; final overflow and nonzero underflow still reject. Broader exponent and rounding coverage remains open under COV-84. Thirty-five selected COV categories are partially addressed; none closed.

[V-79](runtime-refresh-2026-11-05-r21.md) compiled 544 files, passed 331 scripts and matched 545 required blobs before and after at `c961e9064fbb07217c8c7af64adf909e399f165f`. Chapter 19: 41 compiled files and 31 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.6 RK4 range baseline](chapter-19-rk4-stage-range-baseline.md) records two observed failures involving a finite weighted increment and a finite callback stage. Derive exact stage inputs and outputs and check actual fixed/adaptive consumers; treat adaptive estimator/scale range as a separate obligation. Wider capstone provenance and manual reviews remain open.

## RK4 stage and adaptive trial range — V-80

[Section 19.6 RK4 range](chapter-19-rk4-range-followup.md) preserves 15 baseline mismatches, an intermediate half-step failure and a 23-case pass. It checks actual callbacks and fixed/adaptive consumers plus controlled adaptive acceptance and controller inputs. Finite complete stages, states, error and tolerance ratios are retained; an unrepresentable equal half-step split is reported without callbacks. This adds selected COV-82 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-80](runtime-refresh-2026-11-05-r22.md) compiled 545 files, passed 332 scripts and matched 546 required blobs before and after at `eaed8250b3400bedc612aa415c3cecb8f23b2af5`. Chapter 19: 42 compiled files and 32 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Fixed RK4 horizon baseline](chapter-19-rk4-fixed-grid-baseline.md) reproduces two fixed-grid false completed results, one beyond and one short of the reported horizon. Check representable grid alignment against independently derived constant-derivative balances and callback times. Wider floating-time behavior, capstone provenance and manual reviews remain open.

## Fixed RK4 horizon alignment — V-81

[Fixed RK4 grid correction](chapter-19-rk4-fixed-grid-followup.md) preserves nine baseline mismatches and a 19-case pass. The fixed solver integrates adjacent rounded endpoints, reaches the requested horizon and rejects collapsed grids before callbacks. Actual traces and independently derived balances cover overshoot, undershoot, ordinary non-dyadic grids and constant, linear and quadratic slopes. This adds selected COV-82 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-81](runtime-refresh-2026-11-05-r23.md) compiled 546 files, passed 333 scripts and matched 547 required blobs before and after at `22336bded4cb65dce8a0557561e7095978fd403f`. Chapter 19: 43 compiled files and 33 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Adaptive RK4 clock baseline](chapter-19-rk4-adaptive-grid-baseline.md) reproduces a state/time discrepancy when the proposed interval and represented time advance differ, even with an equal representable split in step-length arithmetic. Check common full and doubled endpoints, elapsed state and explicit resolution failures; preserve controller and evaluation-count behavior. Wider capstone provenance and manual reviews remain open.

## Adaptive RK4 clock alignment — V-82

[Adaptive RK4 clock correction](chapter-19-rk4-adaptive-clock-followup.md) retains eight baseline mismatches and a 21-case pass. The two trial paths use a common represented endpoint and the same elapsed interval. Near-ulp, no-progress, midpoint collapse and clipped final intervals are checked using real derivative callbacks and independently derived balances. Existing acceptance/rejection and range checks pass. This adds selected COV-82 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-82](runtime-refresh-2026-11-06-r01.md) compiled 547 files, passed 334 scripts and matched 548 required blobs before and after at `f462da2d7ff63750780e72884557ccfd4fa7df98`. Chapter 19: 44 compiled files and 34 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.6 account reference baseline](chapter-19-rk4-account-reference-baseline.md) reproduces three finite-result failures in the benchmark used by the Section 19.6 assessment. Check complete balances and actual assessment fields against independent references; reconcile true range failures with this helper’s contract. Wider capstone provenance and manual reviews remain open.

## Analytical account reference range — V-83

[Section 19.6 analytical account reference](chapter-19-rk4-account-reference-followup.md) retains 13 baseline mismatches, intermediate failures and a 28-case pass. It exercises the actual Section 19.6 assessment, complete balance arithmetic, signed underflow and Section 19.8’s stricter contract. This adds selected COV-84 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-83](runtime-refresh-2026-11-06-r02.md) compiled 548 files, passed 335 scripts and matched 549 required blobs before and after at `b5ed61885fc661feb72e9c27c8eb9f9ae220fecd`. Chapter 19: 45 compiled files and 35 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.5 Euler range and grid baseline](chapter-19-euler-range-grid-baseline.md) records a false Euler overflow, horizon overshoot and callbacks at zero horizon. Validate the distinct Euler driver against independent complete updates and represented time grids, and reconcile its step metadata. Wider capstone provenance and manual reviews remain open.

## Euler complete updates and represented time grid — V-84

[Section 19.5 Euler range and grid](chapter-19-euler-range-grid-followup.md) retains 13 baseline mismatches (including newly specified metadata) and a 21-case pass. It checks complete updates, independently derived represented endpoints, derivative calls and interval metadata. Existing Euler stability and convergence checks pass. This adds selected COV-84 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-84](runtime-refresh-2026-11-06-r03.md) compiled 549 files, passed 336 scripts and matched 550 required blobs before and after at `c7fb27159683d94cdf41aa1f6bd8a1cb6e5bd946`. Chapter 19: 46 compiled files and 36 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Euler amplification boundary baseline](chapter-19-euler-amplification-boundary-baseline.md) reproduces three discrepancies at the strict stability or cancellation boundaries. Verify complete-factor rounding separately from the exact classification and observed rounded trajectories. Wider capstone provenance and manual reviews remain open.

## Euler analytical boundaries — V-85

[Euler analytical boundaries](chapter-19-euler-analytical-boundary-followup.md) retains eight baseline mismatches and a 34-case pass. It checks exact stability separately from the rounded factor and observed Euler paths, and verifies the complete account benchmark and actual assessment fields. Existing Euler checks pass. This adds selected COV-84 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-85](runtime-refresh-2026-11-06-r04.md) compiled 550 files, passed 337 scripts and matched 551 required blobs before and after at `5621a516346213dd09780c0eba7c49a402aee143`. Chapter 19: 47 compiled files and 37 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.9 event order baseline](chapter-19-project-event-order-boundary-baseline.md) reproduces two deposits skipped because the rounded depletion time matched the jump time, although the deposits occurred strictly earlier. Verify ordering before timestamp rounding, keeping the exact-equality and time-zero policies, with actual event logs and independent zero- and nonzero-rate references. Wider capstone provenance and manual reviews remain open.

## Depletion and jump ordering — V-86

[Section 19.9 event ordering](chapter-19-project-event-order-followup.md) retains seven baseline mismatches and an 11-scenario pass. It checks event order before timestamp rounding, exact represented elapsed intervals, both time-zero and coincidence policies, and actual statuses, balances and event logs. This adds selected COV-83 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-86](runtime-refresh-2026-11-06-r05.md) compiled 551 files, passed 338 scripts and matched 552 required blobs before and after at `ab4dfb16846ebe7dff9867b9a0864870d7893f0f`. Chapter 19: 48 compiled files and 38 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.7 terminal jump and interpolation baseline](chapter-19-jump-policy-crossing-baseline.md) reproduces a strictly later deposit that incorrectly rescues a terminal simulation and a finite interpolation rejected by intermediate overflow. Verify actual terminal and nonterminal behavior, keeping Section 19.7's distinct exact-tie policy. Wider capstone provenance and manual reviews remain open.

## Terminal jump ordering and interpolation — V-87

[Section 19.7 terminal jump and interpolation](chapter-19-jump-policy-crossing-followup.md) retains seven baseline mismatches and a 17-case pass. It checks event order before timestamp rounding, exact represented elapsed intervals, exact-coincidence and time-zero rescue, signed nonterminal continuation, and finite crossing interpolation. Section 19.9’s distinct depletion-first tie policy is unchanged. This adds selected COV-83 evidence. Thirty-five selected COV categories are partially addressed; none closed.

[V-87](runtime-refresh-2026-11-06-r06.md) compiled 552 files, passed 339 scripts and matched 553 required blobs before and after at `f8e663fe51f1105dff594e5219320214076bafa8`. Chapter 19: 49 compiled files and 39 passing scripts. Independent review, supported platforms and release approval remain pending.

Next substantive item: [Section 19.7 standalone depletion baseline](chapter-19-standalone-depletion-boundary-baseline.md) reproduces a false no-crossing classification and infinity from the standalone Section 19.7 helper. Check the exact threshold, finite range and actual assessment fields. Wider capstone provenance and manual reviews remain open.

## Standalone depletion and equilibrium transition follow-ups — V-88–V-89

[Section 19.7 standalone depletion](chapter-19-standalone-depletion-boundary-followup.md) retains five baseline mismatches and a 24-case pass for the threshold, time range and actual assessment. The simulator policy is unchanged. [V-88](runtime-refresh-2026-11-06-r07.md) recorded 553 compiled files, 340 passing scripts and 554 required blobs verified. Its manifest was re-fetched and matched the starting main tree. This adds selected COV-83 evidence.

[Section 19.4 transition range](chapter-19-equilibrium-transition-range-followup.md) retains nine baseline mismatches and a 22-case pass against independent mean-reversion, reciprocal logistic and half-life references, including the actual assessment. This adds selected COV-84 evidence. Thirty-five selected categories remain partially addressed; none closed.

[V-89](runtime-refresh-2026-11-06-r08.md) compiled 554 files, passed 341 scripts and matched 555 required blobs before and after at `2dccee14e57ace03c2fc58a3226ff7d4d19fc7d5`. Chapter 19: 51 files and 41 passing scripts. Independent review, supported platforms and release approval remain pending.

Next: [Section 19.3 applied range baseline](chapter-19-linear-applied-range-baseline.md) records three finite results rejected by the actual Section 19.3 variable-rate, piecewise and Euler entry points. Check complete exponents, ordered segment balances and whole Euler updates. Wider capstone provenance and manual reviews remain open.

## Applied linear-account follow-up — V-90

[Section 19.3 applied range follow-up](chapter-19-linear-applied-range-followup.md) retains 12 baseline mismatches, an identical replay and a 27-case corrected pass. Independent references cover complete exponents, ordered segment states, affine Euler updates and actual assessment fields. This adds selected COV-84 evidence. Thirty-five selected categories remain partially addressed; none closed.

[V-90](runtime-refresh-2026-11-06-r09.md) compiled 555 files, passed 342 scripts and matched 556 required blobs before and after at `bf9d4fccf807a1ee631a737cb4b20e507808e0cc`. Chapter 19: 52 compiled files and 42 passing scripts. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 19.1 introductory model baseline](chapter-19-introductory-range-baseline.md) records finite growth, equilibrium and Euler failures, a rate endpoint boundary and an assessment output gap. Resume with independently derived expected results and reconcile the rate policy with Section 19.1. Wider capstone provenance and manual reviews remain open.

## Introductory account range and assessment — V-91

[Section 19.1 range and assessment](chapter-19-introductory-range-followup.md) retains 21 baseline mismatches, an identical replay, one intermediate signed-zero mismatch, and a 39-case final pass. This adds selected COV-84 evidence for complete balances, the effective-rate endpoint and actual Euler error fields. Thirty-five selected categories remain partially addressed; none are closed.

[V-91](runtime-refresh-2026-11-06-r10.md) compiled 556 Python files, passed 343 scripts and verified 557 required blobs before and after at `b8d9ad694136393a36aca2c06d9c0798062cb21c`. Chapter 19: 53 compiled files and 43 passing scripts. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 20.7 execution provenance baseline](chapter-20-execution-provenance-baseline.md) starts the outstanding COV-86 checks for actual source, environment, command and output provenance. The synthetic example’s pending fields are verified and intentional. Wider Chapter 19 capstone provenance and manual reviews remain open.

## Actual execution provenance — V-92

[Section 20.7 actual provenance](chapter-20-execution-provenance-followup.md) records an actual local child execution, observed Git source state, interpreter and argv, input hash, output and result. All 21 expanded cases passed; the baseline's 20 missing-behavior observations and initial reruns are retained. The original synthetic template still records pending execution. This adds selected COV-86 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-92](runtime-refresh-2026-11-06-r11.md) compiled 557 files, passed 344 scripts and verified 558 required blobs before and after at `641c6ad0304d242fd3a780b12908726b4778d724`. Chapter 20: 34 compiled files and 23 passing scripts. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 20.7 interrupted-write baseline](chapter-20-manifest-interrupted-write-baseline.md) reproduces a partial final JSON artifact and blocked retry after an injected write error. Check publication and no-overwrite behavior separately from durability and authenticity. Wider capstone provenance and manual reviews remain open.

## Complete manifest publication — V-93

[Section 20.7 manifest publication](chapter-20-manifest-publication-followup.md) retains seven baseline mismatches and ten passing corrected observations. Injected write and close failures leave the final path available for retry; competing writers retain a single complete document. This adds selected COV-86 evidence for local visibility and no replacement. Durability, authenticity and wider platform behavior remain open. Thirty-five selected categories remain partially addressed; none are closed.

[V-93](runtime-refresh-2026-11-06-r12.md) compiled 558 files, passed 345 scripts and verified 559 required blobs before and after at `7b2430e2a88336993306dd6b1394ee250cb357e2`. Chapter 20: 35 compiled files and 24 passing scripts. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Chapter 21 integrated execution baseline](chapter-21-integrated-provenance-baseline.md) records actual deterministic CLI output. Check an external run record binding command, dependency source bytes and stdout under COV-88, while keeping the teaching payload's pending fields. Wider capstone requirements and manual reviews remain open.

## Integrated capstone execution evidence — V-94

[Chapter 21 integrated run receipt](chapter-21-integrated-provenance-followup.md) records actual Section 21.9 CLI bytes, source hashes, command and exit. All ten checks passed, including changed-source and altered-output detection and a retained real import failure. The report itself remains unchanged and retains pending status. This adds selected COV-88 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-94](runtime-refresh-2026-11-06-r13.md) compiled 559 files, passed 346 scripts and verified 560 required blobs before and after at `44c6a0bcd5d5e8e6ab8ac84e9691c89610d3ed3e`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 21.4 central-difference baseline](chapter-21-central-difference-range-baseline.md) reproduces two finite complete stencil values rejected by the actual helper. Check COV-90 centered-difference arithmetic, existing perturbation guards and the actual integrated diagnostic. Wider capstone requirements and manual reviews remain open.

## Complete central-difference evaluation — V-95

[Section 21.4 complete central difference](chapter-21-central-difference-range-followup.md) retains 14 baseline mismatches, an identical replay, and a 24-case corrected pass including the actual integrated diagnostic. The 14-method existing regression passes with the former denominator-rejection test replaced by an independent finite-result reference. This adds selected COV-90 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-95](runtime-refresh-2026-11-07-r01.md) compiled 560 files, passed 347 scripts and verified 561 required blobs before and after at `a3f898d3824e5287da47129b18f58d6ec16af05b`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Implemented-interface baseline](chapter-21-implemented-interface-baseline.md) records actual callable signatures and report fields versus the intentional design catalog. Reconcile the implemented COV-88 contract without claiming that the draft's general interfaces already exist. Wider capstone requirements and manual reviews remain open.

## Implemented versus planned interfaces — V-96

[Implemented-interface reconciliation](chapter-21-implemented-interface-followup.md) retains eleven missing-map baseline observations, an identical replay, and 26 passing actual interface checks. Seven selected entry points are described separately from the unchanged six-area draft. This adds selected COV-88 evidence; it does not count reused numerical examples as new coverage. Thirty-five selected categories remain partially addressed; none are closed.

[V-96](runtime-refresh-2026-11-07-r02.md) compiled 561 files, passed 348 scripts and verified 562 required blobs before and after at `00fd462aa3a0da15d5babd6c26dc6e49c072e425`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [CF-04 splitting-property baseline](chapter-21-splitting-property-baseline.md) records subnormal rounding and individual-term overflow boundaries for the plan's same-date splitting claim. Reconcile its acceptance domain and tolerance with the implemented aggregation policy. Wider capstone requirements and manual reviews remain open.

## Cash-flow splitting acceptance — V-97

[CF-04 acceptance reconciliation](chapter-21-splitting-property-followup.md) specifies the represented-amount identity, finite-term domain and rounding comparison for CF-04. All 23 final checks passed; the two missing-policy baseline observations, exact replay and initial checker-assumption correction are retained. The valuation aggregation policy is unchanged. This adds selected COV-88 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-97](runtime-refresh-2026-11-07-r03.md) compiled 562 files, passed 349 scripts and verified 563 required blobs before and after at `12de5ae82ef9155593bf2b97ebfd034524bef0b5`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [INT-01 equivalent-factor baseline](chapter-21-equivalent-factor-property-baseline.md) records two finite long-horizon discrepancies after rounded rate conversion. Specify INT-01 acceptance using independently derived conversion-error propagation and convention references. Wider capstone requirements and manual reviews remain open.

## Equivalent-rate factor acceptance — V-98

[INT-01 factor acceptance](chapter-21-equivalent-factor-property-followup.md) specifies finite positive factors and conversion-error propagation for INT-01. All 33 checks passed, with two baseline policy gaps and an identical replay retained. Conversion and valuation implementations remain unchanged. This adds selected COV-88 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-98](runtime-refresh-2026-11-07-r04.md) compiled 563 files, passed 350 scripts and verified 564 required blobs before and after at `2a87994b660c5ea1f600a9187edf097d3ca70dce`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 8.1 earlier-helper baseline](chapter-08-earlier-derivative-guards-baseline.md) addresses the register's COV-51 earlier copies: Section 8.1 invokes callbacks on collapsed perturbations and returns an infinite estimate from finite samples. Check actual callback/preflight and complete-stencil range behavior without repeating Section 8.8 cases as new coverage. Other capstone requirements and manual reviews remain open.

## Earlier derivative-helper guards — V-99

[Section 8.1 earlier-helper follow-up](chapter-08-earlier-derivative-guards-followup.md) retains ten baseline mismatches, an identical replay, an initial checker serialization failure and 25 passing corrected cases. Section 8.1 now preflights represented perturbations before callbacks and evaluates complete sampled quotients before final rounding. This adds selected COV-51 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-99](runtime-refresh-2026-11-07-r05.md) compiled 564 files, passed 351 scripts and verified 565 required blobs before and after at `d702d2761735c11ab501900c899cae4557742a09`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 8.3 product/quotient baseline](chapter-08-product-quotient-range-baseline.md) records finite analytic product/quotient derivative results lost to intermediate overflow. Check complete expressions, callbacks and true final range without attributing completed sampled-stencil cases to those separate helpers. Remaining financial-PV and copied-helper ranges and manual review remain open.

## Complete product and quotient derivatives — V-100

[Section 8.3 analytic derivative follow-up](chapter-08-product-quotient-range-followup.md) retains eleven baseline mismatches, an identical replay and 34 passing corrected observations. Exact local-series references check complete results while actual callback traces check validation, order and single evaluation. The existing Section 8.3 suite passes. This adds selected COV-51 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-100](runtime-refresh-2026-11-07-r06.md) compiled 565 files, passed 352 scripts and verified 566 required blobs before and after at `2f6b47559fc7baa82e59772bbdfbd6445e5374e1`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 8.3 financial rational baseline](chapter-08-financial-rational-range-baseline.md) records finite average-cost and coverage-derivative results lost to separate float terms. Reconcile complete rational-expression ranges and denominator-domain guards for the financial examples. Discounted-payment and copied finite-difference helpers and manual review remain open.

## Financial rational-expression range — V-101

[Section 8.3 financial rational follow-up](chapter-08-financial-rational-range-followup.md) retains eleven baseline mismatches, an identical replay and 41 passing corrected observations. Complete polynomial-quotient references check finite results, true range failures and adjacent-pole behavior; the exact represented coverage denominator is documented separately from its financial interpretation. The existing Section 8.3 suite passes. This adds selected COV-51 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-101](runtime-refresh-2026-11-07-r07.md) compiled 566 files, passed 353 scripts and verified 567 required blobs before and after at `e674373645a4b9787b3a412fd8262ff9a4c30fdf`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Discounted-payment baseline](chapter-08-discounted-payment-range-baseline.md) records finite/zero values and a finite derivative lost to separate exponential/coefficient arithmetic. Check actual payment callbacks and complete scaling; preserve the value wrapper's unused derivative-argument behavior. Copied finite-difference and Section 8.1 financial helpers and manual review remain open.

## Discounted-payment callback range — V-102

[Section 8.3 discounted-payment follow-up](chapter-08-discounted-payment-range-followup.md) retains eleven expanded baseline mismatches, an identical replay, earlier screen/rerun and 32 passing final cases. Independent separate discounted-term references check complete coefficient scaling, zero/cancelled identities, genuine final overflow and actual callback arguments/order. The existing Section 8.3 suite passes. This adds selected COV-51 evidence. Thirty-five selected categories remain partially addressed; none are closed.

[V-102](runtime-refresh-2026-11-07-r08.md) compiled 567 files, passed 354 scripts and verified 568 required blobs before and after at `0b109a17f2ee256a3cdffeeeffb0417720bcf3ed`. Independent review, supported platforms, release acceptance and canonical approval remain pending.

Next: [Section 8.1 initial-PV baseline](chapter-08-initial-pv-range-baseline.md) records finite PV/derivative/stable-quotient results lost to premature underflow in Section 8.1's distinct financial functions. Preserve their domains and derive complete references. The copied Section 8.3 centered difference and other early derivative helpers and manual review remain open.

## V-103 checkpoint — 2026-11-07

[Section 8.1 financial range](chapter-08-initial-pv-range-followup.md): forty corrected checks pass; seventeen baseline mismatches and valid baseline replay retained. [Section 8.3 centered wrapper](chapter-08-centered-copy-followup.md): eight checks pass; six baseline observations retained, including two new delegation requirements. The invalid missing-directory replay setup and corrected harness are disclosed separately.

[V-103](runtime-refresh-2026-11-07-r09.md) at `a6441d707337946a76e059c6cf53a5b05291afa0`: 569 Python files compiled, 356 scripts passed, 570 required source/fixture hashes verified before/after. Counts derive from this pinned tree. Thirty-five selected COV categories remain partial, none closed; this is not a completion percentage or independent sign-off.

Next substantive work: [Section 8.2 polynomial range baseline](chapter-08-polynomial-range-baseline.md), including two confirmed finite-result failures and the remaining centered-difference copy. Resume there without repeating completed Section 8.1 financial or Section 8.3 wrapper examples. Reviewer, supported-platform, release and canonical decisions remain pending.

## V-104 checkpoint — Section 8.2

[Polynomial and centered-copy follow-up](chapter-08-polynomial-range-followup.md): 64 checks pass, with 22 baseline mismatches and a byte-identical replay retained. Exact power-sum references independently check rational Horner evaluation and point-specific derivatives; the coefficient API rejects unrepresentable outputs and the centered wrapper uses the guarded Section 8.1 helper. Initial checker serialization failure and reruns are disclosed. Existing Section 8.2 reference checks also pass.

[V-104](runtime-refresh-2026-11-07-r10.md) at `78b09101177563c3511c1932f6a4e7469567e7bc`: 570 files compiled, 357 scripts passed, 571 required hashes verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer sign-off, supported platforms, release acceptance and canonical approval remain pending.

Next substantive obligation: [Section 8.2 financial cost-output baseline](chapter-08-cost-output-baseline.md), where a finite accepted quantity returns infinity. Derive complete financial references and establish the finite-output contract; do not repeat the completed polynomial or centered-copy corpus.

## V-105 checkpoint — Section 8.2 cost output

[Cost-output follow-up](chapter-08-cost-output-followup.md) retains four baseline mismatches and an identical replay; all 50 corrected checks pass. Thirty-two independent Decimal value/derivative references establish complete-expression rounding, twelve guard checks preserve quantity domains, and six composition regressions preserve profit call relationships. Three returned infinities now raise OverflowError; one one-ulp difference is reconciled under the explicit new rounding policy. No marginal-cost baseline failure is claimed. Existing Section 8.2 and polynomial-range suites pass.

[V-105](runtime-refresh-2026-11-07-r11.md) at `7db1525c2f390b0eb9afa431c08648b6450737d3`: 571 files compiled, 358 scripts passed, 572 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [Section 8.4 callback and centered-copy baseline](chapter-08-chain-callback-baseline.md). Actual probes retain a nonfinite chain product, an identity quotient yielding NaN instead of 1, and collapsed perturbations that still invoke callbacks. Preserve callback order/count and derive full sampled quotient/error contracts; do not repeat completed Section 8.2 cost/polynomial examples.

## V-106 checkpoint — Section 8.4 callback and centered copy

[Chain callback follow-up](chapter-08-chain-callback-followup.md): all 55 checks pass; ten baseline mismatches and an identical original-source replay retained. Independent Decimal products and exact sampled quotient references check actual Section 8.4 calls. Callback arguments/order/counts, short circuit, exception identity, signed zero/underflow, default step and callable-before-controls precedence are checked. Nonfinite final chain products reject and invalid perturbations reject before callbacks. The existing Section 8.4 suite also passes.

[V-106](runtime-refresh-2026-11-07-r12.md) at `9d138bf2bd1fa0ab5806d0ec3e9202b0f26f2cf1`: 572 files compiled, 359 scripts passed, 573 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [Section 8.4 variable-rate PV baseline](chapter-08-variable-rate-pv-baseline.md). Actual probes lose finite complete PV/sensitivity results to underflow and return NaN for zero amount. Independent 200/400-digit references agree for the returned represented rate. Establish complete scaling and zero identities while preserving the intended factor-rate convention; do not repeat completed callback/centered-copy examples.

## V-107 checkpoint — Section 8.4 variable-rate PV

[Variable-rate PV follow-up](chapter-08-variable-rate-pv-followup.md): all 63 checks pass; sixteen baseline mismatches, an identical replay and corrected rerun retained. Independent 1800/2400-digit log-scale references check complete coefficients/exponents, zero identities and finite sensitivity recovery when PV rounds to zero. Six independently rounded affine-rate cases preserve the public rate convention. Input domains, signed zeros and validation precedence remain checked. The strengthened validation-priority discriminator did not change observation JSON. Existing Section 8.4 and callback suites also pass.

[V-107](runtime-refresh-2026-11-07-r13.md) at `21ebbc28a1b08b93c9103d791c90d6bab15ec815`: 573 files compiled, 360 scripts passed, 574 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [Section 8.4 discrete-compounding baseline](chapter-08-discrete-compounding-range-baseline.md), with [three retained value/sensitivity probe pairs](chapter-08-discrete-compounding-range-baseline.json). Actual intermediate overflow/underflow loses finite complete values and zero-principal identities. Preserve the intended nominal-rate/base/exponent conventions while deriving full results; do not repeat completed variable-rate PV examples.

## V-108 checkpoint — Section 8.4 discrete compounding

[Discrete-compounding follow-up](chapter-08-discrete-compounding-range-followup.md): all 74 expanded checks pass; sixteen expanded baseline mismatches and a byte-identical replay retained. The initial 69-case baseline/corrected run is also retained. Exact rational integer powers and independent Decimal direct powers at 1600/2200 digits check complete values/sensitivities. Selected rounded bases, exact n·t and n·t−1 behavior near 2^53, signed zero identities, final output/error policy and invalid base/count/quantity behavior are checked. Existing Section 8.4 and variable-rate PV suites pass.

[V-108](runtime-refresh-2026-11-07-r14.md) at `df9ac9bf2952edc78ec5264a25d7caf7f90a21e5`: 574 files compiled, 361 scripts passed, 575 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [large integer period-count baseline](chapter-08-large-period-count-baseline.md), with [three retained value/sensitivity probe pairs](chapter-08-large-period-count-baseline.json). Count 10**400 is accepted by the positive-integer guard but base division raises OverflowError despite finite rounded-base expectations. Extend conversion while preserving already working base conventions; do not repeat completed power-scaling examples.

## V-109 checkpoint — Section 8.4 large period counts

[Large-count follow-up](chapter-08-large-period-count-followup.md): all 78 checks pass; forty-two baseline observations and a byte-identical replay retained. Fourteen base/value/sensitivity triples fail at the same original conversion point; this is not forty-two distinct defects. Independent Decimal count conversion and direct powers at 1600/2200 digits check conversion thresholds, huge counts with nonzero quotients and working 2^53+1 denominator rounding. The fallback is used only when float/int division overflows. Existing Section 8.4 and 74-case compounding suites pass.

[V-109](runtime-refresh-2026-11-07-r15.md) at `a93acb89609087281b4e1872c6420313ddf7adca`: 575 files compiled, 362 scripts passed, 576 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [nested-power range baseline](chapter-08-nested-power-range-baseline.md), with [five exact-polynomial/actual probe pairs](chapter-08-nested-power-range-baseline.json). Actual finite outputs differ from one-rounding references and nonfinite outputs/errors are inconsistent; establish the accuracy/overflow contract before editing. Price/log-growth, other earlier copies and independent review remain open. Do not repeat completed count-conversion or compounding examples.

## V-110 checkpoint — Section 8.4 nested-power derivative

[Nested-power follow-up](chapter-08-nested-power-range-followup.md): all 45 checks pass; seventeen baseline mismatches and an identical replay retained. Independent expanded rational monomials check a factored rational implementation with one final rounding. An oracle-only monotone float-bit search finds adjacent finite/overflow inputs; both signs, tiny values, seeded magnitudes and type/domain guards are checked. Six baseline infinities now raise OverflowError; eleven finite differences are reconciled under the explicit accuracy contract. Existing Section 8.4 and 78-case large-count suites pass.

[V-110](runtime-refresh-2026-11-07-r16.md) at `76208b8f944cf6ab706ae75f94cc0329d1f3dbfe`: 576 files compiled, 363 scripts passed, 577 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [price/log-growth baseline](chapter-08-price-log-growth-baseline.md), with [five retained probe pairs](chapter-08-price-log-growth-baseline.json). Price returns infinity at 1e104 while larger unrepresentable cases raise OverflowError; selected log-growth outputs match their represented-ratio references. Establish price output/accuracy consistency and preserve or explicitly reconcile the rounded base and represented coefficient convention. Do not repeat completed nested-power/count examples.

## V-111 checkpoint — Section 8.4 price/log-growth contracts

[Price/log-growth follow-up](chapter-08-price-log-growth-followup.md): all 62 checks pass; nine baseline price mismatches and an identical replay retained. Two returned infinities now raise OverflowError; seven finite differences are reconciled under the explicit complete-cubic rounding contract. Independent two-stage affine bases, exact Decimal cubic products, rational growth ratios and an oracle-only adjacent price boundary search preserve existing represented-base semantics. Log-growth code is unchanged; its endpoint/monotonicity finite-output argument states binary64 rounding assumptions. Existing Section 8.4 and nested-power suites pass.

[V-111](runtime-refresh-2026-11-07-r17.md) at `99ef9ddc1fab5e20ca83df6254d639720ff23b36`: 577 files compiled, 364 scripts passed, 578 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [Section 8.5 exponential-derivative baseline](chapter-08-exponential-derivative-range-baseline.md), with [four retained probes](chapter-08-exponential-derivative-range-baseline.json). Separate coefficient/exponential arithmetic loses finite signed results and zero-scale identities. Establish complete represented-input scaling and final output/error conventions while preserving type/domain behavior; other Section 8.5 helper/copy and independent review obligations remain open. Do not repeat completed Section 8.4 price/nested-power examples.

## V-112 checkpoint — Section 8.5 exponential derivative

[Exponential-derivative follow-up](chapter-08-exponential-derivative-range-followup.md): all 34 checks pass; fourteen baseline mismatches and a byte-identical replay retained. Independent log-amplitude references at 1600/2200 digits and exact special cases check complete coefficient/exponent scaling, signed zeros, tiny inputs and true final overflow. One ordinary rounding difference is reconciled under the explicit complete-expression contract. Zero-sign flags and raw stdout hashes preserve sign details across JSON serialization. Existing Section 8.5 checks pass.

[V-112](runtime-refresh-2026-11-07-r18.md) at `8a23628022d832fbd80422aaf6ca582b28917de6`: 578 files compiled, 365 scripts passed, 579 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [logarithm-derivative baseline](chapter-08-logarithm-derivative-range-baseline.md), with [four retained probes](chapter-08-logarithm-derivative-range-baseline.json). Three positive-argument examples lose finite complete ratios; a cancellation-domain example requires explicit reconciliation of exact represented versus rounded argument policies. Derive signed/zero/overflow quotient expectations and preserve validation behavior. Other Section 8.5 financial and copied-helper obligations remain open. Do not repeat completed exponential-derivative or Section 8.4 examples.

## V-113 checkpoint — Section 8.5 logarithm derivative

[Logarithm-derivative follow-up](chapter-08-logarithm-derivative-range-followup.md): all 33 checks pass; seven baseline mismatches and an identical replay retained. Independent Decimal rounded-domain operations and rational reciprocal references check complete quotient recovery, signed zero/underflow and final output guards. The rounded-positive argument gate is explicitly retained, including the cancellation probe's ValueError; the domain is not widened. Existing Section 8.5 and 34-case exponential suites pass.

[V-113](runtime-refresh-2026-11-07-r19.md) at `04f45d68c3aaf1c3a25838fba4417df5198614c0`: 579 files compiled, 366 scripts passed, 580 required blobs verified before/after. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [accumulation scaling baseline](chapter-08-accumulation-range-baseline.md), with [four retained value/time/rate triples](chapter-08-accumulation-range-baseline.json). Complete Decimal references at 200/400 digits expose finite-result loss, zero identities and sensitivities that remain finite when the value itself is unrepresentable. Establish scaling/output policy and preserve input domains/order. PV/shock, log-return, stable quotient and centered-copy obligations remain open. Do not repeat completed exponential/logarithm derivative examples.

## V-114 checkpoint — Section 8.5 accumulation scaling

[Accumulation follow-up](chapter-08-accumulation-range-followup.md): all 137 checks pass; 37 baseline mismatches and a byte-identical replay retained. Independent 1600/2200-digit log-amplitude references check complete values and sensitivities, signed zero/underflow, true final overflow and validation precedence. Two baseline mismatches enforce the new no-rounded-value-delegation requirement; mismatches are not distinct defect counts. Existing Section 8.5, exponential and logarithm suites pass.

At `a2de6dbfdacb2ef34d30674ee51b5509a8dc4f35`, six scoped files compiled and four scripts passed, with six source/checker hashes verified before/after. Fresh full-tree inventory: 580 Python files, 367 check/test scripts and 581 required source/fixture blobs. This is scoped validation; V-113 remains the latest full candidate Linux run (579/366/580 at its earlier revision). Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [PV/rate-sensitivity baseline](chapter-08-pv-range-baseline.md), with [four pinned actual probe pairs](chapter-08-pv-range-baseline.json). Complete 200/400-digit references expose finite-result loss, nonzero sensitivity beside a zero price, finite sensitivity beside unrepresentable PV and lost zero-payment identities. Establish the final-output/scaling policy and preserve input order/domains, then address rate shock. Log-return, stable quotient, centered copy, resource limits and independent review remain open. Do not repeat the completed accumulation, exponential or logarithm corpus.

## V-115 checkpoint — Section 8.5 PV and rate sensitivity

[PV/rate-sensitivity follow-up](chapter-08-pv-range-followup.md): all 93 checks pass; 26 baseline mismatches and a byte-identical replay retained. Independent 1600/2200-digit log-amplitude references check complete values/sensitivities, signed zero/underflow, true final overflow and validation priority. One baseline mismatch enforces the new direct-sensitivity requirement; mismatches are not distinct defect counts. Pinned corrected observations match local results.

[V-115 full runtime](runtime-refresh-2026-11-08.md) at `536dc531ca19a913507977f63df20d2cefd1f90b`: 581 Python files compiled, 368 scripts passed and 582 required source/fixture hashes verified before/after. This fresh pinned-tree run includes both V-114 accumulation and V-115 PV checkers. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [rate-shock baseline](chapter-08-rate-shock-range-baseline.md), with [four pinned actual probe/reference pairs](chapter-08-rate-shock-range-baseline.json). Independent complete-price differences at 1600/2200 digits expose finite-change loss through intermediate PV/exponential/product range and a lost zero-payment identity. Preserve years/change prevalidation and remaining input domains/order, explicitly reconcile shifted-rate/exponent/final-output conventions, then continue log-return, stable quotient and centered copy. Resource limits and independent review remain open. Do not repeat completed PV/sensitivity or accumulation examples.

## V-116 checkpoint — Section 8.5 complete rate shock

[Rate-shock follow-up](chapter-08-rate-shock-range-followup.md): all 57 checks pass; 14 baseline mismatches and a byte-identical replay retained. Independent complete Decimal price differences at 1600/2200 digits check signed shocks, tiny products, large/cancelled exponents, zero identities, final overflow and validation priority. One baseline mismatch enforces the new complete-change independence requirement; mismatches are not distinct defect counts. Pinned corrected observations match local results.

At `63ff224ef85691be6a513db55f27c3f567889f76`, eight scoped Python files compiled and six scripts passed, with eight exact Git blobs verified before/after. Fresh full-tree inventory is 582 Python files, 369 check/test scripts and 583 required source/fixture blobs. This is scoped validation; [V-115](runtime-refresh-2026-11-08.md) remains the latest full candidate Linux pass (581/368/582 at its earlier revision). Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [log-return baseline](chapter-08-log-return-range-baseline.md), with [eight pinned observations](chapter-08-log-return-range-baseline.json): four finite-model range failures and four working half-price, adjacent-unity and equal-price controls. Derive a range-safe evaluation while preserving near-unity accuracy, positive-price domains, validation order and equal-price zero behavior. Stable quotient, centered-copy, resource limits and independent review remain open. Do not repeat completed rate-shock/PV/accumulation examples.

## V-117 checkpoint — Section 8.5 log-return range

[Log-return follow-up](chapter-08-log-return-range-followup.md): all 95 checks pass; 20 baseline failures and a byte-identical replay retained. Independent complete-ratio Decimal logarithms at 200/400 digits check extreme price ratios, branch boundaries, adjacent/equal prices, seeded positive binary64 pairs and input/validation guards. The near-unity formula remains; distant ratios use bounded mantissa/exponent normalization. Pinned corrected observations match local results. Failures are not distinct defect counts.

[V-117 full runtime](runtime-refresh-2026-11-08-r2.md) at `31c777e7b1e41eaa3913a5144a69c6cb56cf914a`: 583 Python files compiled, 370 scripts passed and 584 required source/fixture hashes verified before/after. This fresh pinned-tree run includes both V-116 rate-shock and V-117 log-return changes/checkers. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [stable exponential quotient baseline](chapter-08-stable-exponential-quotient-baseline.md), with [six pinned observations](chapter-08-stable-exponential-quotient-baseline.json): four finite-result range failures and two working tiny/large-step controls. Independent complete exponential differences divided by step agree at 1600/2200 digits. Establish complete scaling/output and represented x+h conventions while preserving validation and nonzero-step domain, then continue the centered copy. Resource limits and independent review remain open. Do not repeat completed log-return/rate-shock/PV/accumulation examples.

## V-118 checkpoint — Section 8.5 stable exponential quotient

[Stable-quotient follow-up](chapter-08-stable-exponential-quotient-followup.md): all 66 checks pass; 23 baseline mismatches and a byte-identical replay retained. Independent complete exponential differences divided by step at 1600/2200 digits check finite-result recovery, tiny steps, cancellation, positive-zero underflow, true final overflow and validation priority. Mismatches include exception-policy differences, not distinct defect counts. Pinned corrected observations match local results.

At `67cfc7f76615c8144d200c0b9478547b894fe506`, ten scoped Python files compiled and eight scripts passed, with ten exact Git blobs verified before/after. Fresh full-tree inventory: 584 Python files, 371 check/test scripts and 585 required source/fixture blobs. This is scoped validation; [V-117](runtime-refresh-2026-11-08-r2.md) remains the latest full candidate Linux pass (583/370/584 at its earlier revision). Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [Section 8.5 centered-copy baseline](chapter-08-centered-05-baseline.md), with [five pinned actual probes and callback traces](chapter-08-centered-05-baseline.json): two NaN failures, two explicit finite/distinct-perturbation preflight requirements and one default-step control. Use rational sampled quotient expectations and preserve callable-before-controls validation, default step, callback order/count and exception propagation. Resource limits and independent review remain open. Do not repeat completed Section 8.5 analytic helpers.

## V-119 checkpoint — Section 8.5 centered-difference copy

[Centered-copy follow-up](chapter-08-centered-05-followup.md): all 47 checks pass; 11 baseline mismatches and a byte-identical replay retained. Six mismatches exercise strengthened perturbation preflight; five concern returned nonfinite estimates. Exact rational sampled quotients, 21 separate Decimal oracle crosschecks at 1600/2200 digits, actual callback order/count, invalid-result short circuit, original-exception identity and callable-before-controls priority are checked. Pinned corrected observations match local results. Mismatches are not distinct defect counts.

[V-119 full runtime](runtime-refresh-2026-11-08-r3.md) at `5b919e8b93caf2cd4d6f003b61f60d07bec4bd69`: 585 Python files compiled, 372 scripts passed and 586 required source/fixture hashes verified before/after. This fresh pinned-tree run includes both V-118 quotient and V-119 centered-copy changes/checkers. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [distinct Section 8.6 PV-curvature baseline](chapter-08-pv-curvature-range-baseline.md), with [six pinned actual failures](chapter-08-pv-curvature-range-baseline.json). Complete C·t²·exp(-r·t) references at 200/400 digits agree and expose subnormal loss, squared-horizon underflow/overflow, premature exponential overflow and lost zero identities. Preserve years-first validation and input domains; assess other Section 8.6 copies separately. This continues COV-49 other-helper/range and COV-51 implicit-contract/resource/review scope without repeating completed Section 8.5 examples.

## V-120 checkpoint — Section 8.6 PV rate curvature

[PV-curvature follow-up](chapter-08-pv-curvature-range-followup.md): all 50 expanded checks pass; 23 expanded baseline mismatches and an identical replay retained, alongside the initial 49-case evidence. Independent Decimal log-amplitude references at 1600/2200 digits check complete three-factor scaling, signed zero/underflow, true final overflow and validation priority. An explicit finite-curvature/overflowing-PV discriminator passes. One baseline mismatch enforces complete-curvature independence; mismatches are not distinct defect counts. Existing Section 8.6 reference/order checks pass.

At `ac2909c8f4b7b557c278f8f99f0c672862c3f3b3`, four scoped Python files compiled and two scripts passed, with four exact Git blobs verified before/after. Fresh full-tree inventory: 586 Python files, 373 check/test scripts and 587 required source/fixture blobs. This is scoped validation; [V-119](runtime-refresh-2026-11-08-r3.md) remains the latest full candidate Linux pass (585/372/586 at its earlier revision). Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [local Section 8.6 PV/first-derivative baseline](chapter-08-section-06-pv-baseline.md), with [four pinned paired probes](chapter-08-section-06-pv-baseline.json). Independent complete Decimal references at 200/400 digits expose lost finite prices/sensitivities, finite sensitivity beside unrepresentable price and zero identities. Preserve local validation/domain conventions. Taylor/exact shocks, cash-flow, polynomial and sampled-second-difference range obligations remain separate; do not attribute completed Section 8.5/curvature passes to them. Resource limits and independent review remain open.

## V-121 checkpoint — Local Section 8.6 PV and first sensitivity

[Local PV-copy follow-up](chapter-08-section-06-pv-followup.md): all 93 checks pass; 31 baseline mismatches and a byte-identical replay retained. Independent log-amplitude references at Decimal 1600/2200 digits check complete values/sensitivities, finite sensitivity beside zero/unrepresentable PV, signed zero/underflow, final overflow and validation priority. One baseline mismatch enforces complete first-sensitivity independence; mismatches are not distinct defect counts. Pinned corrected observations match local results; curvature/reference/order regressions are included.

[V-121 full runtime](runtime-refresh-2026-11-08-r4.md) at `5eeda11e6454396ad61cd0ea69e19ebc7c5fc38b`: 587 Python files compiled, 374 scripts passed and 588 required source/fixture hashes verified before/after. This fresh pinned-tree run includes V-120 curvature and V-121 local PV-copy changes/checkers. Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [local Section 8.6 Taylor/exact-shock baseline](chapter-08-section-06-shock-baseline.md), with [four actual probe triples](chapter-08-section-06-shock-baseline.json). Complete Decimal Taylor/price-difference references agree at 1600/2200 digits. Probes distinguish working controls, finite complete changes/sums lost to intermediate range and zero-shock identities. Explicitly reconcile represented product/sum, zero signs, order guards and final-output policy before editing. Cash-flow, polynomial, sampled-second-difference, resource and independent-review obligations remain separate.

## V-122 checkpoint — Local Section 8.6 Taylor and exact shocks

[Local shock follow-up](chapter-08-section-06-shock-followup.md): all 163 checks pass; 24 baseline mismatches and a byte-identical replay retained. Independent expanded Decimal Taylor/log-amplitude and two-price references at 1600/2200 digits check cancellation, complete scaling, zero-sign conventions, shifted-rate/product policy, final overflow and input/order priority. Three baseline mismatches enforce complete-shock independence; mismatches are not distinct defect counts. Pinned corrected observations match local results.

At `37b29e56354a02fbccb747ff0c77bbd45cd67edd`, six scoped Python files compiled and four scripts passed, with six exact Git blobs verified before/after. Fresh full-tree inventory: 588 Python files, 375 check/test scripts and 589 required source/fixture blobs. This is scoped validation; [V-121](runtime-refresh-2026-11-08-r4.md) remains the latest full candidate Linux pass (587/374/588 at its earlier revision). Thirty-five selected COV categories remain partially addressed; none is closed. Independent reviewer, supported-platform, release and canonical decisions remain pending.

Next: [signed cash-flow derivative baseline](chapter-08-cash-flow-derivatives-baseline.md), with [five actual aggregate probes](chapter-08-cash-flow-derivatives-baseline.json) including a reordered working control. Complete signed references expose cancellation, order-dependent overflow, extreme discounted terms and subnormal derivative loss. Preserve signed payments, nonnegative horizons, rate-first/empty validation and one-shot iteration; reconcile aggregate output policy before term rounding. Polynomial, sampled-second-difference, resource and independent-review obligations remain separate.


## V-123 checkpoint — Signed cash-flow aggregate derivatives

[Cash-flow aggregate follow-up](chapter-08-cash-flow-derivatives-followup.md):63 selected checks pass;21 expanded baseline mismatches and byte-identical replay retained, alongside the original five-probe screen. Complete signed references agree at Decimal1600/2200 digits. Equal-exponent grouping/common-scale summation repairs cancellation, order overflow and subnormal derivatives while preserving signed cash flows, nonnegative horizons, rate-first/empty validation and one-shot iteration. Zero/final-range conventions are explicit; arbitrary cancellation/resource and independent-review limits remain open.

Seven scoped files compiled and five scripts passed, exact candidate blobs verified before/after. Executable source pinned at `a02160a18fcb320ffb537ea5b5cf7bce8e64a3d3`, with [publication verification](chapter-08-cash-flow-derivatives-publication-verification.json). Fresh inventory589 Python files/376 scripts/590 required source-fixture blobs is an inventory, not a full pass. V-121 remains the last full candidate Linux run pending a fresh pinned refresh after the accumulated V-122/V-123 changes. Thirty-five selected COV categories remain partially addressed; none closed.

Next substantive item: Section8.6 polynomial/derivative-coefficient complete-expression range/output contracts with independent exact references, then sampled-second differences. Source/test counts do not grant reviewer/platform/release/canonical approval. Book1 progress remains independently tracked.


## V-124 checkpoint — Pinned full candidate Linux refresh

[V-124 report](runtime-refresh-2026-11-08-r5.md): at `a02160a18fcb320ffb537ea5b5cf7bce8e64a3d3`, 589/589 Python files compiled, 376/376 check/test scripts passed, and 590/590 required source/fixture hashes matched before/after execution. Exact runnable observer, per-file results and source manifest retained. Includes accumulated V-122/V-123 executable changes. Thirty-five selected COV categories remain partially addressed; none closed. This is one candidate Linux runtime, not independent review, supported-platform coverage, release or canonical approval.

Next substantive item remains Section 8.6 polynomial/derivative-coefficient complete-expression range/output contracts with independent exact references, then sampled-second differences. Book 1 remains independently tracked.


## Polynomial range checkpoint — initial observations retained

[Nine pinned probes](chapter-08-section-06-polynomial-baseline.md) advance the next Section8.6 polynomial/derivative-coefficient item: four mismatches against independent complete rational references, including two proposed finite-output/error policies. Initial failures retained; source unchanged and no corrected rerun claimed. Next: reconcile rounding/output/validation-order contracts and implement a scoped correction, then sampled-second differences. V-124 remains the full candidate runtime at its pinned revision; no COV category closed.


## V-125 checkpoint — Complete polynomial/derivative output

[Polynomial follow-up](chapter-08-section-06-polynomial-followup.md):128 corrected predicates passed;127 baseline observations retain five mismatches and an identical replay. Excessive-order baseline omitted explicitly; corrected guard executed. Source/manuscript now agree on exact represented-input complete-expression rounding, finite-output errors, signed underflow, order/consumption/validation priority. Forty-eight Chapter8 files compiled and38 scripts passed; candidate blobs verified before/after. Fresh inventory590 Python/377 scripts/591 required Python-fixture blobs is not a full pass; V-124 remains latest full candidate Linux runtime. Thirty-five selected COV categories remain partially addressed; none closed.

Next substantive item: Section8.6 sampled-second-difference numerator/denominator/output range and callback contracts with independent rational expectations. Arbitrary-degree resources, broader coverage and reviewer/platform/release/canonical acceptance remain open. Book1 has separate trackers.


## V-126 checkpoint — Complete sampled second difference

[Section8.6 sampled quotient](chapter-08-section-06-centered-followup.md):70 corrected predicates passed;16 baseline mismatches and identical70-observation replay retained. Callback/control contracts preserved; exact h² and complete numerator/output conventions explicit. Initial replay-selector error and two legacy Section8.6 policy-assertion failures retained separately, followed by corrected reruns. Final Chapter8 scope49 compiled/39 scripts passed with exact49 blobs verified before/after. Fresh inventory591/378/592 is not a full runtime; V-124 remains latest full pinned run pending refresh. Thirty-five selected COV categories remain partial; none closed.

Next substantive item: Section8.7 implicit circle/break-even numerical range and input/output contracts, then bond/exposure/centered-copy obligations. Broader noisy-sample/resource coverage and independent reviewer/platform/release/canonical approval remain open. Book1 progress remains separately tracked.


Section8.7 next-item checkpoint: [eight circle/break-even probes](chapter-08-section-07-circle-break-even-baseline.md) retain five mismatches against complete independent references and three controls. Source unchanged; contract reconciliation/correction is next, followed by bond/exposure/centered-copy obligations. No COV closure.


## V-127 checkpoint — Full pinned candidate Linux refresh

[V-127 full report](runtime-refresh-2026-11-08-r6.md) at `1c7aa7fb7d3fd229f77ef9d0a03584d010e9f9f2`:591/591 Python files compiled,378/378 check/test scripts passed,592/592 required Python/fixture hashes verified before/after. Includes accumulated V-125/V-126 executable/checker changes. Exact runner,per-file outputs/digests and source manifest retained. Earlier baseline and legacy-predicate failures remain separate. Thirty-five selected COV categories remain partially addressed; none closed. One candidate Linux runtime only; independent mathematical/editorial/platform/release/canonical acceptance remains open.

Next substantive item: [Section8.7 circle/break-even baseline](chapter-08-section-07-circle-break-even-baseline.md),eight actual probes/five mismatches; reconcile numerical and input/output contracts before correction, followed by bond/exposure/centered-copy obligations. Book1 remains separately tracked.


## V-128 checkpoint — Circle and break-even output contracts

[Section8.7 implicit follow-up](chapter-08-section-07-circle-break-even-followup.md):142 corrected predicates passed;29 expanded baseline mismatches and identical142-observation replay retained,alongside the original8-probe screen. Complete circle/break-even expressions avoid intermediate range loss; finite-output/signed-zero/composition policies and preserved input domains/priority documented. Chapter8 scope50 compiled/40 scripts passed,50 exact candidate blobs verified before/after. Fresh inventory592/379/593 is not a full run;V-127 remains latest full candidate Linux pass. Thirty-five selected categories partial;none closed.

Next: Section8.7 bond price/derivative/reciprocal-yield sensitivity numerical and input/output contracts,then exposure/slope/centered copy. Conditioning/branch/resource and independent mathematical/editorial/platform/release/canonical acceptance remain open. Book1 has separate trackers.


Next-item checkpoint: [12 Section8.7 bond probes](chapter-08-section-07-bond-baseline.md) retain actual price/derivative/reciprocal observations against proposed complete represented-base references. No bond correction or pass claimed; reconcile input/base/final-output conventions next.


## V-129 checkpoint — Complete positive-flow bond outputs

[Section8.7 bond follow-up](chapter-08-section-07-bond-followup.md):177 corrected predicates passed;62 expanded baseline mismatches and identical177-observation replay retained,alongside original12-probe screen. Exact complete price/derivative/reciprocal with represented1+y base,finite-output/signed-underflow policies and input/yield-first/one-shot contracts documented. Chapter8 scope51 compiled/41 scripts passed;51candidate blobs verified before/after. Fresh inventory593/380/594 is not a full run;V-127 remains latest full candidate Linux evidence pending refresh. Thirty-five selected COV categories partial;none closed.

Next substantive item: Section8.7 exposure/circle-slope and centered-copy numerical/input/output contracts. Resource,conditioning,branch/model and independent mathematical/editorial/platform/release/canonical acceptance remain open. Book1 tracked separately.


Next-item checkpoint: [nine Section8.7 slope/exposure/centered probes](chapter-08-section-07-exposure-centered-baseline.md) retain five initial mismatches and four controls,including proposed output/preflight policies and actual callback traces. No correction/pass claimed;expanded contract review is next.


## V-130 checkpoint — Full pinned candidate Linux refresh

[V-130 full evidence](runtime-refresh-2026-11-08-r7.md) at `5e574af2b055c7822e053fed5d0f5f24870d79bb`:593/593 Python sources compiled,380/380 check/test scripts passed,594/594 required Python/fixture blobs verified before/after. Includes accumulated V-128/V-129 executable/checker changes. Per-file outputs/digests,exact runner and source manifest retained;earlier scoped failures remain separate. Thirty-five selected COV categories partial;none closed. One candidate Linux runtime only;independent mathematical/editorial/platform/release/canonical acceptance remains open.

Next substantive item:[nine Section8.7 slope/exposure/centered probes](chapter-08-section-07-exposure-centered-baseline.md),five initial mismatches/four controls;reconcile complete-output and callback-preflight contracts,then expand references and correct. Conditioning/branch/noise/resource scope stays open. Book1 tracked independently.


## V-131 checkpoint — Implicit ratios and centered copy

[Section8.7 follow-up](chapter-08-section-07-slopes-centered-followup.md):151corrected predicates passed;34expanded baseline mismatches andidentical151-observation replay retained,alongside original9-probe screen. Complete ratios/sampled quotients,finite-output/zero-sign andcallback-preflight policies documented;existing domains/input order/default/signed-step contracts preserved. Chapter8 scope52compiled/42scripts passed;52candidate blobs verified before/after. Fresh inventory594/381/595 is not a full run;V-130 remains latest full candidate Linux evidence. Thirty-five selected COV categories partial;none closed.

Next:Section8.8 remaining complete sampled-quotient/Richardson range andfinancial-helper contracts. Branch/conditioning/noise/resource,independent mathematical/editorial/platform/release/canonical acceptance remain open. Book1 tracked separately.


Next-item checkpoint:[7Section8.8 complete quotient/Richardson probes](chapter-08-section-08-complete-quotient-baseline.md) retain6initial mismatches/1control with actual callback traces. Complete output/denominator/extrapolation conventions remain proposed;source unchanged andno corrected pass claimed. Continue this substantive range item,then financial/suggested-step obligations;no COV closure.


## V-132 checkpoint — Complete sampled quotients/Richardson

[Section8.8 follow-up](chapter-08-section-08-complete-quotient-followup.md):179corrected predicates passed;18expanded baseline mismatches andidentical179-observation replay retained. Exact sampled denominators/numerators andcomplete unrounded Richardson composition documented;controls-first/strict positive step/symmetric gate/callback order andhalf-step timing preserved. Two initial legacy checker failures retained,affected Section8.8 policies reconciled,corrected scope53compiled/43scripts passed with53candidate blobs verified before/after. Fresh inventory595/382/596 is not a full run;V-130 remains latest full candidate Linux evidence pending refresh. Thirty-five selected COV categories partial;none closed.

Next substantive item:Section8.8 discounted-price/normalized-rate-sensitivity complete contracts andindependent suggested-step references. Conditioning/noise/resource,independent mathematical/editorial/platform/release/canonical acceptance remain open. Book1 tracked separately.


Next-item checkpoint:[7Section8.8 financial probes](chapter-08-section-08-financial-baseline.md) retain5initial mismatches/2controls against500/700digit complete price/normalized references. Source financial helpers unchanged;conventions require reconciliation before correction. Suggested-step/resource/independent obligations remain separate;no COV closure.


## V-133 checkpoint — Full pinned candidate Linux refresh

[V-133 full evidence](runtime-refresh-2026-11-08-r8.md) at `30fe802218e5ad9978031287330cd887ebbcf1dc`:595/595Python sources compiled,382/382check/test scripts passed,596/596required Python/fixture hashes verified before/after. Includes accumulated V-131/V-132 code/checker changes andlegacy predicate reconciliation. Exact runner/per-file results/digests/source manifest retained;earlier baseline/legacy failures remain separate. Thirty-five selected COV categories partial;none closed. One candidate Linux runtime only;independent mathematical/editorial/platform/release/canonical acceptance remains open.

Next substantive item:[7Section8.8 financial probes](chapter-08-section-08-financial-baseline.md),5initial mismatches/2controls;reconcile complete price/normalized-rate-sensitivity conventions,then independent suggested-step references. Conditioning/noise/resource scope stays open. Book1 tracked independently.


## V-134 checkpoint — Complete financial price and normalized ratios

[Section 8.8 financial follow-up](chapter-08-section-08-financial-followup.md):84/84 corrected predicates passed;45 passes/39 initial expanded mismatches and identical replay retained. Initial79-predicate and actual legacy failure records remain separate. Complete represented-input price and model-normalized sampled-ratio conventions are documented; positive base-price, step/grid, input priority, zero/sign and final-range gates remain explicit. Independent complete absolute-price references agree at1800/2300digits; shared Decimal backend limits are stated. Chapter8:54 compiled/44 scripts passed,54 hashes verified before/after. Fresh596/383/597 inventory is not a full runtime refresh;V-133 remains latest full595/382/596 evidence. Thirty-five selected COV categories remain partial;none closed.

Next substantive item:Section8.8 suggested-step independent numerical references and input/scale/represented-grid contract; broader noise/conditioning/resource and independent mathematical/editorial/platform/release/canonical acceptance remain open. Book1 progresses independently.


## V-135 checkpoint — Suggested-step independent roots and grid contract

[Suggested-step evidence](chapter-08-suggested-step-followup.md):77 predicates passed using exact epsilon and independent 100/160-digit Newton cube/fourth-root references, finite/distinct represented-grid and validation-priority/scale/range guards. No source helper changed. Four Python files compiled/two scripts passed/four hashes verified before-after. Initial observer epsilon and required-fixture inventory corrections are retained separately from source defects. Fresh597/384/598 inventory is not a full run;V-133 remains latest full595/382/596 candidate Linux evidence. Thirty-five selected COV categories remain partial;none closed. Next substantive item:COV-51 conditioning/noise limits for suggested steps and derivative estimates with independently known noisy/quantized callbacks. Broader resource and independent acceptance obligations remain open. Book1 progresses independently.


## V-136 checkpoint — Full pinned candidate Linux refresh

[V-136 full runtime](runtime-refresh-2026-11-14.md) at `3db1be648a9acba29d706e2dba0138540adacc7f`:597/597 Python files compiled,384/384 check/test scripts passed,598/598 required source/fixture blobs verified before and after execution. Includes V-134 financial source/checker and V-135 suggested-step evidence. Exact staging runner, source manifest, actual exit results and output digests retained; prior failures/replays/observer corrections remain separate. One candidate Linux runtime only;35 selected COV categories remain partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance remains pending.

Next substantive item:COV-51 conditioning/noise limits for suggested steps and derivative estimates with independently known noisy/quantized callbacks; broader resource guarantees remain open. Book1 has separate trackers.


## V-137 checkpoint — Noise arithmetic versus derivative accuracy

[Noise/quantization evidence](chapter-08-noise-followup.md):27 arithmetic/contract predicates passed;23 separate analytic-accuracy diagnostics retain10 nominal-tolerance exceedances,with identical replay. Exact binary quadratic noise/cancellation and nearest-even quantization models demonstrate why a valid suggested step is not an accuracy guarantee. No source helper changed. Four files compiled/two scripts passed/four hashes verified before-after. Fresh598/385/599 inventory is not a full run;V-136 remains latest full597/384/598 evidence. Thirty-five selected COV categories partial;none closed. Next:COV-51 noisy-step sweep/reporting diagnostics with known error trends and callback/input budgets;other helper-copy/conditioning/resource and independent acceptance obligations remain open. Book1 tracked independently.


## V-138 checkpoint — Bounded noisy-step sweep/report

[Preset sweep evidence](chapter-08-noisy-sweep-followup.md):75 predicates passed over34 steps/86 measured callbacks. Independent exact cubic/quartic truncation-plus-noise curves,finite-grid minima,callback counts/order and complete diagnostic rows agree on an actual replay. No numerical source helper changed;V-137 accuracy exceedances remain separate. Four files compiled/two scripts passed/four hashes verified before-after. Fresh599/386/600 inventory is not a full run;V-136 remains latest full597/384/598 evidence. Thirty-five COV categories partial;none closed. Next:Section8.9 comparator/project complete quotient,error/tolerance-report and callback/input-budget contracts from the existing coverage map;broader noise/conditioning/resource and independent acceptance remain open. Book1 tracked independently.


## V-139 checkpoint — Comparator complete quotients and exact gates

[Comparator evidence](chapter-08-comparator-followup.md):80 corrected predicates passed;expanded baseline retains73 passes/7 failures and identical replay,with initial77 records separate. Exact sampled quotients/unrounded Richardson and exact represented-report tolerance thresholds correct two range failures and five subnormal false-pass flags. Existing denominator/preflight and callback/error/zero-sign contracts retained. Three files compiled/two scripts passed/three hashes verified before-after;legacy checker passed unchanged. Fresh600/387/601 inventory is not a full run;V-136 remains latest full597/384/598 pending refresh. Thirty-five selected COV categories partial;none closed. Next:Section8.9 financial model-factory complete-range/domain and report serialization/input-resource contracts;broader numerical/platform/independent acceptance remains open. Book1 tracked independently.


## V-140 checkpoint — Full pinned candidate Linux refresh

[V-140 full runtime](runtime-refresh-2026-11-14-r2.md) at `c0afbc3ae3367b263bc0aacef202bb4a80495f50`:600/600 Python files compiled,387/387 check/test scripts passed,601/601 required source/fixture hashes verified before/after. Includes V-137/V-138 checkers and V-139 comparator source/report changes;earlier failures,replays and accuracy diagnostics retained separately. Exact source staging runner,per-file exits/output digests and full manifest saved. One candidate Linux runtime only;35 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance remains pending. Next:Section8.9 financial model-factory complete-range/domain and report serialization/input-resource contracts. Book1 tracked independently.


## V-141 checkpoint — Financial factory complete range/domain and report controls

[Factory evidence](chapter-08-factory-followup.md):130 corrected predicates passed;79 passes/51 initial numerical/input-contract mismatches and identical replay retained. Complete exponential/polynomial/rational model reporting,finite numeric input/domain and final error/sign conventions documented. Independent2000/2600-digit references,16-report JSON roundtrip and seven-call facade checks retained. Five files compiled/three scripts passed/five hashes verified before-after;legacy and V-139 report checks unchanged. Fresh601/388/602 inventory is not a full run;V-140 remains latest full600/387/601 pending refresh. Thirty-five selected COV categories partial;none closed. Next:Section8.9 step-ladder/report resource and late-input-failure contracts,then assessment alignment;broader numerical/platform/independent acceptance remains open. Book1 tracked independently.


## V-142 checkpoint — Full pinned candidate Linux refresh

[V-142 full runtime](runtime-refresh-2026-11-14-r3.md) at `a847812cb63d75354199723e5489cd84a579988d`:601/601 Python files compiled,388/388 check/test scripts passed,602/602 required source/fixture hashes verified before/after. Includes V-141 complete factory/input/report changes and checker;initial mismatches/replays remain separate. Exact staging runner,per-file exits/output digests and source manifest retained. One candidate Linux execution only;35 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance remains pending. Next:Section8.9 step-ladder/report resource and late-input-failure contracts,then assessment alignment. Book1 tracked independently.


## V-143 checkpoint — Ladder resource/report and late failures

[Ladder evidence](chapter-08-ladder-followup.md):25 predicates passed with actual initial pass and identical replay. Exact cubic full report rows,order/duplicates,empty/first-only cases,late invalid/callback/iterator errors and caller islice consumption bounds retained. Selected two-report fixture uses14 callbacks and1225 compact JSON bytes under a4096-byte QA budget;no source cap or rollback is claimed. No helper changed. Four files compiled/two scripts passed/four hashes verified before-after. Fresh602/389/603 inventory is not a full run;V-142 remains latest full601/388/602. Thirty-five selected COV categories partial;none closed. Next:Section8.10 assessment exact prompt/source/reference alignment from existing coverage map;broader branch/conditioning/resource and independent acceptance remain open. Book1 tracked independently.


## V-144 checkpoint — Assessment static alignment and markup repair

[Assessment checkpoint](chapter-08-assessment-checkpoint/README.md) records25 prompt/solution/independent-derivation/source-mapping reviews. Twenty-one supplemental JavaScript numeric checks and two Markdown-structure checks passed;the saved JS oracle replayed identically. Escaped lab command fences repaired. No Python implementation changed,and zero Python commands,compilations or tests ran because the execution environment became unavailable. Prepared Python resume runner is uncompiled/unexecuted. Specific exact-assessment input/proof gaps remain mapped. V-142 remains latest full601/388/602 evidence;current602/389/603 inventory is not fresh full execution. Thirty-five selected COV categories partial;none closed. Next:run the pinned Section8.10 exact-source baseline when runtime is restored,finish exact assessment acceptance,then helper-copy contracts. Independent mathematical/editorial/platform/release/canonical approval remains pending;Book1 progresses independently.


## V-145 checkpoint — Assessment runtime restored and exact-input mapping

[Assessment alignment](chapter-08-assessment-alignment-followup.md):prior saved baseline runner passed2 compiled/2 commands/11 predicates. Expanded alignment passes48 exact-source and8 separate supplemental predicates;7 files compiled,3 commands passed (assessment demo+2 checkers),7 hashes verified before-after. Exact polynomial,financial,finite-difference,three-cash-flow and protocol inputs executed across named existing APIs;symbolic/design/missing-API cases remain explicitly separate. No Book2 numerical source changed. Fresh603/390/604 inventory is not a full run;V-142 remains latest full601/388/602. V-144 static/blocker history preserved. Thirty-five selected COV categories partial;none closed. Next:Section8.10 copied helper complete-range/log-return/bond/centered-preflight contracts;broader platform/independent acceptance remains pending. Book1 tracked independently.


## V-146 checkpoint — Assessment rational/log helper contracts

[Rational/log evidence](chapter-08-assessment-rational-log-followup.md):65 corrected predicates passed;40 initial passes/25 failures and identical replay retained. Independent120/180-digit log and1600/2200-digit rational references cover near-unity,wide-range,subnormal,signed-zero and final-overflow reporting. Eight selected files compiled,four commands passed including three checker invocations,eight hashes verified before-after. Fresh604/391/605 inventory is not a full run;V-142 remains latest full601/388/602 pending refresh. Thirty-five selected COV categories partial;none closed. Next:Section8.10 PV/shock and centered-copy complete-range/preflight/report contracts;broader platform/independent acceptance pending. Book1 tracked independently.


## V-147 checkpoint — Full pinned candidate Linux refresh

[V-147 full runtime](runtime-refresh-2026-11-14-r4.md) at `489c46b92214906f22e642b199a8829909a64f00`:604/604 Python files compiled,391/391 check-test scripts passed,605/605 required Python/fixture hashes verified before-after. Includes ladder/alignment checkers and V-146 rational/log fixes;initial failures/replays remain separate. Exact staging runner,per-file outcomes/output digests and full manifest retained. One Linux runtime only;35 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section8.10 PV/shock and centered-copy complete-range/preflight/report contracts. Book1 tracked independently.


## V-148 checkpoint — Assessment complete PV/shock facade

[PV/shock evidence](chapter-08-assessment-pv-shock-followup.md):69 corrected predicates passed;40 initial passes/29 final baseline source mismatches and identical replay retained. Earlier signed-zero oracle corrections remain separate,not defect counts. Independent1300/1800-digit complete PV/derivative/Taylor/exponential-level difference references and explicit zero/input/report conventions checked. Assessment delegates to reviewed Section8.6 routines. Nine files compiled,five commands/four checker invocations passed,nine hashes verified before-after. Fresh605/392/606 inventory is not a full run;V-147 remains latest full604/391/605. Thirty-five selected COV categories partial,none closed. Next:Section8.10 centered-copy perturbation/preflight,callback and complete quotient/report contracts;then refresh full runtime after those changes. Independent/platform/release acceptance pending. Book1 tracked independently.


## V-149 checkpoint — Assessment centered-copy contracts

[Centered evidence](chapter-08-assessment-centered-followup.md):68 corrected predicates passed;53 initial passes/15 failed predicates and identical replay retained. Independent2200/2600-digit represented-sample sums/quotients,explicit zero-sign policy,finite-distinct preflight and callback order/error-consumption checked. Wrappers delegate to reviewed Section8.8 routines. Eleven files compiled,seven commands/six checker invocations passed,eleven hashes verified before-after;historical denominator checker reconciled to complete sampled-quotient policy,same five methods rerun. Fresh606/393/607 inventory is not full execution;full pinned refresh next. Thirty-five selected COV categories partial,none closed. Then:Section8.10 chapter-report serialization/fields/validation-order coverage against assessment mapping;conditioning/resource/platform/independent acceptance pending. Book1 tracked independently.


## V-150 checkpoint — Full pinned candidate Linux refresh

[V-150 full runtime](runtime-refresh-2026-11-14-r5.md) at `23d3517e5720e8e7ef541f420cf24412c19c5d8b`:606/606 Python files compiled,393/393 check-test scripts passed,607/607 required Python/fixture hashes verified before-after. Includes V-148 PV/shock and V-149 centered-copy source/checkers;initial392/393 full attempt and two historical denominator assertion failures retained separately alongside corrected full rerun. Initial numerical failures,replays and oracle/harness corrections remain distinct. Exact staging runner,per-file outputs/digests and full manifest retained. One candidate Linux runtime;35 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section8.10 chapter-report full field/serialization/validation-order coverage against existing assessment mapping. Book1 tracked independently.


## V-151 checkpoint — Complete fixed chapter report/interface

[Report evidence](chapter-08-chapter-report-followup.md):38 source/report/priority predicates pass with actual initial pass and identical observation replay;no Book2 implementation changed or defect claimed. Independent150/250-digit full report expectations cover15 numeric leaves,strict CLI/JSON,keys,mutation isolation and10 selected validation priorities. Selected compact payload510 bytes under a4096-byte QA-only budget. Twelve files compiled,eight top-level commands/seven checkers passed (plus one internal CLI call),twelve hashes verified before-after. Fresh607/394/608 inventory is not full execution;V-150 remains latest full606/393/607 and all607 existing required blobs unchanged. Thirty-five selected COV categories partial,none closed. Next:Chapter9 Section9.1 sensitivity helper numerical contracts and exact percent/percentage-point exercise mapping from existing coverage queue. Platform/independent/release acceptance pending. Book1 tracked independently.


## V-152 checkpoint — Section9.1 discounted sensitivity/shocks and units

[Discounted evidence](chapter-09-discounted-followup.md):73 corrected source predicates plus5 separate exact-unit controls pass;42 initial passes/31 failed source predicates and identical replay retained. Independent1800/2400-digit complete value/derivative/normalization/shock references,zero/report/input policies and exact E7/E10 source shock inputs checked. Three files compiled,three commands/two checkers passed,three hashes verified before-after. Fresh608/395/609 inventory is not full execution;full pinned refresh next. Three executed demand/portfolio probes remain OPEN for next scope. COV-54 newly selected:36 categories partial,none closed. Next after full refresh:Section9.1 demand/portfolio complete-range and normalization/report contracts. Broader platform/independent/release acceptance pending. Book1 tracked independently.


## V-153 checkpoint — Full pinned candidate Linux refresh

[V-153 full runtime](runtime-refresh-2026-11-14-r6.md) at `c0fd15b82b1122ee170bbe1b8709f2f05b8681e5`:608/608 Python files compiled,395/395 check-test scripts passed,609/609 required Python/fixture hashes verified before-after. Includes V-151 report checker and V-152 discounted helper/checker changes;31 initial numerical failures/replay,5 separate unit controls and3 OPEN demand/portfolio probes retain their scopes. Exact staging runner,per-file output/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.1 demand/portfolio complete-range and normalization/report contracts. Book1 tracked independently.


## V-154 checkpoint — Section9.1 demand/portfolio complete range

[Demand/portfolio evidence](chapter-09-demand-portfolio-followup.md):80 corrected predicates pass;46 initial passes/34 failed predicates and identical replay retained. Independent1800/2400-digit direct powers/products/quotients cover complete quantity/derivative,analytic normalization,signed-zero/final-report and input-order contracts. Three prior probes are RESOLVED only in explicit mapped scope;historical OPEN records preserved. Four files compiled,four commands/three checkers pass,four hashes verified before-after;discounted functions/checker unchanged. Fresh609/396/610 inventory is not full execution;full pinned refresh next. COV-54 and all36 selected categories remain partial,none closed. Next after refresh:Section9.2 elasticity near-zero/arc contracts. Broader resource/platform/independent/release acceptance pending. Book1 tracked independently.


## V-155 checkpoint — Full pinned candidate Linux refresh

[V-155 full runtime](runtime-refresh-2026-11-14-r7.md) at `e1be84b08b955bb785a86aa6a1fe6114adbc0cf3`:609/609 Python files compiled,396/396 check-test scripts passed,610/610 required Python/fixture hashes verified before-after. Includes V-154 demand/portfolio changes;34 initial failed predicates/replay and three scoped prior-probe resolutions retained separately. Three new Section9.2 resume probes remain OPEN,not passing script evidence. Exact staging runner,per-file output/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.2 elasticity product/midpoint/near-zero/final-report contracts,resuming saved probes. Book1 tracked independently.


## V-156 checkpoint — Section9.2 complete point/arc/rate contracts

[Elasticity evidence](chapter-09-rational-elasticity-followup.md):44 corrected predicates pass;31 initial passes/13 failed predicates and identical replay retained. Independent1800/2400-digit complete products/quotients,subnormal/signed-zero/reversal/final-range and original domain controls checked. Three saved probes resolved only in explicit mapped scope;historical OPEN records retained. Three files compiled,three commands/two checkers pass,three hashes verified before-after;existing checker unchanged. Fresh610/397/611 inventory is not full execution;full pinned refresh next. COV-54 and all36 selected categories partial,none closed. Next after refresh:Section9.2 constant/linear/income helper complete-range/near-zero contracts,then centered-elasticity preflight/report/callback contracts. Broader resource/platform/independent/release acceptance pending. Book1 tracked independently.


## V-157 checkpoint — Full pinned candidate Linux refresh

[V-157 full runtime](runtime-refresh-2026-11-14-r8.md) at `2f3595ce24acb024f48ce9682d357863be8826bd`:610/610 Python files compiled,397/397 check-test scripts passed,611/611 required Python/fixture hashes verified before-after. Includes V-156 point/arc/rate changes;13 initial failed predicates/replay and three scoped probe resolutions retained separately. Remaining-helper checkpoint has three new OPEN model numeric cases plus a separate executed callback/preflight design observation,not passing script evidence. Exact staging runner,per-file output/digests and full manifest retained. Fresh main preserved concurrent quant/workflow changes. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.2 constant/linear/income helper contracts,resuming saved probes;then centered-elasticity scope. Book1 tracked independently.


## V-158 checkpoint — Section9.2 constant/linear/income model contracts

[Model evidence](chapter-09-model-contract-followup.md):94 corrected predicates pass;55 initial passes/39 failed predicates and identical replay retained. Independent1800/2400-digit powers/linear references,analytic income identity and input/report controls checked. Three numerical resume cases resolved only in explicit mapped scope;centered callback/preflight observation remains OPEN. Six files compiled,five commands/four checkers pass,six hashes verified before-after;earlier checkers unchanged. Lab escaped fences/dependency contract repaired;separate QA-loader import failure retained and two diagnostic loaders rerun. Fresh611/398/612 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.2 centered preflight/complete sampled report/callback contracts. Broader resource/platform/independent/release acceptance pending. Book1 tracked independently.


## V-159 checkpoint — Full pinned candidate Linux refresh

[V-159 full runtime](runtime-refresh-2026-11-14-r9.md) at `2b64f1adaeae6e143e76d7f5570b5d50fecd3dba`:611/611 Python files compiled,398/398 check-test scripts passed,612/612 required Python/fixture hashes verified before-after. Includes V-158 model contracts;39 initial failed predicates/replay,94 corrected predicates and three scoped numerical-probe resolutions retained separately. QA-loader failure/reruns remain separate diagnostics. Centered callback/preflight observation remains OPEN. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.2 centered preflight/complete sampled report/callback contracts. Book1 tracked independently.


## V-160 checkpoint — Section9.2 centered sampled reporting/callback contracts

[Centered evidence](chapter-09-centered-contract-followup.md):48 corrected predicates pass;41 initial passes/seven failed predicates and identical replay retained. Independent1800/2400-digit sampled nominal2h references and actual preflight/callback consumption controls checked. Historical centered observation resolved only via later explicit disposition;original records unchanged. Seven files compiled,six commands/five checkers pass,seven hashes verified before-after;other functions/checkers unchanged. Fresh612/399/613 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.3 complete affine/discounted-change/error-report/callback contracts. Broader domain/smoothness/noise/resource/platform/independent acceptance pending. Book1 tracked independently.


### Section9.3 resume checkpoint — OPEN

[Runnable Taylor probes](chapter-09-taylor-resume-probes.txt),[initial observations](chapter-09-taylor-resume-initial.json):complete affine rescue returns−inf instead of independently derived−1e308;complete discounted value rescue raises OverflowError despite finite1800/2400-digit reference. A separate constant callback consumes nonfinite x+h;preflight/consumption contract remains OPEN DESIGN,not a wrong analytic derivative claim. These are diagnostic observations,not passing acceptance scripts or added formal predicates. Resume next without duplicating initial records.


## V-161 checkpoint — Full pinned candidate Linux refresh

[V-161 full runtime](runtime-refresh-2026-11-14-r10.md) at `ded1212c249a58c750f6218214754d86a77ac178`:612/612 Python files compiled,399/399 check-test scripts passed,613/613 required Python/fixture hashes verified before-after. Includes V-160 centered contracts;seven initial failed predicates/replay,48 corrected predicates and scoped prior-observation disposition retained separately. Historical original/prior records unchanged. Next Taylor checkpoint has two OPEN numerical mismatches and one separate callback/preflight design observation,not passing script evidence. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.3 complete affine/discounted-change/error-report/callback contracts. Book1 tracked independently.


## V-162 checkpoint — Section9.3 complete affine/generic report contracts

[Affine/report evidence](chapter-09-affine-report-followup.md):125 corrected predicates pass;86 initial passes/39 failed predicates and identical replay retained. First correction's one signed-zero failure/source and corrected rerun retained separately. Independent1800/2400-digit complete-affine/seven-field sample-report references plus actual preflight/callback consumption controls checked. Saved affine and preflight cases scoped resolved;discounted-value rescue remains OPEN. Three files compiled,three commands/two checkers pass,three hashes verified before-after;discounted/revenue/ladder functions/checker unchanged. Ten escaped manuscript backticks repaired. Fresh613/400/614 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.3 discounted value/shock/error-report contracts,then ladder/revenue. Broader financial/resources/platform/independent acceptance pending. Book1 tracked independently.


## V-163 checkpoint — Full pinned candidate Linux refresh

[V-163 full runtime](runtime-refresh-2026-11-14-r11.md) at `067c4205c8339341e1f76352f60fdf4fd2615b78`:613/613 Python files compiled,400/400 check-test scripts passed,614/614 required Python/fixture hashes verified before-after. Includes V-162 affine/report contracts;39 initial failed predicates/replay,one first-correction signed-zero failure/replay and125 corrected predicates retained separately. Historical records unchanged;two selected prior probes scoped resolved. Actual post-affine diagnostics retain discounted-value rescue OPEN,not passing script evidence. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.3 discounted value/shock/error-report contracts,then ladder/revenue. Book1 tracked independently.


## V-164 checkpoint — Section9.3 complete discounted value

[Value evidence](chapter-09-discount-value-followup.md):34 corrected predicates pass;26 initial passes/eight failed predicates and identical replay retained. Independent1800/2400-digit complete-value references and input/private-context controls checked. Saved finite-value rescue scoped resolved;historical records unchanged. Four files compiled,four commands/three checkers pass,four hashes verified before-after;only discount_value text changed,downstream shock baseline benefits but shock/error report scope remains open. Fresh614/401/615 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.3 discounted shock/error-report contracts,then ladder/revenue. Broader financial/resources/platform/independent acceptance pending. Book1 tracked independently.


### Section9.3 discounted-shock resume checkpoint — OPEN

[Initial exact-source observations](chapter-09-discount-shock-resume-initial.json),[actual identical replay](chapter-09-discount-shock-resume-replay.json),[runner](chapter-09-discount-shock-resume-probes.txt):finite exact-change rescue raises OverflowError;relative error for a tiny shock reports0 versus independent1e−308;validated zero shock produces nan linear_change versus exact0. Three diagnostic observations,not passing acceptance predicates. Standalone value fix does not settle shock/error reports. Resume next;preserve initial failures.


## V-165 checkpoint — Full pinned candidate Linux refresh

[V-165 full runtime](runtime-refresh-2026-11-15-r1.md) at `9a00097d0669af492c85f0468cd93c2bd447100c`:614/614 Python files compiled,401/401 check-test scripts passed,615/615 required Python/fixture hashes verified before-after. Includes V-164 standalone value contracts;eight initial failed predicates/replay and34 corrected predicates retained separately. Historical records unchanged;saved standalone value rescue scoped resolved. Next shock checkpoint retains three OPEN report observations,not passing script evidence. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.3 discounted shock/error reports,resuming saved cases,then ladder/revenue. Book1 tracked independently.


## V-166 checkpoint — Section9.3 complete discounted-shock/error reports

[Shock evidence](chapter-09-shock-report-followup.md):158 corrected predicates pass;106 initial passes/52 failed predicates and identical replay retained. Independent1800/2400-digit complete endpoint/change/error references,zero/underflow/relative/whole-report/input/private-context controls checked. Three saved failures scoped resolved with explicit signed-zero qualification;historical records unchanged. Five files compiled,five commands/four checkers pass,five hashes verified before-after;only shock function text changed,ladder behavior benefits transitively but full collection/revenue scope remains open. Fresh615/402/616 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.3 ladder collection/model/consumption and revenue contracts. Broader financial/resources/platform/independent acceptance pending. Book1 tracked independently.


### Section9.3 ladder/revenue resume checkpoint — OPEN

[Initial diagnostic observations](chapter-09-ladder-revenue-resume-initial.json),[actual identical replay](chapter-09-ladder-revenue-resume-replay.json),[runner](chapter-09-ladder-revenue-resume-probes.txt):empty ladder returns[] without validating invalid model inputs (OPEN DESIGN);revenue(max_float) returns nan while independent decimal-coefficient and represented-float-coefficient references both have a negative unrepresentable final value (OPEN NUMERICAL RANGE/report-policy review). These are two diagnostic observations,not passing acceptance predicates or resolved defects. Resume collection/model/consumption and revenue reporting contracts next.


## V-167 checkpoint — Full pinned candidate Linux refresh

[V-167 full runtime](runtime-refresh-2026-11-15-r2.md) at `a876a59f0aafb238d7becf081ba2d32b27049830`:615/615 Python files compiled,402/402 check-test scripts passed,616/616 required Python/fixture hashes verified before-after. Includes V-166 complete shock/error reports;52 initial failed predicates/replay and158 corrected predicates retained separately. Historical records unchanged;three selected saved probes scoped resolved with signed-zero qualification. Next ladder/revenue checkpoint retains two OPEN diagnostic observations,not passing acceptance predicates. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.3 ladder/revenue collection/model/consumption and numerical/report contracts. Book1 tracked independently.


## V-168 checkpoint — Section9.3 ladder/revenue prerequisite/model/report contracts

[Ladder/revenue evidence](chapter-09-ladder-revenue-followup.md):118 corrected predicates pass;92 initial passes/26 failed predicates and identical replay retained. Ten failures reflect newly declared ladder prerequisite/priority policy,six decimal-polynomial/range contract and ten sampled callback integration;not26 unique implementation defects. Independent1800/2400-digit exact-decimal polynomial and direct shock references,ordering/consumption/zero/range controls checked. Two saved design/range observations scoped settled;historical records unchanged. Six files compiled,six commands/five checkers pass,six hashes verified before-after;only ladder/revenue/derivative text changed. Fresh616/403/617 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.4 quadratic/discounted report/callback contracts. Broader financial/resources/platform/independent acceptance pending. Book1 tracked independently.


### Section9.4 resume checkpoint — OPEN

[Initial diagnostic observations](chapter-09-quadratic-resume-initial.json),[actual identical replay](chapter-09-quadratic-resume-replay.json),[runner](chapter-09-quadratic-resume-probes.txt):complete quadratic cancellation returns nan versus independent0;half-product underflow returns0 versus independent1e−323;single-flow exponential rescue raises OverflowError versus independent finite2.233994766161711. Boolean order is accepted as1 (separate OPEN DESIGN selector-policy observation). Three numerical cases and one design observation,not passing acceptance predicates. Resume next with exact references and full report/selector contracts;initial records retained.


## V-169 checkpoint — Full pinned candidate Linux refresh

[V-169 full runtime](runtime-refresh-2026-11-15-r3.md) at `328b5f7f235063ed058f2c57426dea829c2f5fa7`:616/616 Python files compiled,403/403 check-test scripts passed,617/617 required Python/fixture hashes verified before-after. Includes V-168 ladder/revenue contracts;26 initial policy/model/report predicate failures/replay and118 corrected predicates retained separately,not26 unique implementation bugs. Historical records unchanged;two saved design/range observations scoped settled. Next9.4 checkpoint retains three OPEN numerical cases and one separate selector-design observation,not passing acceptance predicates. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.4 complete quadratic/discounted report/callback contracts. Book1 tracked independently.


## V-170 checkpoint — Section9.4 complete quadratic/selector contracts

[Quadratic evidence](chapter-09-quadratic-contract-followup.md):56 corrected predicates pass;38 initial passes/18 failed predicates and identical replay retained. Twelve numeric/report failures include two exact-zero sign-policy alignments;six failures are strict selector-policy adoption,not18 unique preexisting math defects. Independent1800/2400-digit complete polynomial references,input/priority/range controls checked. Two saved numerical cases scoped resolved and strict selector design policy adopted;single-flow rescue remains OPEN,historical records unchanged. Three files compiled,three commands/two checkers pass,three hashes verified before-after;only taylor helper text changed. Eight escaped manuscript backticks repaired. Fresh617/404/618 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.4 complete single-flow reports,then portfolio/shock contracts. Broader financial/resources/platform/independent acceptance pending. Book1 tracked independently.


### Section9.4 single-flow resume checkpoint — OPEN

[Initial diagnostic observations](chapter-09-single-flow-resume-initial.json),[actual identical replay](chapter-09-single-flow-resume-replay.json),[runner](chapter-09-single-flow-resume-probes.txt):retained complete-value rescue raises OverflowError versus independent2.233994766161711;second derivative product underflows0 versus independent1e−308. Whole-report normalized-field range returns infinities where exact convexity exceeds float range (separate OPEN REPORT POLICY observation). Two numerical cases and one policy observation,not passing acceptance predicates. Resume complete value/first/second/normalized report contracts next;initial records retained.


## V-171 checkpoint — Full pinned candidate Linux refresh

[V-171 full runtime](runtime-refresh-2026-11-15-r4.md) at `f8aa4390a2cf5bd69b885a099d0da2ad6082216f`:617/617 Python files compiled,404/404 check-test scripts passed,618/618 required Python/fixture hashes verified before-after. Includes V-170 Taylor-change/selector contracts;18 initial numeric/policy predicate failures/replay and56 corrected predicates retained separately,not18 unique mathematical bugs. Historical records unchanged;two numerical cases scoped resolved and strict selector policy adopted. Next single-flow checkpoint retains two OPEN numerical cases and one separate range-policy observation,not passing acceptance predicates. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.4 complete single-flow reports,then portfolio/shock contracts. Book1 tracked independently.


## V-172 checkpoint — Section9.4 complete single-flow report contracts

[Single-flow evidence](chapter-09-single-report-followup.md):118 corrected predicates pass;89 corrected-oracle baseline passes/29 failed predicates and identical replay retained. Initial31-failure baseline/replay and two-failure first correction retain separate oracle zero-sign issue;initial checker/source and actual replay saved. Independent1800/2400-digit complete five-field references,input/context/positive-value/range controls checked;whole finite report policy explicit,not29 unique bugs. Two saved numerical cases scoped resolved and range policy adopted;historical records unchanged. Four files compiled,four commands/three checkers pass,four hashes verified before-after;only single-flow text plus two helpers changed. Fresh618/405/619 inventory is not full execution;full pinned refresh next. All36 selected COV categories partial,none closed. Next after refresh:Section9.4 portfolio aggregation/normalization and single/portfolio shock contracts. Broader financial/resources/platform/independent acceptance pending. Book1 tracked independently.


### Section9.4 portfolio/shock resume checkpoint — OPEN

[Initial diagnostic observations](chapter-09-portfolio-shock-resume-initial.json),[actual identical replay](chapter-09-portfolio-shock-resume-replay.json),[runner](chapter-09-portfolio-shock-resume-probes.txt):unused per-leg normalized-field overflow rejects an independently finite aggregate report;single-shock exact-change rescue raises OverflowError despite finite direct-endpoint expectation. A separate parent-shock eligibility question remains when the baseline report underflows (OPEN DESIGN). Two numerical/integration cases and one policy observation,not passing acceptance predicates. Resume complete aggregate/normalization and shock contracts next;initial records retained.


## V-173 checkpoint — Full pinned candidate Linux refresh

[V-173 full runtime](runtime-refresh-2026-11-15-r5.md) at `248b67271091d210fa62d3fb68cdbfb09a5c6793`:618/618 Python files compiled,405/405 check-test scripts passed,619/619 required Python/fixture hashes verified before-after. Includes V-172 single-flow reports;29 corrected-oracle baseline failures/replay and118 corrected predicates retained separately. Initial31-failure baseline and two-failure first correction/source/checker/replay preserve separate oracle zero-sign issue;historical records unchanged. Two numerical probes scoped resolved and finite whole-report policy adopted. Next portfolio/shock checkpoint retains two OPEN numerical/integration cases and one separate eligibility policy observation,not passing acceptance predicates. Exact staging runner,per-file outcomes/digests and full manifest retained. One candidate Linux runtime;36 selected COV categories partial,none closed. Independent mathematical/editorial/platform/release/canonical acceptance pending. Next:Section9.4 portfolio aggregation/normalization and single/portfolio shock complete contracts. Book1 tracked independently.


## V-174 checkpoint — Section9.4 complete aggregate reports

[Aggregate evidence](chapter-09-portfolio-report-followup.md):108 corrected predicates pass;98baseline passes/10failed predicates and identical actual replay retained. Five failed predicates concern one unused per-leg normalized overflow integration case;five concern explicit aggregate underflowed-leg eligibility policy,not10unique defects. Independent1800/2400-digit five-field references and domain/ownership/iterator/context controls;all final fields finite,positive aggregate value. Only aggregate function body changed. Five files compiled,fivecommands/fourchecker invocations pass;fresh619/406/620inventory is not full execution. All36selected COV categories partial,none closed. Next pinned full refresh,then9.4single/portfolio shock complete reports;finite shock-change overflow and underflowed-baseline eligibility remain OPEN. Historical records unchanged;broader resources/platform/independent/release acceptance pending. Book1 independently tracked.


### Section9.4 shock report resume checkpoint — OPEN

[Fresh observations](chapter-09-shock-report-resume-initial.json),[actual identical replay](chapter-09-shock-report-resume-replay.json),[runner](chapter-09-shock-report-resume-probes.txt),pinned to9ebd2355077d8c7e8b9348b8f44eb78f57017402:single finite exact-change rescue still overflows;aggregate report now passes the saved large-horizon schedule but its zero-shock wrapper rejects unused per-leg normalized fields. Underflowed single baseline eligibility remains a separate OPEN DESIGN observation. Two numerical/integration cases and one policy question,not passing acceptance predicates. Resume complete single/portfolio shock reports next;historical records unchanged.


## V-175 checkpoint — Full pinned candidate Linux refresh

[V-175 full runtime](runtime-refresh-2026-11-15-r6.md) at `9ebd2355077d8c7e8b9348b8f44eb78f57017402`:619/619Python compiled,406/406check-test scripts passed,620/620required source/fixture blobs verified before-after. IncludesV-174 aggregate scope;108corrected predicates and ten initial failures/replay retained separately (five numeric/integration,five explicit eligibility policy;nottenunique bugs). Exact staging runner,per-file results/output digests and full manifest retained. Two OPEN shock numerical/integration observations and one baseline-eligibility policy question remain;full runtime does not settle unasserted contracts. All36selected COVcategories partial,noneclosed. Next:9.4single/portfolio shock complete reports. Independent mathematical/editorial/model/platform/release/canonical acceptance pending;Book1 independent.


## V-176 checkpoint — Section9.4 complete single-flow shock reports

[Single shock evidence](chapter-09-single-shock-followup.md):131corrected predicates pass;118initial passes/13failed predicates and identical actual replay retained. Six failures arise from one rejected report/saved expm1 overflow;seven are complete error-field numerical/report-contract differences,not13unique bugs. Independent1800/2400-digit direct endpoint/Taylor/error references and domain/context checks;latent error semantics explicit. Existing eligible baseline prerequisite retained,so underflowed baseline remains a documented range/design limit,not a repaired case. Only single_shock body changed. Sixfiles/sixcommands/fivecheckers pass;fresh620/407/621inventory is not full execution. All36COVcategoriespartial,noneclosed. Next pinned refresh,then portfolio_shock complete contracts;unused per-leg normalized rejection remains OPEN. Other resource/platform/independent/release acceptance pending;Book1 separate.


### Section9.4 portfolio_shock resume — OPEN

[Fresh initial observations](chapter-09-portfolio-shock-resume-r7-initial.json),[actual identical replay](chapter-09-portfolio-shock-resume-r7-replay.json),[runner](chapter-09-portfolio-shock-resume-r7-probes.txt) pinb5808b7f52ce3ecec42e99a091e240bf29d5aa11. An eligible aggregate still fails zero-shock unused per-leg normalization;finite aggregate exactchange rescue still overflows expm1;an underflowed leg accepted by aggregate is rejected by child-report eligibility. Three diagnostic observations,not passing predicates or settled parent/child policy. Next complete portfolio exact/linear/quadratic/error reports,collection/priority and aggregate eligibility integration. Historical records unchanged.


## V-177 checkpoint — Full pinned candidate Linux refresh

[V-177 full runtime](runtime-refresh-2026-11-15-r7.md) at`b5808b7f52ce3ecec42e99a091e240bf29d5aa11`:620/620Python compiled,407/407check-test scripts passed,621/621required source/fixture blobs verified before-after. IncludesV-176 single-shock scope;131corrected predicates and13initial failed predicates/replay retained separately,not13unique bugs. Existing baseline eligibility retained;underflowed baseline remains range/design limit. Exact staging runner,per-file outcomes/outputdigests/fullmanifest saved. Three portfolio_shock diagnostic observations remainOPEN;passing existing scripts does not settle those contracts. All36selected COVcategories partial,noneclosed. Next:complete portfolio_shock reports/collection/aggregate integration. Independent mathematical/editorial/model/platform/release/canonical acceptance pending;Book1 independent.


## V-178 checkpoint — Section9.4 complete portfolio-shock reports

[Portfolio-shock evidence](chapter-09-portfolio-shock-followup.md):126corrected predicates pass;103initial passes/23failed predicates and identical actual replay retained. Eighteen fields from three saved rejected reports plusfive complete-error fields,not23unique bugs. Independent1800/2400-digit collective endpoint/Taylor/error and baseline references;aggregate eligibility retained,child gates removed consistently. Single_shock strict baseline limitation unchanged. Only portfolio_shock body changed;manuscript delegation/status statements reconciled. Sevenfiles/sevencommands/sixcheckers pass;fresh621/408/622inventory notfullruntime. All36COVcategoriespartial,noneclosed. Next pinned refresh,then9.5complete remainder/error/bound/utilization contracts and COV52independent nonvacuity. Historical records retained;resources/platform/model/independent/release acceptance open. Book1 separate.


### Section9.5 remainder/error resume — OPEN

[Initial diagnostics](chapter-09-remainder-resume-r8-initial.json),[actual identical replay](chapter-09-remainder-resume-r8-replay.json),[runner](chapter-09-remainder-resume-r8-probes.txt) atpin f57b86902032643b6772d3b8ad377e885f2dcf9e:complete finite remainder/bound/utilization expectation raises OverflowError,and second derivative underflows0 versus complete1e-308. Two diagnostic observations,not passing126portfolio predicates or full remainder acceptance. Next9.5 whole-report/prerequisite/bound/utilization contracts and COV52independent interval/nonvacuity checks. Historical records retained.


## V-179 checkpoint — Full pinned candidate Linux refresh

[V-179 full runtime](runtime-refresh-2026-11-15-r8.md) at`f57b86902032643b6772d3b8ad377e885f2dcf9e`:621/621Python compiled,408/408check-test scripts passed,622/622required source/fixture blobs verified before-after. IncludesV-178portfolio shocks;126corrected predicates and23initial failed predicates/actual replay retained separately,not23unique bugs. Three saved portfolio observations scoped resolved;single_shock strict baseline limitation unchanged. Two next9.5 numerical diagnostics remainOPEN;full runtime does not settle unasserted contracts. Exactrunner/per-file outcomes/digests/fullmanifest retained. All36selected COVcategoriespartial,noneclosed. Next9.5remainder/error/bound/utilization and COV52interval/nonvacuity contracts. Independent mathematical/editorial/model/platform/release/canonical acceptance pending;Book1 independent.


## V-180 checkpoint — Section9.5 complete financial remainder reports

[Remainder evidence](chapter-09-remainder-report-followup.md):207corrected source predicates plus13separate independent oracle-bound controls pass. Initial125source passes/82source failures and actual identical replay retained;13oracle controls alreadypass,not82unique bugs. Independent1800/2400-digit endpoints/interval-extrema/Taylor/error/bound/utilization references. Final-field policy explicit;unused internalmax gates removed,zero-reported-bound utilizationNone and positive rounded baseline retained. Only financialreport/helper/imports change;polynomial_example untouched. Threefiles/threecommands/twocheckers pass;fresh622/409/623inventory notfullruntime. COV52partially advanced;COV52newlyregistered;all37selected categories partial,noneclosed. Next pinned refresh,then9.5polynomial/remainder/bound and remaining manuscript/exercise contracts. Historical diagnostics retained;resource/platform/independent/release acceptance open;Book1 separate.


### Section9.5 polynomial resume — OPEN

[Initial polynomial diagnostics](chapter-09-polynomial-resume-r9-initial.json),[actual identical replay](chapter-09-polynomial-resume-r9-replay.json),[runner](chapter-09-polynomial-resume-r9-probes.txt) at835777284697e2a6ce3f7fdc27dcd7efa3666e4e. Finite hugeinputraisesOverflowError withunrepresentable finalpolynomialfields (OPEN whole-report/error policy). Tinyshock analyticremainder is nonzero while subtractingrounded exact/quadraticdisplayfields gives0 (explicitsemantics review,notnewdefect). Two diagnostics,notpassingfinancialreportpredicates orcompletedpolynomial/manuscript/exerciseacceptance. Nextpolynomialcompletecontracts andremaining9.5review;historicalrecordsunchanged.


## V-181 checkpoint — Full pinned candidate Linux refresh

[V-181 fullruntime](runtime-refresh-2026-11-15-r9.md) at`835777284697e2a6ce3f7fdc27dcd7efa3666e4e`:622/622Pythoncompiled,409/409check-testscripts passed,623/623requiredsource/fixture blobs verifiedbefore-after. IncludesV-180financialreports;207sourcepredicates+13separateoracleboundcontrols pass,82initialsourcefailures/actualreplay retained,not82unique bugs. COV52newlyregisteredpartial;37selectedcategoriespartial,noneclosed (pinnedruntime'searlier36categorylimits annotated separately). Two polynomialdiagnosticsremainOPEN;fullruntime doesnotsettle unassertedcontracts. Next9.5polynomial/remainder/bound andremainingmanuscript/exercise review. Independentmathematical/editorial/model/platform/release/canonical acceptance pending;Book1 independent.


## V-182 checkpoint — Section9.5 polynomial/manuscript/exercise scope

[Polynomial evidence](chapter-09-polynomial-contract-followup.md):117correctedsourcepredicates+3separatesupplementalarithmeticcontrols pass. Initial86pass/31failedsourcepredicatesandactualidenticalreplayretained:20whole-rangepolicyfields,1exactzero-policyfield,10complete-roundingfields,not31uniquebugs. Onlypolynomialbodychanged;financialtextunchanged. Fourfiles/fourcommands/threecheckerspass. Tenexercise/solutionrecords and80digitboundcalculationretained;runtimechecklistreconciled,independentreviewnotgranted. Fresh623/410/624inventorynotfullruntime. All37selectedCOVcategoriespartial,noneclosed. Nextpinnedrefresh,then9.6discounted-valuesensitivitycompletecontracts. Historicalrecordsretained;resource/platform/model/release/independentacceptanceopen. Book1separate.


### Section9.6 discounted-sensitivity resume — OPEN

[Initial9.6diagnostics](chapter-09-discounted-resume-r10-initial.json),[actualidenticalreplay](chapter-09-discounted-resume-r10-replay.json),[runner](chapter-09-discounted-resume-r10-probes.txt) atb5bfa28ea4991f2694e88933c43eccb0d44b87be. Secondderivativeunderflows0 versus1e-308;parallel/spotexactchangesraiseexpm1OverflowError versusfinite directendpoint reference. Three numericalobservations,notpassing117polynomialpredicates orcomplete9.6report/denominator/cash-derivative/spot/prerequisiteacceptance. Next9.6completecontracts;historicalrecordsretained.


## V-183 checkpoint — Full pinned candidate Linux refresh

[V-183fullruntime](runtime-refresh-2026-11-15-r10.md) at`b5bfa28ea4991f2694e88933c43eccb0d44b87be`:623/623Pythoncompiled,410/410check-testscripts passed,624/624requiredsource/fixtureblobs verifiedbefore-after. IncludesV-182polynomialscope;117sourcepredicates+3supplementalcontrols pass,31initialfailures/actualreplayretained withrange/zero-policy/numericalseparation,not31uniquebugs. Financialtextunchanged;regressioncheckerpassed.Tenexercisereviews/80digitboundretained. Three9.6numericaldiagnosticsremainOPEN;fullruntime doesnotsettle unassertedcontracts. Exactrunner/per-fileoutcomes/digests/fullmanifestretained. All37selectedCOVcategoriespartial,noneclosed. Next9.6discounted-valuesensitivitycompletecontracts. Independentmathematical/editorial/model/platform/release/canonicalacceptancepending;Book1independent.


## V-184 checkpoint — Section9.6 complete baseline sensitivity reports

[Baseline-sensitivityevidence](chapter-09-baseline-sensitivity-followup.md):141correctedsourcepredicatespass;110initialpass/31failed andactualidenticalreplayretained. Fourteenrange/exception-policyfields,17completenumeric/reportfields,not31uniquebugs. Independent1800/2400-digit scalar/normalized/per-cash/weightoracles;allreturnedfieldsfinite,totalpositivepolicyexplicit. Onlybaseline/helper/importschange;parallel/spottextunchangedandtheirnumerical/prerequisitegapsremainOPEN. Threefiles/threecommands/twocheckerspass;fresh624/411/625inventorynotfullruntime. All37selectedCOVcategoriespartial,noneclosed. Nextpinnedrefresh,thenparallel_shock completecontracts,then spotcurve/shock. Historicalrecordsretained;resource/platform/model/release/independentacceptanceopen;Book1separate.


### Section9.6 parallel/spot resume — OPEN

[Freshinitialobservations](chapter-09-parallel-resume-r11-initial.json),[actualidenticalreplay](chapter-09-parallel-resume-r11-replay.json),[runner](chapter-09-parallel-resume-r11-probes.txt) at70da93bc07c55a0c0b5eb1a48b7f80bb0614289c. Parallel/spotfiniteexactchangesstillraiseexpm1OverflowError (twoOPENnumericalcases). Parallelzero-shockwithunrepresentableunusedper-cashbaseline-derivativeisrejected (separateOPENparent-prerequisitepolicyquestion). Notpassing141baselinepredicatesorcompletedwrapperreview. Nextparallel_shockcompletefields/prerequisites,then spotcurve/shock;historicalrecordsretained.


## V-185 checkpoint — Full pinned candidate Linux refresh

[V-185fullruntime](runtime-refresh-2026-11-15-r11.md) at`70da93bc07c55a0c0b5eb1a48b7f80bb0614289c`:624/624Pythoncompiled,411/411check-testscripts passed,625/625requiredsource/fixtureblobsverifiedbefore-after. IncludesV-184baseline;141sourcepredicatespass,31initialfailures/actualreplayretained withrange/exception-policy/numericalseparation,not31uniquebugs. Parallel/spotfunctiontextunchanged;twonumericalcasesandoneparent-prerequisitepolicyquestionremainOPEN. Exactrunner/per-fileoutcomes/digests/fullmanifestretained. All37selectedCOVcategoriespartial,noneclosed.Nextparallel_shockcompletefields/prerequisites,then spotcurve/shock. Independentmathematical/editorial/model/platform/release/canonicalacceptancepending;Book1independent.


## V-186 checkpoint — Section 9.6 parallel-shock reports

[Parallel evidence](chapter-09-parallel-report-followup.md): 112 corrected source predicates pass. The initial 95 passes and 17 failures are retained with actual identical replay. Twelve failed fields came from two rejected reports; five concerned latent errors, not 17 unique defects. Independent references use 1,800 and 2,400 decimal digits. The full-baseline prerequisite remains a documented design/range restriction, including unused per-cash fields; it is not a numerical repair or independent policy approval. Only the parallel body changed. Four files compiled and four commands/three checker invocations passed. The fresh 625/412/626 inventory was separate from full execution. All 37 selected COV categories remain partial, none closed. Spot contracts, resources, platforms, model, release and independent acceptance remain open.


### Section 9.6 spot resume — OPEN

[Initial diagnostics](chapter-09-spot-resume-r12-initial.json), [actual identical replay](chapter-09-spot-resume-r12-replay.json) and [runner](chapter-09-spot-resume-r12-probes.txt) are pinned to `39ebd9690c5c5b3d946ffd6141b7165b0b8e9388`. Three numerical cases remain open: finite spot value/derivative exponential rescue, derivative loss after discount-factor underflow, and spot-shock `expm1` overflow. They are separate from the 112 passing parallel predicates. Next: spot-curve value, per-spot derivative, parallel-first and collection contracts, then spot-shock changes/errors/prerequisites. Historical records are unchanged.


## V-187 checkpoint — Full pinned candidate Linux refresh

[V-187 runtime](runtime-refresh-2026-11-15-r12.md) at `39ebd9690c5c5b3d946ffd6141b7165b0b8e9388`: 625/625 Python files compiled, 412/412 check/test scripts passed, and 626/626 required blobs matched before and after execution. Includes V-186's 112 passing parallel predicates; initial failures/replay and the retained baseline prerequisite remain separately documented. Three spot diagnostics remain open: a full script pass does not settle their unasserted contracts. Runner, manifest, per-file outcomes and output digests are retained. All 37 selected COV categories remain partial, none closed. Next: spot-curve contracts, then spot-shock reports. Independent mathematical/editorial/model/platform/release/canonical acceptance remains pending. Book 1 is tracked separately.


## V-188 checkpoint — Section 9.6 spot-curve complete report

[Spot-curve evidence](chapter-09-spot-curve-followup-r13.md): 73 corrected source predicates pass; 60 initial passes / 13 failed fields and actual identical replay retained. Five numerical fields and eight report-range/exception fields, not 13 unique defects. Independent 1800/2400-digit references cover complete value, individual spot derivatives, collective parallel-first, collection/input/context contracts. Only the spot-curve body changed; baseline/parallel/spot-shock text unchanged. Five files compiled and five commands/four checker invocations passed. Fresh inventory is 626 Python files / 413 scripts, not full execution; V-187 remains the latest full-book pass at its older pin. Next: spot-shock changes/errors/prerequisites, then full refresh for accumulated changes. Two spot-curve diagnostics resolved only in explicit scope; historical evidence retained. All 37 selected COV categories remain partial, none closed. Resource, supported-platform, model, release, canonical and independent acceptance remain open; Book 1 tracked separately.


## V-189 checkpoint — Section 9.6 spot-shock complete reports

[Spot-shock evidence](chapter-09-spot-shock-followup-r14.md): all 74 corrected predicates pass; 64 initial passes /10 failures and actual identical replay retained. Nine numerical fields plus one selected cross-API property, not ten unique defects. Independent 1800/2400-digit complete changes/latent-error oracles, inputs/priority/collection/context/range and retained spot-curve baseline eligibility. Only spot-shock body changed; other functions unchanged. Six files compiled and six commands/five checkers passed. Fresh 627/414/628 inventory is not full execution; accumulated pinned refresh next. Then Section 9.7 substantive contracts, with separately checkpointed diagnostics. All 37 selected COV categories remain partial, none closed. Resources, independent review, supported-platform/model/release/canonical acceptance remain open; Book 1 tracked separately.


## V-190 checkpoint — Full pinned candidate Linux refresh

[V-190 runtime](runtime-refresh-2026-11-15-r14.md) at `e0c17a68fc28195b95f4f6381166adcb405b8353`: 627/627 Python files compiled, 414/414 scripts passed, 628/628 required blobs verified before/after. Includes spot-curve and spot-shock corrections with 73 and 74 scoped predicates, retained initial failures/replays and explicit baseline eligibility. Three fresh Section 9.7 diagnostics remain OPEN; full execution does not settle unasserted contracts. Next: Section 9.7 payoff/cap-floor, one-sided/difference and scenario numerical/report/prerequisite contracts. All 37 selected COV categories remain partial, none closed. Independent mathematical/editorial/model/platform/release/canonical acceptance remains pending. Book 1 retains separate trackers.


## V-191 checkpoint — Section9.7 payoff/cap-floor contracts

[Payoff/cap-floor evidence](chapter-09-kinks-followup-r15.md):182 corrected predicates pass;174 initial passes /8 failed range-policy fields and identical replay retained. Exact rational payoffs/neighboring one-sided secants, type/domain/priority and selected properties. All8 initial failures enforce explicit finite-payment policy plus retained full-payment slope prerequisite, not8 numerical bugs. Only payment body changed; difference/scenario text unchanged. Three files compiled /three commands /two checkers pass with before/after hashes. Fresh628/415/629 pinned inventory is not full execution; V190 remains latest full pass at its older pin. Next: difference-report preflight/quotient/callback contracts, then scenarios; fresh diagnostics and zero-spot derivative-interpretation gap remain OPEN. COV51 selected follow-up;37 categories partial,none closed. Broad resource/model/platform/editorial/release/canonical/independent acceptance pending;Book1 separate.


## V-192 checkpoint — Section9.7 sampled difference reports

[Difference evidence](chapter-09-difference-followup-r16.md):111 corrected predicates pass;98 initial passes /13 failures and actual identical replay retained.3 numerical fields,6 output-range policy fields,4 finite-grid/no-callback policy checks,not13 unique defects. Independent1800/2400-digit sampled quotients; callback order,short-circuit,exception identity and nominal-h denominators explicit. Only difference body/Fraction import changed. Four files compiled /four commands /three checkers pass with before/after hashes. Three separate actual unequal-grid source controls pass; scenario diagnostics and physical spot0 derivative interpretation remain OPEN. Earlier huge-step zero-description corrected to NaN matching retained raw output; historical evidence intact. Fresh629/416/630 inventory not full execution; accumulated refresh next,then scenario contracts.37 COV categories partial,none closed;broader independent/model/platform/release/canonical acceptance pending;Book1 separate.


## V-193 checkpoint — Full pinned candidate Linux refresh

[V-193 runtime](runtime-refresh-2026-11-15-r16.md) at `89640b21f73500458a8f1ba47f89fd01a7289d70`:629/629 Python files compiled,416/416 scripts passed,630/630 required blobs verified before/after. Includes accumulated payoff/cap-floor182 and difference-report111 predicates with explicit policies and retained initial failures/replays;3 separate unequal-grid source controls are not part of111. Huge-step diagnostic interpretation corrected to NaN matching historical raw output. Fresh scenario numerical/range/prerequisite diagnostics and physical spot0 derivative interpretation remain OPEN; full execution does not settle unasserted contracts. Next: call-scenario complete reports,shifted-point/factor and input/range contracts.37 COV categories partial,none closed;independent mathematical/editorial/model/policy/platform/release/canonical acceptance pending;Book1 separate.


## V-194 checkpoint — Section 9.7 discounted call scenarios

[Scenario evidence](chapter-09-scenario-followup-r17.md):130 corrected predicates pass;110 initial passes /20 failures and actual identical replay retained. Two numerical fields, six whole-report range fields and twelve factor-range/exception fields, not twenty unique defects. Independent1800/2400-digit complete report references; rounded shifted spot and finite-factor prerequisite retained explicitly. Only scenario body/Decimal import changed. Spot-zero helper behavior clarified as formal extension, not physical-domain left derivative; independent model/interface approval remains open. Five files compiled /five commands /four checkers pass with before/after hashes. Fresh630/417/631 inventory is not full execution; V193 remains latest full pass at older pin. Next Section9.8 complete baseline/report/scenario/tolerance and collection/provenance contracts, with three fresh diagnostics checkpointed. All37 COV categories partial,none closed;broader independent/model/platform/release/canonical acceptance pending;Book1 separate.


## V-195 checkpoint — Section9.8 baseline and consumed shock metadata

[Baseline/metadata evidence](chapter-09-report-baseline-followup-r18.md):111 corrected predicates pass;89 initial passes /22 failures and identical replay retained.12 numerical fields,5 range-exception fields,5 iterator/provenance checks,not22 unique defects. Independent1800/2400-digit complete baseline/normalization references; spot numeric logic/scenario helper unchanged,metadata materialized once. Three files compiled /three commands /two checkers pass with before/after hashes. Fresh631/418/632 inventory not full execution; accumulated pinned refresh next. COV53 newly selected partial for consumed metadata;38 categories partial,none closed. Next complete9.8 scenario/helper/value/error/tolerance and full spot numerical/report contracts;three fresh diagnostics checkpointed. Broad resource/independent/model/platform/release/canonical acceptance pending;Book1 separate.


## V-196 checkpoint — Full pinned candidate Linux refresh

[V-196 runtime](runtime-refresh-2026-11-15-r18.md) at `aed197ca5c003269f68c85a87cff502fbb18fac6`:631/631 Python files compiled,418/418 scripts passed,632/632 required blobs verified before/after. Includes accumulated130 scenario and111 baseline/metadata predicates with retained initial failures/replays and explicit scope/policies. Legacy scenario/helper/value/error/tolerance and full spot numerical obligations remain OPEN;fresh diagnostics retained and full execution does not settle unasserted contracts. Current register38 partial categories,none closed; COV53 newly selected for consumed metadata,not a defect-count/completion claim. Next complete9.8 scenario/helper/wrapper contracts. Independent mathematical/editorial/model/policy/platform/release/canonical acceptance remains pending;Book1 separate.


## V-197 checkpoint — Section9.8 complete scenario-term helper

[Helper evidence](chapter-09-scenario-terms-followup-r19.md):137 corrected predicates pass;97 initial passes /40 failures and actual identical replay retained.29 numerical fields,9 direct-policy and2 collection checks,not40 unique defects. Independent1800/2400-digit collective changes/latent signed/absolute errors; equal-length nonnegative term/time and finite shock preconditions explicit,one traversal,empty allowed,no baseline valuation gate. Only helper body changed;facade/baseline text unchanged. Four files compiled /four commands /three checkers pass with before/after hashes. Fresh632/419/633 inventory not full execution;V196 remains latest full pass at older pin. Next wrapper endpoint/value/tolerance and full spot contracts;three fresh facade diagnostics remain OPEN.38 COV categories partial,none closed;broader independent/model/platform/release/canonical approval pending;Book1 separate.


## V-198 checkpoint — Section9.8 complete parallel facade rows

[Parallel-row evidence](chapter-09-parallel-rows-followup-r20.md):270 corrected predicates pass;248 initial passes/22 failures and actual identical replay retained. Six numerical,two flag and14 whole-report range/prerequisite fields,not22 unique defects. Independent1800/2400-digit original cash/rate latent complete row references;direct endpoint and vanished baseline-leg cases repaired. Full baseline eligibility,reported h conversion and reported-error tolerance policy explicit. Five files compiled/five commands/four checkers pass with before/after hashes. Fresh spot diagnostics/replay remain OPEN;next complete spot baseline/scenario/metadata and input/range contracts.38 COV categories partial,none closed;broader independent/model/platform/release/canonical acceptance pending;Book1 separate.

## V-199 checkpoint — Full pinned candidate Linux refresh

[V-199 runtime](runtime-refresh-2026-11-15-r20.md) at `0fb97b446e60fb02d2accb229e8104c02ded1cfd`:633/633 Python files compiled,420/420 scripts passed,634/634 required blobs verified before/after. Includes accumulated137 helper and270 parallel predicates with retained initial failures/replays and explicit policies. Full spot obligations remain OPEN with two fresh pinned diagnostics;full execution does not settle unasserted contracts.38 COV categories partial,none closed. Next complete9.8 spot numerical/report contracts. Independent mathematical/editorial/model/policy/platform/release/canonical acceptance remains pending;Book1 separate.


## V-200 checkpoint — Section9.8 complete spot facade reports

[Spot evidence](chapter-09-spot-followup-r21.md):147 corrected predicates pass;126 initial passes/21 failures and actual identical replay retained. Eight factor-range,eight rescued-endpoint and five lost-baseline-leg field observations,not21 unique defects. Independent1800/2400-digit original cash/rate/shock references;positive finite reported baseline and returned-field gates retained,no unused derivative gate. Metadata/ownership/iterator/schema properties explicit;parallel/helper text unchanged. Six files compiled/six commands/five checkers pass with before/after hashes. Fresh634/421/635 inventory is not full execution;V199 remains latest full pass at older pin. Section9.8 manuscript now links scoped policies/evidence,broader manuscript/exercise/provenance/policy obligations open. Next9.9 complete project baseline/range/normalization;fresh finite-five-field OverflowError diagnostic/replay checkpointed.38 COV categories partial,none closed;broader independent/model/platform/release/canonical acceptance pending;Book1 separate.


## V-201 checkpoint — Section9.9 complete project baseline

[Baseline evidence](chapter-09-project-baseline-followup-r22.md):101 corrected predicates pass;81 initial passes/20 failures and actual identical replay retained.14 numerical fields and six range-policy observations from one true-overflow case,not20 unique defects. Independent1800/2400-digit original-input complete value/first/second/normalized/terms references;latent normalization before final conversion,finite positive reported value/all finite fields required. Three files compiled/three commands/two checkers pass with before/after hashes. Scenario/project function text unchanged. Manuscript third-derivative architecture corrected separately. Fresh scenario/bound diagnostics and replay remain OPEN.38 COV categories partial,none closed;broader independent/model/platform/release/canonical acceptance pending;Book1 separate.

## V-202 checkpoint — Full pinned candidate Linux refresh

[V-202 runtime](runtime-refresh-2026-11-15-r22.md) at `a7ceb573b0c51a3442a1b6f468ea9a40bc84c6e4`:635/635 Python files compiled,422/422 scripts passed,636/636 required blobs verified before/after. Includes accumulated147 spot and101 project-baseline predicates with initial failures/replays and explicit policies. Full scenario/bounds/shifted-rate/report obligations remain OPEN;two fresh pinned diagnostics retained. Next complete9.9 scenario contracts.38 COV categories partial,none closed;independent mathematical/editorial/model/policy/platform/release/canonical acceptance pending;Book1 separate.


## V-203 checkpoint — Section9.9 complete project scenario rows

[Scenario evidence](chapter-09-project-scenario-followup-r23.md):269 corrected predicates pass;190 initial passes/79 failed field observations and actual identical replay retained. Nine direct numerical fields plus70 whole-row exception observations across five cases,not79 unique defects;kind counts69 numeric/10 flag fields. Independent1800/2400-digit original-input complete endpoint/change/error/bound references. Finite reported shifted-rate and full-baseline gates retained;latent R+H endpoint/interval and reported-error/bound allowance policy explicit. Four files compiled/four commands/three checkers pass with before/after hashes. Baseline and project-report text unchanged;manuscript architecture/policies clarified separately. Fresh636/423/637 inventory not full execution;V202 remains latest full pass at older pin. Next complete project_report facade/metadata/grid/priority/JSON/bound aggregation and Section9.9 assessment obligations,checkpointed.38 COV categories partial,none closed;broader independent/model/platform/release/canonical acceptance pending;Book1 separate.


## V-204 checkpoint — Section9.9 project report and assessment contracts

[Report evidence](chapter-09-project-report-followup-r24.md):290 predicates pass across four selected reports,with216 complete field expectations,48 metadata/schema/approval/limitation checks,12 rejections and14 collection/priority/JSON/ownership properties. Five files compiled/five commands/four checkers pass with before/after hashes. Initial/replay/scoped outcomes agree canonically;raw set repr order differs and comparison assertion/normalization record retained. No implementation defect invented. Twelve worked solutions/five extension designs reviewed separately;unimplemented extensions and provenance/resources/model/policy gaps remain open. Runbook Markdown restored and scoped runtime links added. Next9.10 cumulative assessment/exercise coverage.38 COV categories partial,none closed;Book1 separate.

## V-205 checkpoint — Full pinned candidate Linux refresh

[V-205 runtime](runtime-refresh-2026-11-15-r24.md) at `7c666413cafc3481dc155723b4ca4f8b426e42a3`:637/637 Python files compiled,424/424 scripts passed,638/638 required blobs verified before/after. Includes accumulated269 scenario and290 report predicates with scoped policies and preserved earlier failure/replay evidence. Report certification/independent-review flags stay false;full execution does not settle unasserted assessment/provenance/resources/model/platform/release contracts. Next9.10.38 COV categories partial,none closed;independent mathematical/editorial/model/policy/platform/release/canonical acceptance pending;Book1 separate.


## V-206 checkpoint — Cumulative assessment and printed answers

[Assessment evidence](chapter-09-assessment-followup-r25.md):132correctedpredicates/fivecompiledfiles/fourscopedcommands pass,including -OO rejection. Baseline131pass/oneassertion-modepolicyfailure andidenticalpinnedreplayretained;optimizedmodecannotreturnuncheckedpassedstatus. Nineprintedcomparisons pass afterthreeoriginalroundingfailures/replay;19separateactualsourcesingle-paymentfields pass.24answer/sixappliedtaskrecords distinguishprosefromexecution. Harnesspathfailureandliveworking-replayexclusionrecorded;source-attributedclaimsuseimmutableGitblobs/hashes. Fresh638/425/639inventorynotfullexecution;V205remainslatestfullpassatolderpin. Nextremaining9.10E1–8/E14–16/E22helper/oraclecoverageandbroaderlab/extension/provenance/resources/independentreview.38COVcategoriespartial,noneclosed;nochapter/bookcertification. Book1separate.


## V-207 checkpoint — Early-exercise helper alignment

[Scoped report](chapter-09-early-exercises-followup-r26.md) at `7ae2227b1f243fe8bb2af7e1f437168fe15ff213`: 34 predicates passed (29 direct-helper predicates and five explicit composed/model-reference comparisons); 11 pinned Python files compiled and 11 commands passed, including six checkers. Initial probe, pinned replay and scoped results agree. Exercises 1–8 have distinct analytical, direct-helper and caller-composition records; supplied derivatives are not automatic differentiation. Decimal cube-root/adjacent-float budget references do not create a native inverse-budget solver. No implementation defect found or numerical algorithm changed. Next: remaining 9.10 Exercises 14–16/22 and broader lab/extension/provenance/resources/independent review. COV-52/54 remain partial; 38 selected categories partial, none closed.

## V-208 checkpoint — Full pinned Linux refresh

[Full runtime](runtime-refresh-2026-11-16-r26.md): 639/639 Python files compiled, 426/426 scripts passed and 640/640 required blobs verified before/after at `7ae2227b1f243fe8bb2af7e1f437168fe15ff213`. Includes V-206 assertion-mode guard and V-207 checker; preserves historical failures and reruns. Candidate Linux execution is not independent review, supported-platform validation, release acceptance or canonical approval. Next: 9.10 Exercises 14–16/22. Neither book is declared complete; Book 1 remains separately tracked.


## V-209 checkpoint — Cash-flow exercise/source alignment

[Scoped evidence](chapter-09-cashflow-exercises-followup-r27.md): Exercises14–16/22 have four separate alignment/derivation records;64 predicates pass (47 direct numerical fields,4 direct rejections,10 caller compositions,3 supplemental controls). Seven files compiled/seven scoped commands/six checkers passed; probe/replay/scoped outcomes identical and hashes verified. Exact rational exponential-series oracle independent of source Decimal.exp. E15 algebraic proof distinct from sampled rounded-output comparisons; E22 independent spot rates distinct from market key rates. Six existing Python sources/manuscript at `ed7b907787e6851be71a31463b1818632ca415eb`, new checker separately blob-pinned. No numerical source defect or algorithm change. Fresh640/427/641 inventory is not full execution; V208 remains latest full639/426/640 at prior pin. Next:E25 six-task prompt/export/bound alignment, reusing matching V203/V204/V206 evidence, then broader lab/extension/provenance/resources/model/independent acceptance.38 selected COV categories partial,none closed;Book1 separate.


## V-210 checkpoint — Applied-project six-task alignment

[Evidence](chapter-09-applied-alignment-followup-r28.md):six Exercise25 task records;119predicates pass(89direct numerical,14bound flags,4metadata,6cross-module projections,3actual rejections,2caller exports,1supplemental counterexample). Six files compiled/six scoped commands/three checkers pass;probe/replay/scoped results and actual finite JSON exports agree exactly,hashes verified. Independent Fraction exponential-series references cover exact seven-shock grid;native project fullbaseline distinguished from assessment summary. Caller export and analytical non-universal-improvement example not native features. PriorV204 unchanged source/checker identities verified and historical290predicates reused at originalscope,not recounted. Fresh641/428/642inventory notfullruntime;V208older-pin639/426/640remains latestfull. Next:Chapter9lab/extension audit starting9.1lab/source/check/evidence crosswalk;broaderprovenance/resources/model/platform/release/independent/canonical acceptanceopen.38selectedCOVcategoriespartial,noneclosed;Book1separate.


## V-211 checkpoint — Section9.1 lab/source crosswalk

[Evidence](chapter-09-lab-01-followup-r29.md):two pinned baseline20pass/twofailure probes retain misrounded derivative and escaped-command markup. Corrected22predicates pass identically inprobe/replay/scope;threefilescompiled/fourcommands pass,hashes verified.12CLI numerical fields/fourschemas/threeprintedanswers/onestaticmarkup/twosupplementalunits separated. Defaultchecker18CLI/unit predicates explicitly excludes manuscriptchecks. Numerical helper sources unchanged;printed derivative fixedto-40936.537654 andeightbackticks repaired. Sixlabunits/tenexercise records distinguish directCLI,analyticalproofs andcallerunitwork;no demand/portfolio finite-shock API implied. Next9.2lab/source/acceptancecrosswalk;broaderchapterlab/extension/provenance/resources/model/platform/independentacceptanceopen.38COVcategoriespartial,noneclosed;Book1separate.


## V-212 checkpoint — Full pinned candidate Linux refresh

[Fullruntime](runtime-refresh-2026-11-16-r29.md) at `2ee81822af67357087e2af6193348f2b3c5dbdf8`:642/642Pythonfilescompiled,429/429scripts passed,643/643requiredblobhashesverifiedbefore/after. IncludesV209/V210/V211checkeradditions sinceV208. V211default18CLI/unitchecks differfrom22manuscript-scopedchecks;priorfailures/replaysremainretained. Finalmanuscriptclarification changesnoPython/fixtureblobs;643identitiesverified. Next9.2lab/exercise/acceptancecrosswalk;broaderlab/extension/provenance/resource/model/platform/release/independent/canonicalacceptanceopen.38selectedCOVcategoriespartial,noneclosed;Book1separate.


## V-213 checkpoint — Section9.2 lab/exercise crosswalk

[Evidence](chapter-09-lab-02-followup-r30.md):41predicates pass twice;threecompiledfiles/threecommands perrun,hashesverified. SixCLIlabels/16numericfields,Exercise3 exponent−2sourcecase,fourstepcallercenteredstudy andsource/revenueidentitychecks keptdistinct. Sixlabunits/tenexercise dispositions are reviewunits,notnewtestcounts. Actual roundedcallbackratios andideal third-derivative bound withseparate samplingallowance recorded;no universalstepselector/optimizer/differentiatorclaim. No sourcecode changes ordefectinvented. All643requiredPython/fixturehashesmatchV212;latest fullrun642/429/643atitsrecordedpin,notnewexecution. Next9.3Taylorlab/exercise/acceptancecrosswalk;broaderchapterlab/extension/provenance/resource/model/platform/release/independent/canonicalacceptanceopen.38selectedCOVcategoriespartial,noneclosed;Book1separate.


## V-214 checkpoint — Section9.3 Taylorlab/exercise crosswalk

[Evidence](chapter-09-lab-03-followup-r31.md):103predicatespass twice;twoexactPythonfilescompiled/threecommandsperrun,hashesverified.53CLI numericalfields/nineschemas,32callerhalvingfields/fourschemas,threeratiocomparisons/twoexercisefields separated. Genericroundedcallbackgrid/valuesdistinctfromnominalmathanswers andanalyticdiscountoutputs. Prescribedgridnotuniformhalving;separatecallerhalvingratios3.967011/3.983420/3.991688arenotforcedequal4. Sixlabunits/tenexercise dispositions are reviewunits,notnewtesttotals. No Pythonchange/defectinvented;all643requiredhashesmatchV212642/429/643atitsoriginalpin. Next9.4second-orderTaylorcrosswalk;broaderlab/extension/provenance/resources/model/platform/release/independent/canonicalacceptanceopen.38COVcategoriespartial,noneclosed;Book1separate.


## V-215 checkpoint — Section9.4 quadratic Taylor lab/answer alignment

[Evidence](chapter-09-lab-04-followup-r32.md):82passes/two printed-rounding failures reproduced;corrected84predicates pass twice.52CLI numericalfields/11schemas/12selectedproperties/two nativeTaylorchanges/twocallerlevels/fiveprintchecks distinct. Two exactPythonfiles compiled/threecommandsperrun,hashes verified. Quadratic display−40.834197→−40.834196 andexact−40.834366→−40.834367;no Python implementation change. Initial harness guessed-path failure retained separately,not a source defect. Sixlabunits/tenexercise dispositions are reviewunits;selectedaccuracy doesnot imply universal/modelacceptance. All643requiredhashesmatchV212642/429/643;no newfullrun. Next9.5remainder/boundlabcrosswalk;38COVcategoriespartial,noneclosed;broaderlab/extension/provenance/resources/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-216 checkpoint — Section9.5 bound-checker nonvacuity andlabcrosswalk

[Evidence](chapter-09-lab-05-followup-r33.md):62pass/4failbaseline/replay retained;66correctedpredicates pass twice,fourPythonfilescompiled/fivecommandsperrun. Threezero/negativeboundmutants nowrejected;validzeroerror/boundaccepted. Reference tolerance now1e-12*max(error,bound),withfinite/nonnegativeguards;financialsourceunchanged. Tenrunbookbackticksrepaired;twoexistingprintedboundsagree. Sixlabunits/tenexercise dispositions separatemathematicalpremises,sourceoutputs andcheckermutations. Retained207source+13oracle and117source+3exercise checkerresults separate,notnewunique totals. Freshcounts642/429/643unchanged;onecheckerblobdiffersfromV212,642/643identical;latestfullremainsoldpin,currentfour-file scope passes. Next9.6labcrosswalk;COV52/all38selectedcategoriespartial,noneclosed;broaderacceptanceopen.Book1separate.


## V-217 checkpoint — Section9.6 discounted-value lab/answer crosswalk

[Evidence](chapter-09-lab-06-followup-r34.md):54passes/3failuresbaseline/replay retained;57correctedpredicates pass twice,twoPythonfilescompiled/threecommandsperrun.35CLInumericfields/12schemas/threeExercise7sourcefields/sixprintchecks/onemarkupcheck distinct. Printedfirst−40936.537655→−40936.537654,second204682.688274→204682.688269;eightbackticks/status/checkboxreconciled. Completeparallel/spot/cash-derivativefieldschecked;new8000/D4/25bpfixturegives−80. Sixlabunits/twelveexercise dispositions,notnewtesttotals. NoPythonchange;counts642/429/643unchanged,onepriorV216checkerblobdiffersfromV212fullpin. Next9.7kinkslabcrosswalk;38COVcategoriespartial,noneclosed;broaderacceptanceopen.Book1separate.


## V-218 checkpoint — Section9.7 kink lab/exercise crosswalk

[Evidence](chapter-09-lab-07-followup-r35.md):63pass/oneescaped-markupfailure reproduced;corrected64predicates pass twice,twoexactPythonfilescompiled/threecommandsperrun. CompleteCLI24leaves/sevenschemas;caller9-point/stepcases27quotientfields,two cross-kinktraps,threepayoffidentityvalues/onemarkupcheck. Eightbackticks/status/checkboxrepaired;operationalthreshold/distance fields explicitlycallerwork. Sixlabunits/twelveexercisedispositions separateproofs,sourceoutputs andcallerstepstudy. NoPythonchange;fresh642/429/643inventory,642/643V212requiredhashesidentical,onlypriorV216check9.05differs. LatestfullV212retainsolderpin;broaderphysicaldomain/resources/model/platform/release/independent/canonicalacceptanceopen. Next9.8sensitivity-reportlabcrosswalk.38selectedCOVcategoriespartial,noneclosed;Book1separate.


## V-219 checkpoint — Section9.8 partial static lab/exercise crosswalk

[Partial evidence](chapter-09-lab-08-partial-r36.md):seven supplemental exact integer-scaled exercise/moment checks pass twice;tenescapedbackticks repaired withstaticfailure/correctedpredicate retained. Sixlabunits/twelveexercisealignment dispositions distinguishmathematicalreference,callercomposition andnativefields. No Python/source/checker/compile executed:executionenvironment unavailable. Preparedpositive-flowmomentfixture andsource runner remainunexecuted;complete defaultCLI/schema/tolerance/nonparallel alignment pending. Pythonunchanged;fresh642/429/643treeinventory,642/643V212requiredhashesmatch,onlyearlierV216check9.05differs. LatestfullV212remainsolderpin. Nextremains9.8runtime/labcrosswalkcompletion,then9.9;38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-220 checkpoint — Section9.8 complete independent CLI oracle, runtime pending

[New evidence](chapter-09-lab-08-oracle-checkpoint-r37.md):174supplementaloraclechecks pass twice;complete defaultCLI andNone/zero/.05/.25currency-tolerance fixtures prepared.151cross-precisionleaves/19independentdiagnostics/fourcontrols distinguished. Initial143pass/27failure observerconversionreceipt/source retained;singledecimal-stringconversionfixesdouble-rounding,not aPythondefect. FullCLI/schema/tolerance runner explicitlyunexecuted;Python/source/checker/compile stillblockedbyunavailableexecutor. PriorExercise6/7sourcefixture alsopending. Fresh642/429/643inventory,642/643V212requiredhashesmatch,onlypriorV216check9.05differs;noPythonchange/newfullruntime. Nextremains9.8nativereplay/complete labcrosswalk,then9.9.38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-221 checkpoint — Section9.8 independent rational enclosure audit

[New evidence](chapter-09-lab-08-rational-checkpoint-r38.md):104checks pass twice:103numericCLIreferencefields enclosed byexactrational24/25-termalternatingexponentialbounds andstrictIEEE754midpointcells,plusonewrong-signoraclecontrolrejected. Thisstrengthensreferenceexpectationsbeyondpriorprecisionagreement;notPython/sourceexecution. Uncompleted100-termresourceattempt andrepresented-inputdomainpreflighttransition recordedasobserverlimits,notsourcedefects. PreparedCLI/tolerance andExercise6/7native runners remainunexecuted. Fresh642/429/643inventory,642/643V212hashesmatch,onlyearlierV216check9.05differs;Pythonunchanged/nofullruntime. Nextremains9.8nativereplay/labcompletion,then9.9.38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-222 checkpoint — Section9.8 native CLI/lab runtime complete at scoped level

[Evidence](lab-08-runtime-2026-11-21/README.md):executorrestored;695recordedCLI/tolerancepredicates(637leaves/58schemas)pass twicewithidenticalrows;separate nativeExercise6/7fixture/zeroshock/expm1referencepasses. Sixcommandrecords/twouniquecompiledPythonfilesperrun,allpass;olderpreparedpinsmatchcurrent468fcff1source. Priorindependentoracles/rationalbounds/observerfailures preservedatoriginalscope;nofinancialPythonchange/newdefect. Fresh642/429/643inventory,642/643V212requiredhashesmatch,onlypriorV216check9.05differs;latestfullretainsolderpin,nocurrentfullrunclaimed. Sixlabunits/twelveexercisedispositionsremainseparatefromtests. Next9.9project-lab/extension/sourceacceptancecrosswalk.38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-223 checkpoint — Section9.9 project lab/export/acceptance crosswalk

[Evidence](lab-09-review-2026-11-21/README.md):296pass/oneacceptance-methodwordingfailure reproduced;corrected297predicatespass twice.167completeCLIchecks/129callerCSVchecks/onemanuscriptcontract;twoexactPythonfilescompiled/threecommandsperrun. Independent120-term/140-digitseries referencesderiveallnine rows/bounds;not sourceDecimal.exp. Literal math.expm1 requirementnowdescribesactualcompletehighprecisionendpointmethod;financialPythonunchanged. Twelveacceptance/twelveexercise/fiveextensiondispositionsdistinctfrompredicates;CSV/externalharness arecallerimplementations,otherextensionsnotnative. Nativecertification/reviewflagsstayfalse. Fresh642/429/643inventory,642/643V212hashesmatch,onlyearlierV216check9.05differs;nonewfullruntime. Next9.10cumulativelab/extension/acceptancecrosswalk.38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-224 checkpoint — Section9.10 cumulative lab and Chapter9 runtime

[Evidence](lab-10-review-2026-11-21/README.md):all56Chapter9Pythonfilescompiled/verified,46checkersand10CLIlabsexecuted;57firstcommandrecordsallpass. Assessmentreplayhasthreecommands,notasecondfullchapterrun;114independentassessmentpredicates(105leaves/9schemas)passbothwithidenticalrows. Completeindependent120-termseries referencesandfalsecertification/reviewflagsretained. Narrowten-CLI-labexecutionchecklistgatenowchecked;24exercise/sixappliedtask/optionalextensionlimitsremainseparate,independent/canonicalgatesopen. Fresh642/429/643full-bookinventory,642/643V212hashesmatch;onlyearlierV216check9.05differsandpassesincurrentchapterscope. NofinancialPythonchange/newdefect/newfull-bookrun. Next10.1accumulation/Riemann-sumslab/sourcecrosswalk.38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-225 checkpoint — Section10.1 Riemann lab/numerical contracts

[Evidence](lab-01-review-ch10-2026-11-21/README.md):105pass/sixbaselinefailuresreproduced;corrected111predicatespass twice. Stablefinitegridconstruction,completeFractionproducts/sum,guardedtotal/errorreports;overflowing-productcancellationexplicitselectedsupportextension. Nativecheckerstrengthened;21Chapter10filescompiled/verified,11checkers/10CLIlabspass(22firstcommands);scopedreplaythreecommands. Eightbackticks/status/runtimecheckboxreconciled;14exercise/sixlabdispositionsnotnewtests. Candidateexactblobsrecorded;base51991b60doesnotitselfcontainfixes. Fresh642/429/643candidateinventory,640/643V212hashesmatch;earliercheck9.05andnewsource/checker10.01differ. NextatomicpublicationthenfullpinnedBook2runtimerefresh,before10.2labcrosswalk.38selectedCOVcategoriespartial,noneclosed;broaderresource/provenance/model/platform/release/independent/canonicalacceptanceopen.Book1separate.


## V-226 checkpoint — Full pinned Book2 runtime refresh

[Full evidence](full-runtime-2026-11-21/README.md) atad0f11b8eb295b0c062256a47d869044b874aa77:642/642Pythonfilescompile,429/429check/testscriptspass,643/643requiredsource/fixturehashesverifiedbefore/after. Includesearliercheck9.05andV225source/checker10.01changes;retainsallbaselinefailures/scopedreruns. Actualstdout/stderr/timings/exitstatusandmanifestretained. OnecandidateLinuxruntime,notindependentreview/supported-platform/release/canonicalapproval. Next10.2definite/indefinite-integralslab/sourcecrosswalk.38selectedCOVcategoriespartial,noneclosed;broadernumerical/resource/provenance/model/platform/release/independent/canonicalgatesopen.Book1separate,next18.12.


## V-227 checkpoint — Section10.2 polynomial contracts/partial lab

[Evidence](ch10-polynomial-2026-11-21/README.md): 23 passes/ten baseline failures reproduced; 33 corrected predicates pass twice. Complete Fraction polynomial terms/constants/endpoint differences, one-pass coefficients and final-overflow guards are checked; selected finite-range extensions are explicit. The strengthened native checker and all 21 Chapter 10 files pass the supporting run (22 first commands); replay has three commands. Ten backticks and the scoped runtime status are repaired. Candidate blob identities are recorded; base 4e4dba9e does not contain the fixes. Inventory remains 642/429/643, with 641/643 V226 blobs matching and only the 10.2 source/checker differing. Next remains 10.2 exponential/midpoint range, callback and reporting contracts; refresh the full runtime after that coherent batch, before 10.3. No Section 10.2 completion is claimed. All 38 selected COV categories remain partial, none closed; broader acceptance remains open. Book 1 is separate.


## V-228 checkpoint — Section10.2 midpoint contracts/partial lab

[Evidence](ch10-midpoint-2026-11-21/README.md): 16 passes/six baseline failed predicates reproduced; corrected 22 midpoint predicates pass twice with identical rows. Exact endpoint grid preflight and complete product/sum reporting handle selected wide/cancellation cases, reject unrepresentable interior grids before callbacks and normalize true final overflow. Range extensions/grid policy are explicit; the original subnormal-grid observer is retained. Earlier 33 polynomial/ordinary checks and all 21 Chapter10 files pass support (eleven checkers/ten CLIs). Only the same 10.2 source/checker differ from V226; fresh inventory is 642/429/643, 641/643 blobs match. Next remains 10.2 exponential complete-expression/range/zero-width/cancellation/reporting contracts, then full-runtime refresh before 10.3. No section/book completion or independent acceptance is claimed. All 38 selected COV categories remain partial, none closed. Book1 separate.


## V-229 checkpoint — Section10.2 exponential complete-expression contracts

[Evidence](ch10-exponential-2026-11-21/README.md): twelve passes/ten baseline failed predicates reproduced; corrected22 predicates pass twice against independent800-digit halving/Taylor/squaring references. Zero-scale/width, exact constant differences, anchored scaled exponential reporting and conservative bound-derived range guards address selected contracts. True overflow→ValueError, underflow0 explicit; not universal correct-rounding/resource approval. An initially wrong native-checker constant and corrected rerun are retained separately. Earlier33 polynomial and22 midpoint predicates plus all21 Chapter10 files/11checkers/10CLIs pass. Next: atomic publication then full pinned runtime refresh before10.3. All38 selected COV categories remain partial, none closed; broader acceptance stays open. Book1 separate.


## V-230 checkpoint — Full pinned Book2 runtime refresh

[Evidence](full-runtime-exponential-2026-11-21/README.md) at `278fe361a26394ce4d2c5d1e1955d804994e150a`: 642/642 Python files compile, 429/429 check/test scripts pass, 643/643 required source/fixture blobs verify before/after. Includes accumulated10.2 polynomial/midpoint/exponential source/checker corrections; baseline failures, extensions and observer corrections retain scope. Actual outputs/status/timings and exact manifest retained. Next10.3 fundamental-theorem lab/source crosswalk; scoped10.2 runtime progression gate met, no book/independent acceptance claimed. All38 selected COV categories partial, none closed; broader numerical/resource/provenance/model/platform/release/independent/canonical gates remain open. Book1 separate,next18.15.


## V-231 checkpoint — Section10.3 polynomial contracts/partial lab

[Evidence](ch10-ftc-polynomial-2026-11-21/README.md):19 passes/eight baseline failed predicates reproduced; corrected27 predicates pass twice. Exact represented-input polynomial products/powers/endpoint differences, zero-coefficient/width handling and final-overflow guards address selected scope; finite-result extensions/resource limits explicit. Nine native regressions plus all21 Chapter10 files/eleven checkers/ten CLIs pass; earlier33 support predicates pass. Eight escaped backticks/status repaired. Six lab-review units/fourteen exercise dispositions remain separate. Next remains10.3 balance/endpoint/rolling composition and centered-difference contracts, then full refresh before10.4. Fresh642/429/643 inventory,641/643 V230 blobs match; only10.3 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories remain partial, none closed; broader acceptance stays open. Book1 separate.


## V-232 checkpoint — Section10.3 balance/endpoint/rolling composition

[Evidence](ch10-ftc-composition-2026-11-21/README.md):twelve passes/twelve baseline failed predicates reproduced; corrected24 predicates pass twice. Complete exact balance/endpoint expressions, one-pass coefficients and exact rolling windows fix selected reporting/iterator/rounding contracts; finite-result range extensions explicit. Eleven native regressions, prior27 polynomial/33 chapter-support predicates and all21 Chapter10 files/11checkers/10CLIs pass. Next remains10.3 centered-difference stencil/preflight/callback/complete-quotient/reporting contracts, then full refresh before10.4. Fresh642/429/643 inventory,641/643 V230 blobs match; only10.3 source/checker differ. No new full runtime or section/book/independent acceptance. All38 selected COV categories partial, none closed; broader acceptance stays open. Book1 separate.


## V-233 checkpoint — Section10.3 finite-stencil/secant contracts

[Evidence](ch10-ftc-centered-2026-11-21/README.md):17 passes/five baseline failed predicates reproduced; corrected22 predicates pass twice. Explicit actual-rounded-span secant policy, finite distinct stencil preflight and complete represented quotient handle selected range/callback contracts. Policies/extensions are distinct from defect counts; derivative/truncation/domain limits explicit. Six native regressions, prior27 polynomial/24 composition/33 chapter-support predicates and all21 Chapter10 files/11checkers/10CLIs pass. Next: atomic publication then full pinned runtime refresh before10.4. All38 selected COV categories remain partial, none closed; broader acceptance stays open. Book1 separate.


## V-234 checkpoint — Full pinned Book2 FTC runtime refresh

[Evidence](full-runtime-ftc-2026-11-21/README.md) at `7e98df4194191241042e19c5dba66873a8b4a852`: 642/642 Python files compile, 429/429 check/test scripts pass, 643/643 required source/fixture blobs verify before/after. Includes accumulated10.3 polynomial/composition/stencil changes; explicit policies/extensions and baseline failures retain scope. Actual outputs/status/timings and source manifest retained. Next10.4 substitution/integration-by-parts lab/source crosswalk; selected10.3 runtime progression gate met, no book or independent acceptance claimed. All38 selected COV categories remain partial, none closed; broader numerical/resource/provenance/model/platform/release/independent/canonical gates stay open. Book1 separate.


## V-235 checkpoint — Section10.4 growth/discount kernel, partial lab

[Evidence](ch10-substitution-kernel-2026-11-21/README.md):47 passes/eight baseline failed predicates reproduced; corrected55 predicates pass twice (twenty kernel/input contracts and35 full ordinary-report fields/schema/flags). Anchored exact-product/800-digit kernel resolves selected finite-range compensation and overflow reporting; support extensions/limits explicit. Seven native regressions, earlier33 support predicates and all21 Chapter10 files/11checkers/10CLIs pass. Twelve escaped backticks/status repaired; six lab units/fourteen exercise dispositions remain separate. Next remains10.4 phi/time-weighted integral, linear-PV composition, midpoint/report contracts, then full refresh before10.5. Fresh642/429/643 inventory,641/643 V234 blobs match; only10.4 source/checker differ. No new full run/section completion/independent acceptance; all38 selected COV categories partial, none closed. Book1 separate.


## V-236 checkpoint — Section10.4 phi/time-weighted moments

[Evidence](ch10-time-weighted-2026-11-21/README.md):28 passes/nine baseline failed predicates reproduced; corrected37 predicates pass twice against independent800-digit integral-moment series references. High-precision moment and complete exact-input scaling handle selected intermediate overflow/underflow/compensation cases; conservative bounds/final ValueError/underflow0 and resource limits explicit. Nine native regressions, prior55 kernel/report and33 chapter-support predicates plus all21 Chapter10 files/11checkers/10CLIs pass. Next remains10.4 complete PV coefficient/cancellation, midpoint callback/grid and report contracts, then full refresh before10.5. Fresh642/429/643 inventory,641/643 V234 blobs match; only10.4 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader acceptance stays open. Book1 separate.


## V-237 checkpoint — Section10.4 complete linear-PV composition

[Evidence](ch10-complete-pv-2026-11-21/README.md):fourteen passes/seven baseline failed predicates reproduced; corrected21 predicates pass twice. Exact whole-stream coefficients/zero-rate expressions and leading-exponential cancellation precede one2000-digit report; selected finite-result extensions/cutoff proofs/rounding/resource limits explicit. Seven native regressions, prior37 moment/55 kernel-report/33 chapter-support predicates and all21 Chapter10 files/11checkers/10CLIs pass. Next remains10.4 midpoint grid/preflight/callback/complete-sum and report contracts, then full refresh before10.5. Fresh642/429/643 inventory,641/643 V234 blobs match; only10.4 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories remain partial, none closed; broader acceptance stays open. Book1 separate.


## V-238 checkpoint — Section10.4 midpoint/fixed report contracts

[Evidence](ch10-midpoint-report-2026-11-21/README.md):24 passes/nine baseline failed predicates reproduced; corrected33 predicates pass twice (23 midpoint/input/callback/numeric plus10 fixed-report checks). Exact grid preflight/zero-width policy and complete products/sum handle selected reportable results; extensions/rejection/resource tradeoffs explicit. Eight native regressions, prior21 PV/55 kernel-report/33 chapter-support predicates and all21 Chapter10 files/11checkers/10CLIs pass. Fixed five-scenario report fully checked; no generalized reporting API or error-bound/certification claim. Next:atomic publication then full pinned runtime refresh before10.5. All38 selected COV categories remain partial, none closed; broader acceptance stays open. Book1 separate.


## V-239 checkpoint — Full pinned Book2 substitution/PV/midpoint refresh

[Evidence](full-runtime-substitution-2026-11-21/README.md) at `7108ac9f0776faa84bb1b024276023900e20b66f`:642/642 Python files compile,429/429 check/test scripts pass,643/643 required source/fixture blobs verify before/after. Includes accumulated10.4 kernel/moment/complete-PV/midpoint changes; baseline failures, explicit policies/extensions and limits retained. Actual outputs/status/timings/source manifest saved. Next10.5 continuous-payment discounting lab/source crosswalk; selected10.4 runtime progression gate met, no book/independent acceptance claimed. All38 selected COV categories partial, none closed; broader numerical/resource/provenance/model/platform/release/independent/canonical gates remain open. Book1 separate.


## V-240 checkpoint — Section10.5 payment kernels/partial lab

[Evidence](ch10-payment-kernel-2026-11-21/README.md):20 passes/eleven baseline failed predicates reproduced; corrected31 predicates pass twice (26 kernel/input cases,five ordinary PV fields). Exact full growth-minus-discount and anchored800-digit scaled exponentials handle selected finite-result cases; final overflow ValueError/underflow0 and precision/resource policies explicit. Eight native regressions plus all21 Chapter10 files/eleven checkers/tenCLIs pass. Ten escaped backticks/status repaired; six lab units/fourteen exercise dispositions remain separate. Next10.5 time-weighted moment/complete linear PV, then midpoint/variable-curve/sensitivity/full report; refresh full runtime after coherent accumulated corrections before10.6. Fresh642/429/643 inventory,641/643 V239 blobs match; only10.5 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader acceptance remains open. Book1 separate.


## V-241 checkpoint — Section10.5 moment/complete linear PV

[Evidence](ch10-payment-moment-pv-2026-11-21/README.md):28 passes/fifteen baseline failed predicates reproduced; corrected43 predicates pass twice (21 complete-PV/validation,22 moment/validation). Exact complete coefficients and800/2000-digit moments/endpoint reporting handle selected compensated/cancellation cases; final ValueError/underflow0, cutoff/resource limits explicit. Nine native regressions, earlier31 kernel predicates and all21 Chapter10 files/eleven checkers/tenCLIs pass. Initial incorrect new-checker constant and corrected reruns retained separately. Next10.5 midpoint/variable-curve/derivative/full-report contracts, then full refresh before10.6. Fresh642/429/643 inventory,641/643 V239 blobs match; only10.5 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories remain partial, none closed; broader acceptance open. Book1 separate.


## V-242 checkpoint — Section10.5 midpoint/grid/callback/sum

[Evidence](ch10-payment-midpoint-2026-11-21/README.md):22 passes/seven baseline failed predicates reproduced; corrected29 predicates pass twice. Exact interior-grid preflight, validation-before-zero-horizon/no-callback policy and complete product/sum reporting fix selected contracts; final ValueError/underflow0 and resource/side-effect limits explicit. Seven native regressions, prior43 moment/PV and31 kernel predicates plus all21 Chapter10 files/eleven checkers/tenCLIs pass. Next10.5 variable-curve/derivative/full-report obligations, then full refresh before10.6. Fresh642/429/643 inventory,641/643 V239 blobs match; only10.5 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories remain partial, none closed; broader acceptance open. Book1 separate.


## V-243 checkpoint — Section10.5 complete rate derivative

[Evidence](ch10-payment-derivative-2026-11-22/README.md):eleven passes/nine baseline failed predicates reproduced; corrected20 predicates pass twice. Exact full coefficient/rate difference and800-digit moment reporting preserve selected scaled derivatives despite unreportable intermediate moments; final ValueError/underflow0 and resource/precision/cutoff limits explicit. Six native regressions, earlier29 midpoint/43 moment-PV/31 kernel predicates plus all21 Chapter10 files/eleven checkers/tenCLIs pass. Next10.5 variable-curve and full-report/provenance obligations, then full refresh before10.6. Fresh642/429/643 inventory,641/643 V239 blobs match; only10.5 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader acceptance open. Book1 separate.


## V-244 checkpoint — Section10.5 variable-curve complete sums

[Evidence](ch10-variable-curve-2026-11-22/README.md):18 passes/seven baseline failed predicates reproduced; corrected25 predicates pass twice. Exact full exponents/payment-width grouping and800-digit sum preserve selected compensated/cancelled results; shared midpoint preflight, conservative positive-exponent support guard and finite-precision/resource/callback limits explicit. Six native regressions, earlier20 derivative/29 midpoint/43 moment-PV/31 kernel predicates plus all21 Chapter10 files/eleven checkers/tenCLIs pass. Next10.5 full report/reference-resolution/provenance/conceptual second-derivative crosswalk, then full refresh before10.6. Fresh642/429/643 inventory,641/643 V239 blobs match; only10.5 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader acceptance open. Book1 separate.


## V-245 checkpoint — Section10.5 full fixed-report crosswalk

[Evidence](ch10-payment-report-2026-11-22/README.md):38 predicates pass twice; complete reports/semantic expectations agree. Every ordered schema/numeric/global flag field checked against independent120-digit integral/grid recurrences; curve continuous-reference/ideal curvature bound and explicit native floating margin distinguished. Second derivative is supplemental conceptual reference, not native API. Fixed metadata/provenance recorded externally; no generalized valuation-date/model acceptance claimed. Six native command records across runs pass. No source change/defect. Next finish pinned full runtime V246 and verify unchanged executable identities before10.6. Prior baseline failures/policies/precision/resource gaps preserved. All38 selected COV categories partial, none closed; broader acceptance open. Book1 separate.


## V-246 checkpoint — Full pinned continuous-payment runtime refresh

[Evidence](full-runtime-payments-2026-11-22/README.md) at `56ed4b707947235643686a472fb6e5b860199cee`:642/642 Python files compile,429/429 check/test scripts pass,643/643 required blobs verify before/after. Includes accumulated10.5 kernel/moment/PV/midpoint/derivative/curve corrections; earlier failures/observer corrections/policies/precision/resource limits preserved. Actual outputs/status/timings/manifest retained; all executable blobs match documentation candidate. Selected10.5 runtime progression gate met; next10.6 improper-integral/infinite-horizon lab/source crosswalk. No book/independent/platform/release/canonical acceptance. All38 selected COV categories remain partial, none closed; broader gates open. Book1 separate.


## V-247 checkpoint — Section10.6 perpetuity/partial lab

[Evidence](ch10-perpetuity-2026-11-22/README.md):18 passes/seven baseline failed predicates reproduced; corrected25 predicates pass twice with independent1800-digit Decimal quotient expectations. Exact represented decay/convergence and complete rational reporting fix selected zero/overflowed-difference/last-bit cases; underflow0/final ValueError and resource/input policies explicit. Seven native regressions and all21 Chapter10 files/eleven checkers/tenCLIs pass. Twelve escaped backticks/status repaired; six lab units/fourteen exercise dispositions remain separate. Next10.6 finite-horizon/tail, then target/p-integral/report/proof contracts; refresh full runtime before10.7. Fresh642/429/643 inventory,641/643 V246 blobs match; only10.6 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader gates open. Book1 separate.


## V-248 checkpoint — Section10.6 finite-horizon PV

[Evidence](ch10-finite-horizon-2026-11-22/README.md):13 passes/eight baseline failed predicates reproduced; corrected21 predicates pass twice against independent1800-digit integrated exponential series. Exact represented difference/product and anchored800-digit scaled reporting handle selected compensated range cases; final ValueError/underflow0 and precision/resource/cutoff policies explicit. Eight native regressions, prior25 perpetuity predicates and all21 Chapter10 files/eleven checkers/tenCLIs pass. Next10.6 tail, then target/p-integral/report/proof contracts; full refresh before10.7. Fresh642/429/643 inventory,641/643 V246 blobs match; only10.6 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader gates open. Book1 separate.


## V-249 checkpoint — Section10.6 complete tail value

[Evidence](ch10-tail-value-2026-11-22/README.md):18 passes/eight baseline failed predicates reproduced; corrected26 predicates pass twice against independent1800-digit halving/Taylor/squaring references. Exact decay/prefactor/exponent and800-digit reporting preserve selected compensated tails; zero/convergence/final ValueError/underflow0/resource policies explicit. Eight native regressions, prior21 finite-horizon/25 perpetuity predicates and all21 Chapter10 files/eleven checkers/tenCLIs pass. Next10.6 target/p-integral/report/proof contracts; full refresh before10.7. Fresh642/429/643 inventory,641/643 V246 blobs match; only10.6 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader gates open. Book1 separate.


## V-250 checkpoint — Section10.6 target/p-integral contracts

[Evidence](ch10-target-horizon-2026-11-22/README.md):21 passes/eight baseline failed predicates reproduced; corrected29 predicates pass twice. Independent1800-digit range-reduced atanh-log/quotient references verify exact selected upward horizon reports and p-integral last-bit correction. Five policy probes distinct from two decay-range and one quotient failure; finite precision/resource/upward support limits explicit. Eight native regressions, prior26 tail/21 finite/25 perpetuity predicates plus all21 Chapter10 files/eleven checkers/tenCLIs pass. Next10.6 full report/proof/provenance then full pinned refresh before10.7. Fresh642/429/643 inventory,641/643 V246 blobs match; only10.6 source/checker differ. No new full runtime/section completion/independent acceptance. All38 selected COV categories partial, none closed; broader gates open. Book1 separate.


## V-251 checkpoint — Section10.6 fixed report/proof crosswalk

[Evidence](ch10-improper-report-2026-11-22/README.md):75 predicates pass twice with identical complete reports. Every fixed global/row/numeric/convergence-gated field checked against independent1800-digit integral/exp/atanh-log references;selected upward targets and ordinary decomposition verified. Endpoint/comparison/p-integral/sensitivity derivations and provenance are external conceptual/QA crosswalks,not invented APIs or independent signoff. Six native command records pass;no source change/failure. Nextfinish V252 pinned full runtime and verify unchanged executable identities before10.7. Earlier failures/policies/resource/precision limits preserved. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-252 checkpoint — Full pinned improper-integral runtime refresh

[Evidence](full-runtime-improper-2026-11-22/README.md) at `1a5045c7a3c39727737579534f7074051559aa64`:642/642 Python files compile,429/429 check/test scripts pass,643/643 required blobs verify before/after. Accumulated10.6 perpetuity/finite/tail/target/p-integral corrections included;initial failures,policy probes,observer records and numerical/resource limits preserved. Actual outputs/status/timings/manifest retained;all executable identities match documentation candidate. Selected10.6 runtime progression gate met;next10.7 numerical-quadrature lab/source crosswalk. No book/independent/platform/release/canonical acceptance. All38 selected COV categories partial,none closed;broader gates open. Book1 separate.


## V-253 checkpoint — Partial Section10.7 weighted quadrature range

[Evidence](ch10-weighted-quadrature-2026-11-22/README.md):30 passes/26 failed baseline predicates retained; corrected56 predicates pass twice. Exact complete binary-sample weighted sum/step scaling fixes intermediate overflow, tiny endpoint loss and cancellation; final overflow/nonzero-underflow ValueError policy explicit (three underflow policy probes distinguished). Independent2500-digit constant/symmetry/residual references. Chapter10:21 compiled,11 checkers/10 CLIs pass; fresh642/429/643 inventory,only10.7 source/checker differ from V252. No new full runtime. Next10.7 grid/callback/resource/refinement contracts, then finance/report/exercise/lab crosswalk. All38 COV categories partial,none closed; broader acceptance open. Book1 separate.


## V-254 checkpoint — Partial Section10.7 nominal grid/callback/resource contracts

[Evidence](ch10-quadrature-grid-2026-11-22/README.md):48 passes/30 failed baseline predicates reproduced; corrected78 pass twice plus56 retained V253 predicates. Exact binary-input nominal width/grid fixes compensated-width rejection and declares once-rounded nodes; represented-cell/midpoint preflight and MAX_PANELS100000 policies explicit. Six huge-n baseline probes inspect absent cap without execution; policy probes distinguished from numerical failures. Independent2500-digit Decimal nodes/constant integrals; callback order/values/errors/zero interval checked. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,only10.7 source/checker differ from V252. No new full runtime. Next10.7 refinement range/sequence/report then finance/oracle/aliasing/exercise/lab crosswalk. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-255 checkpoint — Partial Section10.7 refinement report/sequence contracts

[Evidence](ch10-refinement-2026-11-22/README.md):47 passes/18 failed baseline contract predicates reproduced; corrected65 pass twice plus retained78 grid/56 weighted predicates. Complete binary-report difference/divisor avoids intermediate overflow; final nonzero-underflow ValueError policy explicit. Controlled integrator reports distinguished from genuine native callback cases;2500-digit Decimal oracle. New snapshotted finite list/tuple1–32-level and all-count parameter preflight policies separated from source numerical bugs; irregular/duplicate/decreasing order retained, only consecutive doubling emits error. Initial set-serialization records retained separately. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,two10.7 executable changes since V252,no new full run. Nextfinance/report/oracle/aliasing/exercise/lab,then full refresh before10.8. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-256 checkpoint — Section10.7 independent finance/report/alias crosswalk

[Evidence](ch10-finance-oracle-2026-11-22/README.md):92 predicates pass twice with identical complete reports. Exact rational integrated product-Taylor reference PV4445.578725751999813... and explicit remainder<1e−80 replace shared-rule oracle dependence for this fixed model;15 source estimates satisfy derived smooth truncation bounds plus declared2e−10 floating allowance. High-resolution midpoint comparison separate. Smooth dyadic-root polynomial gives native0/0/error0 but exact integral1. All14 exercise/applied-lab assumptions reconciled without new answer/workflow counts. Four native CLI/compile commands;no source change. NextV257 full pinned refresh before10.8. V253–255 failures/policies/limits retained;all38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-257 checkpoint — Full pinned quadrature runtime refresh

[Evidence](full-runtime-quadrature-2026-11-22/README.md) at `8e2cd8aee2f7497e8da34be3f86c22ce28da3c85`:642/642 Python files compile,429/429 check-test scripts pass,643/643 required blobs verify before/after. V253–255 corrected10.7 weighted/grid/refinement/sequence sources included;earlier failures/policies/limits preserved. Exact output/status/timing/manifest retained;all executable identities match documentation candidate. V25692-predicate finance/report/alias crosswalk remains separate. Selected10.7 runtime progression gate met;next10.8 discrete/continuous lab-source crosswalk. No book/platform/model/reviewer/release/canonical acceptance. All38 COV categories partial,none closed;broader gates open. Book1 separate.


## V-258 checkpoint — Partial Section10.8 continuous-PV scaling

[Evidence](ch10-continuous-comparison-2026-11-22/README.md):10 passes/eight failed baseline predicates reproduced;corrected18 pass twice against independent1800-digit integrated/halving-Taylor-squaring references. Six complete-value/zero failures,one exception contract and one new shared-call contract distinguished. continuous_pv now validates then delegates to existing corrected10.5 constant_pv;dependency hashes and actual call observed. Final-underflow0 and growth/resource policies retained. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,two10.8 blobs differ from V257,no new full runtime. Next10.8 equal-payment/schedule/ratio/full-report then timing/units/exercise/lab crosswalk. All38 COV categories partial,none closed;broader gates open. Book1 separate.


## V-259 checkpoint — Partial Section10.8 complete equal-payment PV

[Evidence](ch10-equal-payments-2026-11-22/README.md):18 passes/21 failed final baseline predicates reproduced;corrected39 pass twice plus18 retained continuous predicates. Independent1800-digit explicit sums verify all timings/compensated signed and growth/zero/final-range/immediate-payment cases;huge-n control labelled separately. Source exact binary-input complete geometric normalization/stable phi/800-digit report avoids premature intermediates. Three static bit-budget policy probes distinguished;bit_length<=4096 and cutoff/underflow/resource limits explicit. Interim33 records retained. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,two10.8 blobs differ from V257,no new full runtime. Nextschedule/ratio/full-report then timing/units/exercise/lab. All38 COV categories partial,none closed;broader gates open. Book1 separate.


## V-260 checkpoint — Partial Section10.8 explicit schedule PV

[Evidence](ch10-schedule-2026-11-22/README.md):seven passes/20 failed final baseline contract predicates reproduced;corrected27 pass twice plus18/39 retained continuous/equal predicates. Independent2200-digit halving/Taylor/squaring references and reversed schedules verify compensated growth,signed/group cancellation,subnormal residual,zero/final-range cases. Static cap and full-row priority probes distinct;10000 bounded rows,exact binary groups,2000-digit fixed-order terms and unresolved-zero/growth/underflow support limits explicit. Interim23 retained. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,two10.8 blobs differ from V257,no new full runtime. Nextratio/full-report then timing/units/exercise/lab and refreshed full run. All38 COV categories partial,none closed;broader gates open. Book1 separate.


## V-261 checkpoint — Partial Section10.8 timing ratio/full fixed report

[Evidence](ch10-ratio-report-2026-11-22/README.md):59 passes/20 failed baseline predicates reproduced;corrected79 pass twice with identical complete reports. Exact binary-input step/stable phi/800-digit combined scaling preserves extreme/subnormal ratios;three4096-bit policy probes separate. Independent2200-digit exponential quotient and complete report-field oracles;false-zero ratio cannot pass via absolute tolerance. Nonfinite nominal report metadata now rejects before assembly. Interim76 retained. Chapter10:21 compiled,11 checkers/10 CLIs pass plus18/39/27 retained predicates;fresh642/429/643 inventory,two10.8 blobs differ from V257,no new full runtime. Nexttiming/limit/units/exercise/lab then full refresh before10.9. All38 COV categories partial,none closed;broader gates open. Book1 separate.


## V-262 checkpoint — Section10.8 timing/limit/units/applied-lab crosswalk

[Evidence](ch10-timing-lab-2026-11-22/README.md):152 predicates pass twice. All three applied rates/four frequencies have independent1600-digit PV/nominal/order references;absolute/relative differences assembled externally from native signed fields. Selected begin/end order1 and midpoint order2 plus signed coefficients checked at both rate signs. Riemann-limit/sign/units/14-exercise/contracts reconciled;nonzero-PV ratio requirement clarified,analytic extension distinct from0/0. Four native CLI/compile commands,no numerical source change. NextV263 full pinned refresh before10.9. Earlier V258–261 failures/policies/limits retained;all38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-263 checkpoint — Full pinned timing/payment runtime refresh

[Evidence](full-runtime-timing-2026-11-22/README.md) at `d70076db68175154442acfeb934c721bd438d6ab`:642/642 Python files compile,429/429 check-test scripts pass,643/643 required blobs verify before/after. Accumulated V258–261 corrected10.8 sources included;all earlier failures/policy/precision/resource limits retained. Exact outputs/status/timing/manifest retained;all executable identities match documentation candidate. V262152-predicate timing/lab crosswalk separate. Selected10.8 runtime gate met;next10.9 valuation-engine lab/source crosswalk. No book/platform/model/reviewer/release/canonical acceptance. All38 COV categories partial,none closed;broader gates open. Book1 separate.


## V-264 checkpoint — Partial Section10.9 exponential/analytic rate contracts

[Evidence](ch10-engine-exponential-2026-11-22/README.md):10 passes/10 failed final baseline predicates reproduced;corrected20 pass twice. Nine value failures and one new shared-call contract distinct;initial strict-comparison/19-probe records retained. Exact complete binary-input rate algebra and existing10.5 scaled helper fix intermediate product/rate overflow,zero-amplitude rejection and lost shift. Independent1800-digit integral/exponential references;800-digit/cutoff/final-underflow0 limits retained. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,two10.9 blobs differ from V263,no new full run. Next10.9 weighted_integral/linear analytic range then remainingengine/assessment/lab contracts. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-265 checkpoint — Partial Section10.9 weighted/linear analytic range

[Evidence](ch10-engine-linear-2026-11-22/README.md):15 passes/13 failed baseline predicates reproduced;corrected28 pass twice plus20 retained V264 predicates. Eleven value/exception failures and two new call contracts distinguished. Engine delegates weighted factor and complete exact-rate linear PV to shared10.5 helpers;public10.5 validation/formula retained via internal factoring. Independent2400-digit integrated-series/primitive references cover rescued subnormals,cancellation,huge horizons/rates and zero/final-range cases;shared precision/cutoff/underflow limits retained. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,three source/check blobs differ from V263,no new full run. Next10.9 Stream/Curve range then numerical/aggregation/derivative/full-report/lab. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-266 checkpoint — Partial Section10.9 Stream/Curve scalar range

[Evidence](ch10-engine-stream-curve-2026-11-22/README.md):26 passes/10 failed final baseline predicates reproduced;corrected36 pass twice plus28/20 retained analytic predicates. Exact binary-input linear/affine exponent arithmetic and scaled exponentials fix premature overflow/cancellation/zero identities;2400-digit independent references. Initial all-Decimal32-pass implementation exceeded checker60s;slow source/failure/optional unexecuted replay retained. Bounded ordinary fast path fixes runtime without raising timeout;precision/cutoff/underflow limits explicit. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,three blobs differ from V263,no new full run. Next10.9 Simpson grid/weighted/resource then product/aggregation/derivative/full-report/lab. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-267 checkpoint — Partial Section10.9 Simpson weighted/grid/resource contracts

[Evidence](ch10-engine-simpson-2026-11-22/README.md):26 passes/15 failed baseline predicates reproduced;corrected41 pass twice plus36/28/20 retained predicates. Six numeric/exception failures,eight explicit support-policy failures and one new call contract distinguished. Engine delegates to unchanged corrected10.7 exact weighted/nominal-grid integrator;2400-digit sample-sum/polynomial references.100000 panels,grid preflight,zero-horizon callable and final nonzero-underflow rejection explicit. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,three blobs differ from V263,no new full run. Next10.9 combined integrand product,then aggregation/derivative/full-report/lab. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-268 checkpoint — Partial Section10.9 combined discounted-rate product

[Evidence](ch10-engine-integrand-2026-11-22/README.md):10 passes/12 failed baseline predicates reproduced;corrected22 pass twice plus41/36/28/20 retained predicates. Eleven value/identity failures and one new route probe distinguished. Native streams/curves combine exact binary coefficient/exponent before scaling;custom subclass method dispatch retained. Independent2400-digit point/finite-grid Simpson references;finite-node/precision/cutoff/underflow/resource limits explicit. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,three blobs differ from V263,no new full run. Next10.9 discrete grouping/iterator/range,then portfolio/derivative/full-report/lab and accumulated-code full refresh. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-269 checkpoint — Partial Section10.9 discrete signed grouping/iterator range

[Evidence](ch10-engine-discrete-2026-11-22/README.md):16 passes/19 failed final baseline predicates reproduced;corrected35 pass twice plus22/41/36/28/20 engine and27 Section10.8 schedule predicates retained. Native affine-exponent grouping shares factored10.8 complete sum;2400-digit explicit signed references.10000 rows,empty-shift/full-row preflight policies distinct;row iterator/custom curve dispatch preserved. Initial output-label overwrite disclosed/surviving record retained;distinct final baseline/replay verified. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,four blobs differ from V263,no new full run. Next10.9 portfolio,then derivative/full-report/lab and accumulated-code full refresh. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-270 checkpoint — Partial Section10.9 finite portfolio-report aggregation

[Evidence](ch10-engine-portfolio-2026-11-22/README.md):19 passes/16 failed final baseline predicates reproduced;corrected35 pass twice plus35/22/41/36/28/20 engine and27 schedule predicates retained. Exact sum of reported finite component/discrete values fixes intermediate total overflow;unreportable individual fields remain rejected. Empty-parameter/all-stream preflight and10000-stream policy explicit. Initial31-row result-dependent observer retained;final35 rows include four downstream missing-field consequences. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,four blobs differ from V263,no new full run. Next10.9 derivative,then full-report/lab and accumulated-code full refresh. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-271 checkpoint — Partial Section10.9 parallel-shift derivative contracts

[Evidence](ch10-engine-derivative-2026-11-22/README.md):16 passes/13 failed baseline predicates reproduced;corrected29 pass twice plus35/35/22/41/36/28/20 engine and27 schedule predicates retained. Exact reported-PV quotient rescues overflowing difference/denominator;controlled reports separate from genuine2400-digit central-difference references and one smooth truncation bound. Bounded input snapshots copy immutable payment scalar rows;one-shot/mutable-row fixes and remaining stateful-subclass limits explicit. Initial chapter legacy OverflowError expectation failed and is retained;updated time-zero identity preserves five-method boundary suite count. Final Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,five blobs differ from V263,no new full run. Next10.9 full assessment/oracle/report/units/lab,then accumulated-code full refresh. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-272 checkpoint — Section10.9 fixed assessment/report/units/lab crosswalk

[Evidence](ch10-engine-assessment-2026-11-23/README.md):36 passes/14 missing-report-contract baseline failures reproduced;corrected50 pass twice. Independent exact integrated Taylor references with<1e−55 tail bounds,derived Simpson bounds and time-weighted sensitivity bound support the fixed scenario. Metadata now records grid,bump,units,tolerance,assumptions/date policy and heuristic affine refinement;false certification flags retained. Fourteen worked answers/lab/acceptance categories crosswalked;helper prefix byte-identical to pin,earlierV264–271 evidence retains scope. Chapter10:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory,no new full run yet. NextV273 full pinned accumulated-code refresh before10.10. All38 COV categories partial,none closed;broader acceptance open. Book1 separate.


## V-273 checkpoint — Full pinned valuation-engine runtime refresh

[Evidence](full-runtime-engine-2026-11-23/README.md) at `2d5f2c8ccaffe737a199d7270a4bc048ca420dee`:642/642 Python files compile,429/429 check-test scripts pass,643/643 required blobs verify before/after. Fresh pinned manifest/path sets/current source identities verified. AccumulatedV264–271 corrected engine/shared helpers/checkers andV272 report metadata included;prior failures/policies/limits retained. V27250-predicate independent fixed-model report/units/lab crosswalk remains separate. Selected10.9 runtime progression gate met;next10.10 substantive exercise/applied-lab/source/oracle review. No book/platform/model/reviewer/release/canonical acceptance. All38 COV categories partial,none closed. Book1 separately advanced14.8/14.9 assumptions and remains open.


## V-274 checkpoint — Partial Section10.10 Part A calculus/exercise review

[Evidence](ch10-exercises-part-a-2026-11-23/README.md):31 passes/one rendering failure retained;corrected32 predicates pass twice. Exercises1–4 crosswalk exact antiderivatives,FTC hypotheses,substitution bounds and zero-rate moment limit to pinned report/helpers,with independent rational Taylor oracles and qualified Simpson bound. Escaped lab-command fences repaired;no financial Python source changed. Each final run compiles seven pinned files and executes10.10 CLI/checker. No full-book rerun;V273642/429/643 counts remain scoped to its pin. Next10.10 Part B5–9,then10–20/Part F/full report and navigation;existing complete CLI/checker passes do not close those obligations. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 independently advanced14.10 assumptions.


## V-275 checkpoint — Partial Section10.10 Part B valuation exercises

[Evidence](ch10-exercises-part-b-2026-11-23/README.md):37 predicates pass twice. Exercises5–9 align report/analytic/numerical/helper paths to independent exact integrated Taylor references with<1e−50 tails and derived Simpson bounds;growth-match/zero-rate/affine discount and month-unit conversions checked. No source/manuscript correction;each final run compiles seven pinned files and executes10.10 CLI/checker. Existing complete CLI/checker passes do not close later substantive obligations. Next Part C10–14,then15–20/Part F/full report/units/navigation. No new full-book run;V273 counts remain tied to its pin. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.11 covariance assumptions.


## V-276 checkpoint — Partial Section10.10 Part C improper integrals

[Evidence](ch10-exercises-part-c-2026-11-23/README.md):49 final predicates pass twice. Exercises10–14 cover exact represented perpetuity quotients,convergence boundaries,finite/tail partition,direct100digit tail checks and adjacent-float p-integral gates. Initial47/2 and proposed48/1 observer results retained:115.13 is above the115.12925465... minimum,so the suspected rounding defect was false. Proposed edit rejected;manuscript restored exactly. No financial/manuscript source change. Each final run compiles seven pinned files and executes10.10 CLI/checker. Next15–20,then Part F/full report/units/navigation. No new full-book run;V273 remains tied to its pin. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.12 distribution assumptions.


## V-277 checkpoint — Partial Section10.10 Part D–E numerical/timing/sensitivity review

[Evidence](ch10-exercises-part-de-2026-11-23/README.md):57 predicates pass twice. Exercises15–20 use rational quadrature identities,smooth refinement-counterexample polynomial,preflight callback witness,100digit explicit payment schedules and independently integrated sensitivity moment with separate truncation/quadrature/rounding allowances. No source/manuscript correction. Each final run compiles seven pinned files and executes10.10 CLI/checker. Next Part F six tasks,then full10.10 report/units/assumptions/navigation;complete CLI/checker passes do not close those obligations. No new full-book run;V273 remains tied to its pin. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.13 normal assumptions.


## V-278 checkpoint — Section10.10 Part F applied-task crosswalk

[Evidence](ch10-exercises-part-f-2026-11-23/README.md):28 final predicates pass twice. Six applied tasks check actual10.10 report composition,flat/affine components/totals,three reconciliation grids and sensitivity against independent exact integrated Taylor references/derived error bounds. Maximum reported analytic discrepancy3.219611244276166e−10 currency documented separately from true error bounds. Initial observer report-key error retained;source schema corrected in observer only. No financial/manuscript source change;each final run compiles seven pinned files and executes10.10 CLI/checker. Next full10.10 report/units/assumptions/rubric/checklist/navigation reconciliation. No new full-book run;V273 remains tied to its pin. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.14 sampling assumptions.


## V-279 checkpoint — Section10.10 report/units/navigation reconciliation

[Evidence](ch10-report-navigation-2026-11-23/README.md):baseline263 passes/11 report/navigation gaps retained;corrected281 pass twice. Added fixed model,units,settings,assumptions and requested maximum discrepancy;all prior report values preserved exactly. Corrected wrong next-chapter title/link and stale10.9/10.10 index/runtime-checklist status;independent/canonical gates remain unchecked. Two provisional279/2 missing-evidence-README link runs retained. Scoped Chapter10 execution and fresh inventory are separate from V273 full runtime;only10.10 report/checker Python blobs changed. No new full-book execution claimed. Selected10.10 progression obligation met;next Chapter11 §11.1 vectors/components/labels substantive review. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.15 RNG assumptions.


## V-280 checkpoint — Section11.1 labels/units/immutable-record lab review

[Evidence](ch11-labels-lab-2026-11-23/README.md):baseline139 passes/two audit/rendering gaps retained;corrected143 pass twice. All36 feed-order permutations,signed/zero holdings,mutable-list snapshots,frozen records,unit/axis/label rejection and14-answer/applied-lab crosswalk checked. Added explicit audit units/axis,repaired command fence and scoped status/next links;financial helpers and every old report value preserved. Chapter11:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory with four report/checker blobs changed since V273. No new full-book execution. Next11.2 addition/scalar multiplication. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.16 simulator assumptions.


## V-281 checkpoint — Section11.2 aligned arithmetic/range/lab contracts

[Evidence](ch11-addition-contracts-2026-11-28/README.md):baseline274 passes/six failed predicates retained;corrected282 pass twice. Exact complete represented linear combinations rescue intermediate overflow/subnormal accumulation;final nonzero unreportable scale/combination outputs reject.36 label-order pairs and14-answer/applied crosswalk retained;all previous assessment fields preserved. Command fence repaired. Chapter11:21 compiled,11 checkers/10 CLIs pass;fresh642/429/643 inventory with six code/checker blobs changed since V273. Numeric-contract change makes new full pinned runtime the next gate before11.3. No new full-book pass yet. All38 COV categories partial,none closed;Book2/broader acceptance open. Book1 separately advanced14.17;V10/Book1 still open.


## V-282 checkpoint — Full pinned vector-contract runtime refresh

[Evidence](full-runtime-vector-2026-11-28/README.md) at `03787d6642909c67091365f23ae1b0b943205590`:642/642 Python files compile,429/429 check-test scripts pass,643/643 required source/fixture blobs verify before/after. Fresh manifest/path sets verified;includesV281 arithmetic/underflow fix and prior10.10/11.1 report/checkers. OriginalV281 failures and282-predicate oracle pair retained separately. Full-runtime progression gate met;next11.3 inner products/valuation. All38 COV categories partial,none closed;no platform/model/reviewer/release/canonical acceptance. Book2 remains in progress. Book1 separately advanced14.17 and remaining-source queue;next6.13.


## V-283 checkpoint — Partial 11.3 aligned dot product

[Evidence](ch11-dot-2026-11-28/README.md):37/4 baseline retained;41 corrected predicates pass twice; complete represented product accumulation fixes cancellation/underflow. Old report values agree within1e-12; exact equality observer expectation rejected. Two-file compilation and CLI/checker pass twice. Next11.3 gross notional/weight normalization then full answer/report/navigation crosswalk and reevaluate full refresh. V282 full counts remain tied to its pin. All38 COV partial, none closed; acceptance open. Book1 separately advanced6.13.


## V-284 checkpoint — Partial11.3 gross/weight contracts

[Evidence](ch11-gross-weights-2026-11-28/README.md):5/5 baseline retained;10 corrected predicates pass twice. Exact absolute-product aggregation and exact represented net-weight tolerance gate fix underflow/overflow; prior report identical. CLI/checker and two-file compilation pass. Next11.3 full answer/report/navigation then full runtime refresh; V282 counts remain pinned. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced6.17.


## V-285 checkpoint — 11.3 answer/report/navigation crosswalk

[Evidence](ch11-valuation-crosswalk-2026-11-28/README.md):25 supplemental predicates pass twice; two files compile, CLI/checker pass each run. Fourteen answers dispositioned, five numerical report values and two false acceptance flags verified; applied alignment/units/model assumptions scoped. Navigation/runtime status updated. No numerical source change. Next full pinned runtime refresh after V283/V284; V282 counts remain historical. All38 COV categories partial, none closed; broader acceptance open. Book1 separately advanced13.8.


## V-286 checkpoint — Full pinned valuation-contract runtime refresh

[Evidence](full-runtime-valuation-2026-11-28/README.md) at `068b43b1b7ecf7d1eb7330a15c5fef1c7f49d2a7`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Fresh exact path sets verified; supplemental V285 review.py compiled separately from checker inventory. V283/V284 failures and corrected predicates retained. Runtime gate met; next11.4 norms and distances. All38 COV partial,none closed; independent reviewer/platform/model/release/canonical acceptance open. Book1 separately advanced13.11/13.13/13.14.


## V-287 checkpoint — 11.4 norm/distance range contracts

[Evidence](ch11-norm-range-2026-11-28/README.md):11 passes/9 baseline failures retained;20 corrected predicates pass twice. Exact represented differences/norm measures and ratio before final reporting repair intermediate overflow and false-zero relative underflow;14 range regressions in checker. Two files compile, checker/CLI pass; ordinary report fields retained within tolerance, acceptance flags false. Next11.4 full answer/report crosswalk then full pinned refresh; V286 counts historical. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced13.15.


## V-288 checkpoint — 11.4 full answer/report crosswalk

[Evidence](ch11-norm-crosswalk-2026-11-28/README.md):237 supplemental predicates pass twice; two Python files compile, CLI/checker pass. Fourteen answers dispositioned; all36 feed-order pairs, eight report fields/false acceptance flags, units/limit/rejection contracts checked. No numerical source change; V287 failures retained. Next full pinned runtime refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced16.4.


## V-289 checkpoint — Full pinned norm-contract runtime refresh

[Evidence](full-runtime-norm-2026-11-28/README.md) at `2859cc27445fca360b3d6058533ba6f9f53f6a36`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V287 numerical fixes and V288 text-only crosswalk separately retained. Runtime gate met; next11.5 orthogonality and angles. All38 COV partial,none closed; reviewer/platform/model/release/canonical acceptance open. Book1 separately advanced16.4/16.5/16.6.


## V-290 checkpoint — 11.5 exact geometry contracts

[Evidence](ch11-angle-contracts-2026-11-28/README.md):9 pass/5 baseline failures retained;14 corrected predicates pass twice. Exact dot/Gram and squared-tolerance gate fix cancellation/false-zero orthogonality; tiny degree conversion preserves subnormal angle. Two Python files compile, checker/CLI pass, old report fields preserved within tolerance. Next11.5 full answer/report crosswalk then full refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced16.7.


## V-291 checkpoint — 11.5 answer/report crosswalk

[Evidence](ch11-angle-crosswalk-2026-11-28/README.md):65 pass/1 baseline failure retained;66 corrected predicates pass twice. Fourteen answers dispositioned; four feed-order pairs/four scales, report fields/flags and validation checked. Added declared orthogonality tolerance to report/checker. Old-source runtime interrupted and log retained, no full pass; next full pinned refresh then11.6. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced16.8.


## V-292 checkpoint — Full pinned angle-contract runtime refresh

[Evidence](full-runtime-angle-2026-11-28/README.md) at `2c5369053cbe1a11e8f51e4a896fbb71e1a4eff6`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets; V290 geometry fixes and V291 tolerance report/crosswalk retained. Runtime gate met; next11.6 projection. All38 COV partial,none closed; reviewer/platform/model/release/canonical acceptance open. Book1 separately advanced16.8/16.9/16.10.


## V-293 checkpoint — 11.6 exact projection contracts

[Evidence](ch11-projection-contracts-2026-11-28/README.md):strict observer0/13 retained; refined baseline2 pass/11 failures;13 corrected predicates pass twice. Exact represented dot/coefficient/projection/residual and final range gates repair cancellation,collinear false residual and underflow/overflow. Two Python files compile, checker/CLI pass, ten old report fields retained within tolerance. Next11.6 full answer/report crosswalk then full refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced16.11.


## V-294 checkpoint — 11.6 answer/report crosswalk

[Evidence](ch11-projection-crosswalk-2026-11-28/README.md):615 supplemental predicates pass twice; two source files compile, CLI/checker pass. Fourteen answers dispositioned,36 feed-order pairs/two signed scales, all ten report fields, units/axis/labels and rejection checked. No numerical source changes, V293 failures retained. Next full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced16.12.


## V-295 checkpoint — Full pinned projection-contract runtime refresh

[Evidence](full-runtime-projection-2026-11-28/README.md) at `9192b15c24f57a0095f8184a26c282b5b07152ad`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V293 numerical fixes and V294 text-only crosswalk retained. Runtime gate met; next11.7 portfolio weights/exposure constraints. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced16.12/16.15/16.16.


## V-296 checkpoint — 11.7 exact weight/exposure constraints

[Evidence](ch11-weight-contracts-2026-11-28/README.md):3/6 initial,2/7 refined baseline retained;9 corrected predicates pass twice. Exact represented products/ratios/exposure sums and policy gates repair false rounded boundary acceptance and range errors; seven checker regressions. Two files compile, checker/CLI pass, seven old report fields retained within tolerance. Next11.7 full answer/report crosswalk then full refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced17.6.


## V-297 checkpoint — 11.7 answer/report crosswalk

[Evidence](ch11-weight-crosswalk-2026-11-28/README.md):741 initial passes retained;749 expanded supplemental predicates pass twice. Fourteen answers dispositioned,36 order pairs each for long-only/signed portfolios, all seven report fields and nested exposure/flags checked. Two source files compile, CLI/checker pass; no numerical source changes. Next full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced17.7.


## V-298 checkpoint — Full pinned weight-contract runtime refresh

[Evidence](full-runtime-weight-2026-11-28/README.md) at `29435703efc76b36a6b95a321815dfa06be056e4`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V296 numerical fixes and V297 text-only crosswalk retained. Runtime gate met; next11.8 shape/broadcast/alignment. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced17.7/17.8/21.14 with prior21.11–13 source disposition.


## V-299 checkpoint — 11.8 exact aligned arithmetic

[Evidence](ch11-shape-arithmetic-2026-11-28/README.md):2 pass/8 baseline failures retained;10 corrected predicates pass twice. Exact represented product accumulation repairs intermediate overflow/underflow and exact budget gate fixes rounded policy acceptance/rejection; eight regressions in checker. Two files compile, checker/CLI pass, six old report fields preserved within tolerance. Next11.8 full answer/report crosswalk then full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced21.18 and selected queue disposition.


## V-300 checkpoint — 11.8 answer/report crosswalk

[Evidence](ch11-shape-crosswalk-2026-11-28/README.md):712 supplemental predicates pass twice;441 shape pairs,36 label-order pairs and both date orders,14 answers and six report fields/flags checked. Two files compile, checker/CLI pass. No numerical source change; V299 failures retained. Next full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F185 signed converter compatibility.


## V-301 checkpoint — Full pinned shape-contract runtime refresh

[Evidence](full-runtime-shape-2026-11-28/README.md) at `83a7e1f89d1c45cfab5b4ebb036c6210d8434c29`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V299 numerical fixes and V300 text-only crosswalk retained. Runtime gate met; next11.9 chapter project. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F185 explicit signed converter and F165 analytic/observed tail-error split.


## V-302 checkpoint — 11.9 capstone exact arithmetic

[Evidence](ch11-capstone-arithmetic-2026-11-28/README.md):1 pass/8 baseline failures retained;9 corrected predicates pass twice. Local edit failure and rounded-threshold checker transition retained; exact represented position/weight/PnL/NAV gap and policy comparison fixes, eight checker regressions. Two files compile, checker/CLI pass,11 old report fields preserved within tolerance. Next11.9 sixteen-answer/project rubric/report crosswalk then full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F32 context isolation.

## V-303 checkpoint — 11.9 worked-answer/project report crosswalk

[Evidence](ch11-capstone-crosswalk-2026-11-29/README.md):24,675 supplemental predicates pass twice;1,296 combinations of four independent label orders,16 answers dispositioned,11 report fields,policy limits/tolerances and flags checked. Two files compile, CLI/checker pass. No executable source change; V302 initial failures retained. Next full pinned runtime refresh, then 11.10. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F32 bounded fixture adapter.

## V-304 checkpoint — Full pinned capstone runtime refresh

[Evidence](full-runtime-capstone-2026-11-29/README.md) at `1d94fb00038e83f0b7e07eb0f2e7e6fd1491ea0a`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V302 numerical fixes and V303 supplemental crosswalk retained. Runtime gate met; next11.10 exercises and applied problems. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F32 bounded fixture and F209 period-index fixture.

## V-305 checkpoint — 11.10 final assessment arithmetic

[Evidence](ch11-assessment-arithmetic-2026-11-29/README.md):2/8 initial,1/9 expanded baseline retained;10 corrected predicates pass twice; seven substantive range/rejection failures and two ordinary rounding-policy differences. Exact represented-input projection and portfolio intermediates, final output guards; seven added checker regressions, CLI/checker pass,21 chapter files compile. Next 11.10 answer/rubric/report crosswalk then full runtime refresh. All38 COV partial,none closed. Book1 separately advanced F32 native resource envelope.

## V-306 checkpoint — 11.10 final assessment crosswalk

[Evidence](ch11-assessment-crosswalk-2026-11-29/README.md):2833 supplemental predicates pass twice,216 independent input-order triples,30 answers dispositioned (24 numerical,6 conceptual),five rubric criteria and mandatory rejects reviewed; CLI/checker pass, flags false. No executable source change. Next full pinned runtime refresh then Chapter12. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F209 native count bound.

## V-307 checkpoint — Full pinned final assessment runtime refresh

[Evidence](full-runtime-assessment-2026-11-29/README.md) at `42cec39594eb09b71a303284972a488e85424738`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V305 fixes and V306 crosswalk retained. Runtime gate met; next Chapter12 section12.1. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced F209 native count bound and V10 discrete empirical tail sampling.

## V-308 checkpoint — 12.1 exact factor exposure arithmetic

[Evidence](ch12-factor-arithmetic-2026-11-29/README.md):3 pass/4 baseline failures retained;7 corrected predicates pass twice. Exact represented-input product aggregation and final output guards; four checker regressions added, CLI/checker/compilation pass. Next12.1 worked-answer/report crosswalk then full pinned runtime refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced dependent tail sampling.

## V-309 checkpoint — 12.1 answer/report crosswalk

[Evidence](ch12-factor-crosswalk-2026-11-29/README.md):initial escaped-fence runner failure and normalized runs retained;384 final supplemental predicates pass twice,72 independent order triples,14 answers dispositioned, exact NumPy snippet and CLI/checker pass. Corrected manuscript fence rendering and expected-factor completeness scope; no executable code change. Next full pinned runtime refresh then12.2. All38 COV partial,none closed; broader acceptance open.

## V-310 checkpoint — Full pinned factor arithmetic runtime refresh

[Evidence](full-runtime-factor-2026-11-29/README.md) at `44ca83eac223d841d4d37039982fcc7d2c6713b2`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V308 fixes and V309 crosswalk retained. Runtime gate met; next12.2. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced dependent and mixture tail-risk assumptions.

## V-311 checkpoint — 12.2 exact matrix product arithmetic

[Evidence](ch12-multiply-arithmetic-2026-11-29/README.md):3 pass/4 baseline failures retained;7 corrected predicates pass twice. Exact represented-input product entry arithmetic and final guards; four checker regressions, CLI/checker pass,21 chapter files compile. Next12.2 worked-answer/report crosswalk then full pinned runtime refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced risk observation collection contract.

## V-312 checkpoint — 12.2 answer/report crosswalk

[Evidence](ch12-multiply-crosswalk-2026-11-29/README.md):initial manuscript BA answer failure retained; corrected BA bottom-right22→14 in example and answer2, markup/stale arithmetic prose corrected;2903 final predicates pass twice,288 order combinations,14 answers dispositioned, exact NumPy fence and CLI/checker pass. No executable source change after V311. Next full pinned refresh then12.3. All38 COV partial,none closed; broader acceptance open.

## V-313 checkpoint — Full pinned matrix product runtime refresh

[Evidence](full-runtime-multiply-2026-11-29/README.md) at `ca08e25d98e562d5c39b7dab0df89a7ba4a23305`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V311 fixes and V312 worked-answer correction/crosswalk retained. Runtime gate met; next12.3. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced risk and project observation contracts.

## V-314 checkpoint — 12.3 exact matrix entry arithmetic

[Evidence](ch12-diagonal-arithmetic-2026-11-29/README.md):3 pass/4 baseline failures retained;7 corrected predicates pass twice. Exact represented-input product entries/final guards; four checker regressions, CLI/checker pass,21 chapter files compile. Next12.3 sixteen-answer/report crosswalk then full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced21.12 terminal support reportability.

## V-315 checkpoint — 12.3 answer/report crosswalk

[Evidence](ch12-diagonal-crosswalk-2026-11-29/README.md):1649 supplemental predicates pass twice,72 order triples,343 PSD fixtures,16 answers dispositioned,CLI/checker pass; manuscript fences/status corrected, no executable source change. Next full pinned refresh then12.4. All38 COV partial,none closed; broader acceptance open.

## V-316 checkpoint — Full pinned diagonal-matrix runtime refresh

[Evidence](full-runtime-diagonal-2026-11-29/README.md) at `6642da70004d1098f0abdb5491d8a383bb1fb452`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V314 fixes and V315 crosswalk retained. Runtime gate met; next12.4. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced installed simulation/statistics support and reportability.

## V-317 checkpoint — 12.4 exact elimination and residual arithmetic

[Evidence](ch12-elimination-arithmetic-2026-11-29/README.md):5 pass/4 baseline failures retained;9 corrected predicates pass twice. Exact represented-input pivot/elimination, rounded solution and exact residual/denominator, final guards; four checker regressions added, CLI/checker pass,21 chapter files compile. Next12.4 worked-answer/report crosswalk then full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced portfolio budget/reportability.

## V-318 checkpoint — 12.4 answer/report crosswalk

[Evidence](ch12-elimination-crosswalk-2026-11-29/README.md):1342 supplemental predicates pass twice,432 Cramer fixtures,eight order triples,16 answers dispositioned,CLI/checker pass. Manuscript command fence/evidence link corrected; no executable change. Next full pinned refresh then12.5. All38 COV partial,none closed; broader acceptance open.

## V-319 checkpoint — Full pinned elimination runtime refresh

[Evidence](full-runtime-elimination-2026-11-29/README.md) at `ebf2d04080432cb51c233158c783aae4564c0d3b`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V317 fixes and V318 crosswalk retained. Runtime gate met; next12.5. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced portfolio/NPV reportability and installed integration.

## V-320 checkpoint — 12.5 exact normalized rank threshold

[Evidence](ch12-rank-arithmetic-2026-11-29/README.md):6 pass/2 baseline failures retained;8 corrected predicates pass twice. Exact represented-input normalized elimination and threshold decisions, three checker regressions, CLI/checker pass,21 chapter files compile. Next12.5 worked-answer/report crosswalk then full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced toolkit time-value reportability.

## V-321 checkpoint — 12.5 answer/report crosswalk

[Evidence](ch12-rank-crosswalk-2026-11-29/README.md):30738 supplemental predicates pass twice,5103 determinant-minor fixtures,18 answers dispositioned, report/flags and CLI/checker pass. Manuscript command markup/evidence link corrected; no executable change. Next full pinned refresh then12.6. All38 COV partial,none closed; broader acceptance open.

## V-322 checkpoint — Full pinned rank runtime refresh

[Evidence](full-runtime-rank-2026-11-29/README.md) at `38cb83b968a2b205a258bfa4459ff49c886eca43`:643/643 Python files compile,429/429 check/test scripts pass,644/644 required source/fixture blobs verify before/after. Exact path sets verified; V320 fixes and V321 crosswalk retained. Runtime gate met; next12.6. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced time-value and loan/bond reportability/installed integration.

## V-323 checkpoint — 12.6 exact determinant/inverse/direct solve

[Evidence](ch12-inverse-arithmetic-2026-11-29/README.md):4 pass/7 baseline failures retained;11 corrected predicates pass twice. Exact determinant/inverse/direct Cramer quantities and rounded-solution residuals, unchanged relative gate, six checker regressions. CLI/checker pass,21 chapter files compile. Next18-answer/report crosswalk then full pinned refresh. All38 COV partial,none closed; broader acceptance open. Book1 separately advanced return reportability.

## V-324 checkpoint — 12.6 answer/report crosswalk

[Evidence](ch12-inverse-crosswalk-2026-11-29/README.md):initial supplemental fixture-type failure retained;14695 predicates pass twice,625 determinant/inverse fixtures and4464 known-solution fixtures,18 answers dispositioned,CLI/checker pass. Manuscript markup/evidence link corrected; executable source unchanged. Next full pinned refresh then12.7. All38 COV partial,none closed; broader acceptance open.

## V-325 checkpoint — full pinned inverse runtime

[Evidence](full-runtime-inverse-2026-11-29/README.md): 643/643 compiled, 429/429 check/test scripts passed, 644/644 required blobs verified; pinned at 8b7697265ee042460f63e306f73cadf2b3d42535. Independent manifest/path verification passed twice. Selected candidate Linux runtime gate; all38 COV partial, none closed. Next 12.7 condition/solve and perturbation arithmetic. Broader acceptance open.

## V-326 checkpoint — 12.7 condition and solve arithmetic

[Evidence](ch12-condition-arithmetic-2026-11-29/README.md): 2/9 baseline pass, 7 discrepancies; corrected 9/9 twice. Exact represented-input determinant, inverse norm product and direct solve; residual/gross/net based on reported positions; unreportable final quantities rejected. 21 chapter Python files compile, 11 check scripts pass, assessment CLI runs. V325 full runtime pertains to the previous pin; refresh after accumulated corrections. Next 12.7 perturbation arithmetic and twenty-answer/report crosswalk. All38 COV partial, none closed; independent/platform/release/canonical acceptance open.

## V-327 checkpoint — 12.7 perturbation arithmetic

[Evidence](ch12-perturbation-arithmetic-2026-11-29/README.md): 2/6 baseline pass, 4 discrepancies; corrected 6/6 twice. Effective represented RHS shift and exact algebraic solution/bound comparison; final reports rounded separately. 21 chapter files compile, 11 checks pass, CLI and 9 prior arithmetic checks pass. Next twenty-answer/report crosswalk then full pinned refresh. All38 COV partial, none closed; broader acceptance open.

## V-328 checkpoint — 12.7 twenty-answer/report crosswalk

[Evidence](ch12-condition-crosswalk-2026-11-29/README.md): all twenty answer dispositions; rational decimal teaching examples and native assessment compared twice, identity/singular checks and residual counterexample; conceptual/design items distinguished. Corrected manuscript markup, sufficient bound condition and runtime status. Source unchanged. Next pinned full refresh. All38 COV partial, none closed; broader acceptance open.

## V-329 checkpoint — 12.8 residual and tolerance arithmetic

[Evidence](ch12-residual-arithmetic-2026-11-29/README.md): 2/6 baseline pass, 4 discrepancies; 6/6 corrected twice. Exact represented-input exposure/residual and tolerance comparison, final-only reportability, normalized ratios; 21 chapter files compile, 11 checks pass, CLI executes. Full refresh at prior pin 360d9ad29cc908b1642f39a66779b7f53838477a initiated separately; no full pass claimed here. Next 12.8 worked-answer/report crosswalk and full runtime refresh. All38 COV partial, none closed; broader acceptance open.

## V-330 checkpoint — full pinned condition/perturbation runtime

[Evidence](full-runtime-condition-2026-11-29/README.md): 643/643 compiled,429/429 check/test scripts pass,644/644 required blobs verified at 360d9ad29cc908b1642f39a66779b7f53838477a; manifest/path verification twice. V329 residual correction newer and outside pin. Next 12.8 answer/report crosswalk and eventual runtime refresh. All38 COV partial, none closed; broader acceptance open.

## V-331 checkpoint — 12.8 twenty-answer/report crosswalk

[Evidence](ch12-residual-crosswalk-2026-11-29/README.md): twenty answer dispositions, exact decimal algebra and native reports agree within 1e-12, label permutation/zero-target and native checker pass. Manuscript markup, inclusive tolerance and scoped runtime status corrected; source unchanged. Next 12.9 project numerical contract and eventual pinned refresh. All38 COV partial, none closed; broader acceptance open.

## V-332 checkpoint — 12.9 project solver/condition arithmetic

[Evidence](ch12-project-solver-2026-11-29/README.md): 2/8 baseline pass, 6 discrepancies; corrected 8/8 twice,162 known-solution fixtures and6 condition permutations pass. Exact represented-input partial pivoting/inverse norm product; 21 chapter files compile,11 checks pass,CLI. Next project residual/guardrail reporting and answer crosswalk, then full refresh. All38 COV partial, none closed; broader acceptance open.

## V-333 checkpoint — 12.9 project residual and guardrail report

[Evidence](ch12-project-report-2026-11-29/README.md): 2/5 baseline pass, 3 discrepancies; corrected 5/5 twice. Exact residual on reported positions, pre-rounding tolerance/condition guardrails, final-only reportability. 21 chapter files compile,11 checks pass,8 prior solver checks pass,CLI. Next 12.9 answer/report crosswalk and pinned full refresh. All38 COV partial, none closed; broader acceptance open.

## V-334 checkpoint — 12.9 twenty-answer/project crosswalk

[Evidence](ch12-project-crosswalk-2026-11-29/README.md): 20 answer dispositions, exact decimal algebra and both native reports/label permutation pass twice; native checker passes. Manuscript markup and pivot/acceptance wording corrected, source unchanged. Next pinned full refresh then12.10. All38 COV partial, none closed; broader acceptance open.

## V-335 checkpoint — 12.10 cumulative assessment arithmetic

[Evidence](ch12-assessment-arithmetic-2026-11-29/README.md): 2/8 baseline pass,6 discrepancies; corrected8/8 twice. Exact represented-input solver and residual/guardrail comparisons, final-only reportability. 21 chapter files compile,11 checks pass,CLI. Full refresh initiated at prior pin (not claimed here). Next forty-answer crosswalk and fresh runtime after accumulated changes. All38 COV partial, none closed; broader acceptance open.

## V-336 checkpoint — 12.10 forty-answer crosswalk

[Evidence](ch12-assessment-crosswalk-2026-11-29/README.md): forty answer dispositions, supplemental rational algebra and native 12.10/12.8 reports pass twice, native checker passes. Source unchanged; manuscript markup/status clarified. Next full runtime evidence and Chapter11 obligations. All38 COV partial, none closed; broader acceptance open.

## V-337 checkpoint — full pinned exposure matching project runtime

[Evidence](full-runtime-project-2026-11-29/README.md):643/643 compiled,429/429 checks passed,644/644 required blobs verified at 5475d1e194add572c72fc880ac8bcbe65a9969e2; exact manifest verification twice. V335 newer assessment correction outside pin, V336 crosswalk retained. Next remaining Chapter11 numerical contracts and eventual fresh runtime. All38 COV partial, none closed; broader acceptance open.

## V-338 checkpoint — Chapter11 geometry context isolation

[Evidence](ch11-geometry-context-2026-11-29/README.md):7/15 baseline pass,8 caller-context failures;15/15 corrected twice. Explicit context in 11.4–11.6;21 chapter files compile,11 checks pass. COV-60 still partial; all38 COV partial, none closed. Next full pinned refresh including V335 and V338, then remaining numerical contracts. Broader acceptance open.

## V-339 checkpoint — 2.5 quadratic approximation context isolation

[Evidence](ch02-quadratic-context-2026-11-29/README.md):2/5 baseline pass,3 caller-context failures;5/5 corrected twice. Explicit context, exact classification unchanged;20 chapter files compile,10 checks pass,CLI. Full refresh at earlier V338 pin underway, excludes this change. Next remaining numerical contracts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-340 checkpoint — 1.2 representation lab context isolation

[Evidence](ch01-number-context-2026-11-29/README.md):3/6 baseline pass,3 caller-trap failures;6/6 corrected twice. Explicit local context and preserved caller state;27 native representation checks,408 allocation scenarios,16 invalid cases,CLI pass. Newer than full runtime pin. Next remaining numerical contracts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-341 checkpoint — full pinned geometry-context runtime

[Evidence](full-runtime-geometry-context-2026-11-29/README.md):643/643 compiled,429/429 checks passed,644/644 required blobs verified at b6cecc2cbfaff1ee2a9c057dab75ba4e468a0711; manifest verification twice. V339/V340 newer context fixes outside pin. Next remaining numerical contracts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-342 checkpoint — Chapter10 DefaultContext isolation

[Evidence](ch10-default-context-2026-11-29/README.md):5/10 baseline pass,5 default-context failures;10/10 corrected twice. Explicit contexts in 10.6/10.8; chapter runtime retained. Next similar DefaultContext contracts and fresh runtime. All38 COV partial, none closed; broader acceptance open.

## V-343 checkpoint — Chapter10 integral/engine DefaultContext isolation

[Evidence](ch10-integral-default-context-2026-11-29/README.md):9/15 baseline pass,6 default trap failures; initial correction import failure retained;15/15 corrected twice. Six files compile,3 check scripts pass. Full refresh at earlier V342 pin underway, excludes this change. Next Chapter8/9 DefaultContext follow-up and eventual full refresh. All38 COV partial, none closed; broader acceptance open.

## V-344 checkpoint — Chapter8 derivative/sensitivity DefaultContext isolation

[Evidence](ch08-default-context-2026-11-29/README.md):initial supplemental circle name failure retained;10/20 baseline pass,10 default trap/range failures;20/20 corrected twice,8 files compile,4 scripts pass. Explicit context; next Chapter9 DefaultContext and eventual runtime refresh. All38 COV partial, none closed; broader acceptance open.

## V-345 checkpoint — full pinned DefaultContext runtime

[Evidence](full-runtime-default-context-2026-11-29/README.md):643/643 compiled,429/429 scripts pass,644/644 blobs verified at 2b7dca0ae8224a1a5693d1854ca461d475fd586d; manifest/path verification twice. V343/V344 outside pin. Next Chapter9 DefaultContext numerical contracts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-346 checkpoint — Chapter9 sensitivity/Taylor DefaultContext isolation

[Evidence](ch09-sensitivity-default-context-2026-11-29/README.md):8/20 baseline pass,12 default trap/range failures;20/20 corrected twice,8 files compile,4 checks pass. Next 9.6–9.9 context contracts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-347 checkpoint — Chapter9 portfolio/scenario DefaultContext isolation

[Evidence](ch09-scenario-default-context-2026-11-29/README.md):9/20 baseline pass,11 inherited default failures;20/20 corrected twice,8 files compile,4 scripts pass. Next remaining Chapter18/19/20/21 default context contracts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-348 checkpoint — Chapter18 numerical DefaultContext isolation

[Evidence](ch18-default-context-2026-11-29/README.md):6/10 baseline pass,4 inherited traps;10/10 corrected twice,4 files compile,2 scripts pass. Next Chapter19/20/21 default contexts and eventual full refresh. All38 COV partial, none closed; broader acceptance open.

## V-349 checkpoint — full pinned sensitivity context runtime

[Evidence](full-runtime-sensitivity-context-2026-11-29/README.md):643/643 compiled,429/429 scripts pass,644/644 blobs verified at dbb1ea7abc8ea24c6a857ee114c0985bdc911a3a; manifest verification twice. V346–V348 newer and outside pin. Next Chapter19/20/21 DefaultContext and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-350 checkpoint — Chapter19/20 growth/boundary DefaultContext isolation

[Evidence](ch19-20-default-context-2026-11-29/README.md):9/20 baseline pass,11 inherited default failures;20/20 corrected twice,8 files compile,4 checks pass. Next Chapter21 default contexts and eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-351 checkpoint — Chapter21 application DefaultContext isolation

[Evidence](ch21-default-context-2026-11-29/README.md):8/15 baseline pass,7 inherited default failures;15/15 corrected twice,6 files compile,3 scripts pass. Next remaining Decimal template inventory and substantive numerical/report obligations; eventual refresh. All38 COV partial, none closed; broader acceptance open.

## V-352 checkpoint — Remaining section Decimal template context contracts

[Evidence](remaining-template-context-2026-11-29/README.md):7/15 baseline pass,8 default trap/range failures;15/15 corrected twice,6 files compile,3 scripts pass. Direct Context inventory211 section files,70 calls,0 missing core explicit settings; not a completeness claim. Next remaining substantive numerical/report obligations, fresh runtime after accumulated changes. All38 COV partial, none closed; broader acceptance open.

## V-353 checkpoint — full pinned scenario context runtime

[Evidence](full-runtime-scenario-context-2026-11-29/README.md):643/643 compiled,429/429 checks pass,644/644 blobs verified at e6919c6b86562eb31eccb5a8bdc00eae69d99ce3; manifest/path verification twice. V350–352 outside pin. Next substantive numerical/report obligations and eventual full refresh. All38 COV partial, none closed; broader acceptance open.

## V-354 checkpoint — Chapter13 rendered markup and link refresh

[Evidence](ch13-rendered-fence-2026-11-29/README.md):0/11 initial Pandoc GFM code-block checks pass;11/11 corrected twice (ten command blocks and architecture). [Relative-link refresh](manuscript-link-refresh-2026-11-29/README.md):2435/2435 selected occurrences exist across238 manuscript files,535 external occurrences excluded. Source unchanged. Next Chapter14/other escaped fences, broader G2 acceptance open. All38 COV partial, none closed.

## V-355 checkpoint — Chapters14–16 rendered commands

[Evidence](ch14-16-rendered-fences-2026-11-29/README.md):0/30 initial Pandoc GFM command-block checks pass;30/30 corrected twice. Selected local link regression2435/2435. Executable source unchanged. Next17/18 and other escaped chapter fences; G2 open. All38 COV partial, none closed; broader acceptance open.

## V-356 checkpoint — Chapters2/10/11/17/18/20 rendered fence repair

[Evidence](ch02-17-18-20-rendered-fences-2026-11-29/README.md):0/18 initial blocks render,18/18 corrected twice with exact original bodies/classes; source unchanged. Next remaining Chapters3–8 escaped blocks and broader G2. All38 COV partial, none closed; broader acceptance open.

## V-357 checkpoint — Chapters3–4 rendered fences

[Evidence](ch03-04-rendered-fences-2026-11-29/README.md):0/28 baseline blocks render;28/28 corrected twice across18 pages, exact original bodies retained. Source unchanged. Next Chapters5–8 escaped blocks and broader G2. All38 COV partial, none closed.

## V-358 checkpoint — incomplete full runtime attempt

[Evidence](full-runtime-context-attempt-2026-11-29/README.md):644 required blobs staged/verified; log reached100 scripts,0 failures, then execution session unavailable with no final runtime record. No full pass claimed; V353 remains latest complete run. Retry full pinned current executable tree; continue Chapters5–8 escaped fences independently. All38 COV partial, none closed; broader acceptance open.

## V-359 — Chapters 5–8 rendered fences

[Evidence](ch05-08-rendered-fences-2026-11-29/README.md): 39 pages, 40 original block bodies/labels, 0/40 baseline and 40/40 corrected twice via Pandoc GFM; 2435/2435 relative paths exist across 238 manuscript files. Next remaining escaped fences and rendered/navigation checks; full runtime refresh separate. All 38 COV remain partial, none closed.

## V-360 — Rendered link targets

[Evidence](rendered-link-targets-2026-11-29/README.md): 238 parsed pages, 2435/2435 relative targets present, 535 external occurrences excluded, no fragments. No edits needed. Next full runtime refresh and broader manuscript/acceptance review; all 38 COV partial, none closed.

## V-361 — Durable runtime checkpoint

[Evidence](full-runtime-resume-support-2026-11-29/README.md): pinned attempt reached 150 scripts with no recorded failures and 644 required blobs staged; no final result at checkpoint. Synthetic runner instrumentation verifies durable partial records. V353 remains latest complete full run; retry/finish full runtime, all 38 COV partial.

## V-362 — Complete full pinned runtime

[Evidence](full-runtime-final-context-2026-11-29/README.md): pin 87cc48db053a119ced4aabe27c3c3d0745a59b0b; 643/643 compiled, 429/429 scripts, 644 required blobs verified before/after and exact path sets confirmed. 455.04 s candidate Linux run. V358/V361 incomplete checkpoints retained; V362 latest full result. Next broader numerical/report/manuscript and acceptance gaps; all 38 COV partial, none closed.

## V-363 — Runtime and tracker navigation reconciliation

[Evidence](runtime-navigation-reconciliation-2026-11-30/README.md): V362 manifest unchanged for 644 blobs; two added validation-only scripts compile/run, current headers reconciled. No new full runtime or acceptance; all 38 COV partial. Next substantive numerical/report review.

## V-364 — Account report represented-input contract

[Evidence](ch21-report-input-representation-2026-11-30/README.md): 1/4 baseline, 4/4 corrected twice, 31 native methods and 29 account range predicates pass. Fraction JSON and converted-integer provenance corrected. COV90 remains partial; all 38 selected categories partial. Next broader report contracts; full runtime refresh when accumulated changes justify.

## V-365 — LP report complete expressions

[Evidence](ch17-lp-report-range-2026-11-30/README.md): expanded baseline 4/6; 6/6 corrected twice and native Section17.5 checker passed. Primal/dual report slacks and objectives range/cancellation corrected. Next vertex and certificate residual range; all 38 selected COV partial. Full runtime refresh after accumulated changes.

## V-366 — LP vertex and certificate range

[Evidence](ch17-lp-vertex-residual-2026-12-01/README.md): expanded baseline 2/5; 5/5 corrected twice and native Section17.5 checker passed. Exact vertex feasibility/order, certificate gap/products. Next full runtime refresh (accumulated changes), broader report review; all 38 selected COV partial.

## V-367 — Full runtime checkpoint (incomplete)

[Evidence](full-runtime-checkpoint-2026-12-01/README.md): pinned 4fcf79f0c984d3ce9456a4274ac4a87fe58bbb15, 646 required blobs verified before execution, 229/229 compiled and 146/146 scripts passed at retained checkpoint; final audit pending. Next resume remaining full runtime and then broader reports. All 38 selected COV partial, none closed.

## V-367 — Resumed runtime checkpoint

[Evidence](full-runtime-resumed-checkpoint-2026-12-01/README.md): 249/249 cumulative compilations, 166/166 cumulative script passes, 646 pinned blobs staged and verified; no failures. Resume remaining runtime and final audit before broader report review. All 38 COV partial.

## V-367 — Second resumed runtime checkpoint

[Evidence](full-runtime-resumed2-checkpoint-2026-12-01/README.md): 261/261 cumulative compilations, 178/178 cumulative script passes, 646 pinned blobs verified before execution. No failures. Next remaining runtime and final audit; all 38 COV partial.

## V-367 — Final runtime evidence

[Verified manifest and results](full-runtime-v367-final/README.md): 645 files compiled, 429 scripts passed, 646 pinned blobs verified before/after final segment. Supersedes V-367 partial counts. Next broader report review; 38 COV partial, none closed.


## V-368 — Section 21.7 scenario report contract

[Evidence](ch21-scenario-report-contract-2026-12-02/README.md): baseline 4/9 with five omitted-field failures; corrected 9/9 twice and four native scripts pass. Model version and numerical limitations now match the manuscript report contract. COV-90 remains partial; all 38 selected categories partial, none closed. Next integrated report provenance/limitations.


## V-369 — Section 21.9 integrated report provenance and limitations

[Evidence](ch21-integrated-report-contract-2026-12-02/README.md): baseline 4/11 with seven disclosure failures retained; corrected 11/11 twice and all 19 Chapter 21 scripts pass. Added schema version, five component conventions, external evidence-provenance policy and binary64/single-step limits while preserving pending states. Next integrated diagnostics/tolerance provenance. COV-90 and all 38 selected categories remain partial; none closed.


## V-370 — Section 21.9 integrated diagnostic and tolerance provenance

[Evidence](ch21-integrated-diagnostic-policy-2026-12-02/README.md): baseline 2/10 with eight policy failures retained; corrected 10/10 twice and all 19 Chapter 21 scripts pass. Added component-specific diagnostic methods, parameters, residual identities, thresholds and explicit no-gate states without changing results. Next another report contract or accumulated-change full runtime refresh. COV-90 and all 38 selected categories remain partial; none closed.


## V-371 — Full pinned runtime after V-368–V-370

[Evidence](full-runtime-v371-2026-12-02/README.md): pin `5798f5820baacaa7ff55bac3378a1e6dddbf7e2d`; 651/651 Python paths compiled, 429/429 discovered scripts passed, and 652/652 required source/fixture blobs verified before/after with exact path sets. Candidate Linux only. Next substantive report/manuscript obligations. All 38 selected COV categories remain partial, none closed.


## V-372 — Section 21.9 integrated component-unit contract

[Evidence](ch21-integrated-units-2026-12-02/README.md): baseline 2/12 with ten missing-unit failures retained; corrected 12/12 twice and all 19 Chapter 21 scripts pass. Added explicit cash, sensitivity, replication, allocation and account unit registries without changing results or pending states. Next substantive report/manuscript obligation. COV-90 and all 38 selected categories remain partial; none closed.


## V-373 — Section 21.9 integrated component assumptions

[Evidence](ch21-integrated-assumptions-2026-12-02/README.md): baseline 2/12 with ten missing-assumption failures retained; corrected 12/12 twice and all 19 Chapter 21 scripts pass. Added explicit cash-flow, sensitivity, replication, allocation and account assumption registries without changing results or pending states. Next substantive report/manuscript obligation. COV-90 and all 38 selected categories remain partial; none closed.


## V-374 — Section 21.9 integrated component exclusions

[Evidence](ch21-integrated-exclusions-2026-12-02/README.md): baseline 2/12 with ten missing structured-exclusion failures retained; corrected 12/12 twice and all 19 Chapter 21 scripts pass. Added component-specific cash-flow, sensitivity, replication, allocation and account exclusions without changing results or pending states. Next substantive report/manuscript obligation. COV-90 and all 38 selected categories remain partial; none closed.


## V-375 — Section 21.9 integrated component methods

[Evidence](ch21-integrated-methods-2026-12-02/README.md): baseline 2/12 with ten missing-method/formula failures retained; corrected 12/12 twice and all 19 Chapter 21 scripts pass. Added component-specific cash-flow, sensitivity, replication, allocation and account method/formula identifiers without changing results or pending states. Next substantive report/manuscript obligation. COV-90 and all 38 selected categories remain partial; none closed.

## V-376 — Section 21.9 component input/output contracts

[Evidence](ch21-integrated-io-contracts-2026-12-02/README.md): baseline 2/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. Required input/output field registries now cover cash flow, sensitivity, replication, allocation and account. This advances COV-90 but does not close it; all 38 selected categories remain partial. Next substantive report/manuscript obligation and later accumulated-change runtime refresh.

## V-377 — Section 21.9 component error contracts

[Evidence](ch21-integrated-error-contracts-2026-12-02/README.md): retained baseline 2/12; corrected and repeat 12/12; all 19 Chapter 21 scripts pass. Component-specific propagated failure descriptions advance COV-90 but do not establish exhaustive failure coverage. All 38 selected categories remain partial, none closed. Next substantive report/manuscript obligation and later runtime refresh.

## V-378 — Section 21.9 independent benchmark registry

[Evidence](ch21-integrated-benchmarks-2026-12-02/README.md): retained baseline 2/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. Expected analytic values and derivations are separated from computed payloads, with an exact rational allocation objective. This advances COV-90 without closing it; all 38 selected categories remain partial. Next substantive report/manuscript obligation and later runtime refresh.

## V-379 — Full pinned runtime after V-372–V-378

[Evidence](full-runtime-v379-2026-12-03/README.md): 666/666 compiled, 429/429 scripts passed and 667/667 pinned blobs verified before/after at `ddfb407a892e39be267accadf911eb12da65da46`; exact manifest/path sets independently verified twice. This closes the accumulated-runtime-refresh obligation only. COV-90 and all 38 selected categories remain partial, none closed; broader review and acceptance remain open.

## V-380 — Section 21.9 benchmark comparison policy

[Evidence](ch21-benchmark-comparison-policy-2026-12-03/README.md): baseline 2/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. The fixed-example comparison methods and tolerance provenance are explicit, but broader numerical-policy review, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-379 remains latest full runtime.

## V-381 — Section 21.9 component model identity

[Evidence](ch21-component-model-identity-2026-12-03/README.md): baseline 2/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. Fixed-component module/callable/interface labels are explicit, but cryptographic source identity, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-379 remains latest full runtime.

## V-382 — Section 21.9 deterministic serialization contract

[Evidence](ch21-serialization-contract-2026-12-03/README.md): baseline 5/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. Candidate-Linux CLI serialization is explicit and byte-checked, while cross-platform behavior, stable wire compatibility, independent review and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-379 remains latest full runtime.

## V-383 — Full pinned runtime after V-380–V-382

[Evidence](full-runtime-v383-2026-12-03/README.md): 673/673 compiled, 429/429 scripts passed and 674/674 pinned blobs verified before/after at `7f17e881cd3374c2a4d000db277f125026cbc772`; exact manifest/path sets independently verified twice. This closes the accumulated-runtime-refresh obligation only. COV-90 and all 38 selected categories remain partial, none closed; broader review and acceptance remain open.

## V-384 — Section 21.9 schema compatibility policy

[Evidence](ch21-schema-compatibility-2026-12-03/README.md): baseline 2/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. Top-level version/field/status compatibility is executable, while nested schema migration, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-383 remains latest full runtime.

## V-385 — Section 21.9 nested component contracts

[Evidence](ch21-nested-contracts-2026-12-03/README.md): baseline 2/12 and corrected 12/12 twice; all 19 Chapter 21 scripts pass. Declared component input/output field presence is executable, while nested type/value validation, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-383 remains latest full runtime.

## V-386 — Section 21.9 nested type and value contracts

[Evidence](ch21-nested-value-contracts-2026-12-03/README.md): baseline 2/13 and corrected 13/13 twice; four files compile and all 19 Chapter 21 scripts pass. The fixed component payloads reject boolean/nonfinite numerics, malformed declared shapes, negative selected bounds, empty text and wrong mapping types. General schema migration, exhaustive semantics, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-383 remains latest full runtime.

## V-387 — Section 21.9 cross-field semantic consistency

[Evidence](ch21-cross-field-semantics-2026-12-03/README.md): baseline 2/13 and corrected 13/13 twice; four files compile and all 19 Chapter 21 scripts pass. Fixed represented inputs reconcile to component outputs and diagnostics, while broader model validity, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-383 remains latest full runtime. Next fresh pinned runtime after V-384–V-387.

## V-388 — Full pinned runtime after V-384–V-387

[Evidence](full-runtime-v388-2026-12-03/README.md): 681/681 compiled, 429/429 scripts passed and 682/682 pinned blobs verified before/after at `377c6a08183ed174c84604a6fb37e78ce35395e1`; exact manifest/path sets independently verified twice. This closes the accumulated-runtime-refresh obligation only. COV-90 and all 38 selected categories remain partial, none closed; broader review and acceptance remain open.

## V-389 — Section 21.9 schema migration contract

[Evidence](ch21-schema-migration-2026-12-03/README.md): baseline 1/13 and corrected 13/13 twice; four files compile and all 19 Chapter 21 scripts pass. A bounded v0-to-v1 rename path is executable with provenance and ambiguity rejection, while general history/future compatibility, independent review, supported platforms and acceptance remain open. COV-90 and all 38 selected categories remain partial, none closed; V-388 remains latest full runtime.

V-390: v0 migration now rejects a pre-existing migration_provenance field before it can lose caller data. Ordinary migration retains the 1600 zero-rate result. Next review nested extension preservation. V-388 remains latest full runtime; 38 categories partial, none closed. [Evidence](migration-field-loss/README.md)

V-391 [nested extension check](migration-nested-extensions/review.py) at 0efc2d0: account extension survives migration without aliasing; balance 1600. Scoped pass only. Next nontrivial replication residual. Coverage classifications unchanged.

V-392 [replication residual](replication-residual/review.py), base 8221aaf: report validator previously rejected the solver’s correct half-unit residual after intermediate rounding. Corrected check accepts 0.5 and rejects zero. Next: determinant screen boundary in report semantics. V-388 latest full; 38 categories partial.

V-393 [determinant screen](determinant-gate/review.py), base f69e000: corrected acceptance at the exact threshold and rejection of valid negative determinants. Six signed boundary cases passed twice; 19 Chapter 21 scripts passed. Next: refresh full-book runtime after accumulated report changes. V-388 remains latest full runtime; 38 categories partial, none closed.

V-394 [full pinned runtime](full-runtime-v394/README.md) supersedes V-388: 688 compilations, 429 check/test scripts passed, all 689 source/fixture blobs verified before and after; four recent review scripts passed separately. All 38 COV categories remain partial. Next: verify the replication screening threshold agrees between report diagnostics and component output.

V-395 [replication diagnostic threshold](replication-policy-threshold/review.py), base 85feb9b9ee3a74373326f0374e7e0f2f41cf3a75: semantic validation now requires the policy copy to exactly equal the component threshold. Matching 1/8 passes, seven inconsistent or missing values reject; signed determinant regression and 19 Chapter 21 scripts pass. Next: cross-check allocation feasibility tolerance against its diagnostic policy. V-394 latest full runtime; 38 categories partial, none closed.

V-396 [allocation tolerance agreement](allocation-policy-tolerance/review.py), base 4e9638463061762e053e0203a08caffe42f01d27: a one-ULP mismatch previously passed. Source and policy copies must be matching finite nonnegative numbers, excluding bool. Eleven cases passed twice; 19 Chapter 21 check scripts passed. Next: verify allocation feasible flag against represented constraint residuals. V-394 latest full runtime; 38 categories partial, none closed.

V-397 [allocation feasibility](allocation-feasibility/review.py), base 048dd1e421ce4804ed01dc84c4f0337105f6989b: report validation now recomputes the exact represented weight-sum error and long-only violation and checks the Boolean feasibility flag at the inclusive tolerance boundary. Three boundary reports and twelve mutations checked twice; 19 Chapter 21 scripts passed. Next: check the stationary-weight and objective oracles for cancellation-sensitive targets. V-394 latest full runtime; 38 categories partial, none closed.

V-398 [allocation cancellation](allocation-cancellation/review.py), base 0a516d61d691c1ec15c5c54c7fe0edd374bb00cf: exact represented-target arithmetic restores half weights and correctly rounded objectives for two large symmetric targets. Altered objectives rejected; scoped cases repeated, prior feasibility check and 19 Chapter 21 scripts passed. Next: assess account endpoint oracle for small nonzero rates. V-394 latest full; all 38 categories partial.

V-399 [small-rate endpoint](account-small-rate/review.py), base 514be228bc703a28beb69d0265a5fe63d9c2310c: report validation rounded the signed rate-time product to zero and lost the 100-unit flow contribution. It now checks the model transition; an independent integral bound verifies the 1100 endpoint for both signs. Both missing-flow reports reject; scoped probe passed twice and 19 Chapter 21 scripts passed. Next: check endpoint sign for balances rounding to negative zero. V-394 latest full runtime; 38 categories partial, none closed.

V-400 [signed-zero endpoints](account-signed-zero/review.py), base 5213af1513803f239073043bfa159e1013604ae6: previously an opposite-signed zero passed semantic validation. For expected zero the account report now requires exact zero and matching sign. Two analytical endpoints and four mutations passed twice, small-rate regression and 19 Chapter 21 scripts passed. Next: test nonzero subnormal endpoints against substituted zero. V-394 latest full runtime; 38 categories partial, none closed.

V-401 [nonzero subnormal endpoint](account-nonzero-subnormal/review.py), base b8afa9bc5656e2909660f27abfde254e29e7d347: absolute tolerance admitted zero in place of a representable nonzero balance. Subnormal expected endpoints now require exact agreement. Two analytical endpoints and ten substitutions checked twice; signed-zero regression and 19 Chapter 21 scripts passed. Next: refresh full pinned runtime following V-395–401. V-394 remains latest full; 38 categories partial, none closed.

V-402 [V-402](full-runtime-v402/README.md): 697/697 Python files compiled, 429/429 check/test scripts passed; all 698 required blobs matched before and after execution. Seven recent review scripts replayed separately. Section 21.9 now distinguishes account model reuse from independent benchmarks. Next: compare the Chapter 21.10 assessment prompts with the linked reference solutions and actual executable examples. No independent or release acceptance.

V-403 [21.10 assessment crosswalk](assessment-21-10-crosswalk/README.md): all 58 answer numbers and 12 lab steps mapped; native 12-test command passed. Q36 now distinguishes exact decimals from the represented residual; Q56 quantifies the convention error. Next inspect Q55–57 report/finding/decision deliverables. V-402 latest full runtime; all 38 categories partial.

V-404 [Q55–57 worked submission](assessment-decision-example/README.md): actual five-component report, wrong-convention demonstration and corrected input, explicit hold decision; 12 native tests passed and separate numerical/replay check passed twice. No reviewer action. Next: assess Q48–51 independent known values, metamorphic assumptions and tolerance units against deliberately faulty outputs. V-402 latest full runtime; all 38 categories partial.

V-405 [Q48–51 negative controls](assessment-oracle-controls/README.md): known-value and same-date split checks separated correct source, zero, undiscounted and per-row-fee variants; near-zero and large-scale comparisons verified the declared tolerance units. Two scoped runs and 12 native tests passed; no implementation defect inferred. Next: check Q21–28 derivative/Taylor claims, including signed approximation errors and negative cash flow. V-402 latest full runtime; 38 categories partial.

V-406 [Q21–28 sensitivity checks](assessment-sensitivity-errors/review.py), source 4faaa0547fcc03040092851eaec33b17bf3cfc46: checked analytic signs, basis-point change, Taylor values and signed errors for both cash-flow signs, step halving and rejection of collapsed perturbations. Two scoped runs and 12 native tests passed. Clarified the sign convention in the answer. Next: assess Q29–34 residual versus solution error with an ill-conditioned two-state example. V-402 latest full runtime; 38 categories partial.

V-407 [Q29–34 replication error](assessment-replication-error/review.py), source 4b04a00dee6aab2f3b1cbce96a7bb540dc62fbc5: Section 21.05 reproduced positions, residuals, cost and singular rejection. Exact row subtraction distinguished consistency and showed a one-unit position error for a residual norm of 2^-24. Two scoped passes and 12 native Chapter 21 assessment tests passed. Next: check Q35–40 feasibility versus objective optimality at both constraint endpoints. V-402 remains latest full runtime; no chapter runtime code changed; all 38 categories remain partial.

V-408 [Q35–40 endpoint controls](assessment-replication-error/check_endpoints.py), source 19b24626ab3b0f04829368db2c9c60ccbc19f366: Section 21.06 reproduced both boundary optima and one interior optimum; 15 feasible candidate comparisons matched independently expanded objective differences. Twelve native assessment tests passed. Next: assess Q41–47 numerical and interpretation contracts. V-402 remains latest full runtime; 38 categories partial.

V-409 [Q41–47 account paths](assessment-depletion/review.py), source c59967bb29eb3357d4a974293d1c1f8388c03f83: verified growth with and without flow, zero-rate accumulation, first crossing at 5/3 years analytically and source values on either side. The unconstrained -20 endpoint masks 20 units of unpaid withdrawals if merely displayed as zero. Twelve native assessment tests passed. Next: review assessment items after Q51 against their stated evidence obligations. V-402 latest full run; 38 categories partial.

V-410 [Q54/Q58 random cash flows](assessment-random-cash-flow/review.py), base 56db2ea694aff6f5368311fe9d4358c8083e2680: supplemental exact enumeration. Identical marginals under two dependence assumptions gave expected option payoffs 1/2 and 0; seed replay cannot select a model or pricing measure. Twelve native assessment tests passed. Q55–57 covered in V-404. Next: audit Q52–53 reproducibility fields and status distinctions against a retained run record. V-402 latest full runtime; 38 COV partial.

V-411 [Q52–53 retained record audit](assessment-run-record/README.md): inspected 429 historical script records against the 698-entry manifest. Timestamp, dirty state and dependency inventory are not explicit in runtime JSON. Next: implement prospective provenance capture and test it on a scoped run before the next full refresh. V-402 remains latest full execution; 38 COV partial.

V-412 [prospective scoped record](assessment-run-record/scoped-run.json) and [capture command](assessment-run-record/capture.py): exact Q54/Q58 replay exited zero, input hash matched the pinned Git content. Captured UTC bounds, dirty status, interpreter and stdlib-only dependency scope before execution. No retrospective completion of V-402 fields. Next: extend capture to a dependency-bearing native checker and verify its version inventory. V-402 latest full run; 38 COV partial.

V-413 [dependency record](assessment-run-record/dependency-run.json) and [runner](assessment-run-record/check_dependency.py), pin 2cab0e7b88dcc7fee521852c91cdd86dfa2fa306: static imports in chapter-*/code/*.py showed no external package candidate. Kept native Section 21.05 unchanged: 12 tests passed. Separate NumPy oracle and native solver matched hand-derived positions (1,2); installed metadata and loaded NumPy both 2.3.5. This checks version capture for the supplement only, not a native dependency or complete environment lock. Next: capture full-runtime manifest discovery and dependency scope before execution. V-402 remains latest full run; 38 COV partial.

V-414 [pre-execution manifest](runtime-preflight/manifest.json) and [discovery script](runtime-preflight/discover.py): pin 529bc69d0be162b5a037f0b2a40fca77dae76d4a yields 711 Python files, 431 named scripts, 712 required blobs; NumPy is the sole static external candidate. These are inventory counts, not passes. The discovered check_dependency.py requires Git checkout context as well as NumPy, so the old Python-only staging directory is insufficient. Next: run the refreshed inventory in a detached checkout with provenance and pre/post input verification. V-402 remains the latest full execution; all 38 COV partial.

V-415 [full runtime and limits](full-runtime-v415/README.md): at 6d60a6e7c0adf0fe6a7089132c503d69843f828b, 712 files compiled, 431/431 scripts passed, all 713 required blobs verified before/after. Independent path enumeration matched retained outcomes. Next: reconcile supplemental assessment scripts outside routine discovery. All 38 coverage categories remain partial.

V-416 [assessment supplement](supplement-v416/result.json) and [replay](supplement-v416/replay.py): all 11 assessment-directory Python paths matched V-415 manifest blobs in a clean detached checkout at 6d60a6e7c0adf0fe6a7089132c503d69843f828b. Two already had routine passes; all nine remaining entry points exited zero, including one capture wrapper that internally re-executes a review. These are supplemental script outcomes, not nine additional independent methods. Next: reconcile earlier chapter validation scripts outside assessment directories, selecting substantive non-discovered checks by scope. V-415 latest full run; all 38 COV partial.

V-417 [Section 11.3 supplemental replay](supplement-v417/README.md): 25 supplemental predicates passed at V-415 pin, including the 250 net/650 gross short portfolio oracle. Nested native checker already counted in V-415. Next: inventory Chapter 12–14 supplemental evidence outside routine discovery and select an outstanding contract. V-415 latest full run; all 38 COV partial.

V-418 [inventory](supplement-v418/inventory.txt) of 24 .py or review.txt files under validation/ch12*, ch13*, ch14* at 4f077b92b9dc05cc397a870e3e95c65991eca703 (directory-name scope, not all evidence). Ran python -B on ch12-condition-arithmetic-2026-11-29/review.txt and ch12-perturbation-arithmetic-2026-11-29/review.txt: [9 condition/solve and 6 perturbation cases passed](supplement-v418/replay.log), including exact rational residuals, shifts lost to rounding, and nonrepresentable changes. Text-named scripts excluded from routine discovery. Next: inventory Chapter 13/14 evidence by source references rather than directory prefix, and test an uncovered numerical boundary. V-415 latest full run; 38 COV partial.

V-419 [Section 14.3 cancellation oracle](quadratic-cancellation/review.py), base b5a3ba217816fff74e9025bd7fd9a94f0ee39915: [reference inventory](quadratic-cancellation/source-references.txt) searches validation Markdown/Python/text for Chapter 13/14 code paths or module names. Rank-one negative quadratic polynomial returned zero for exact -1 while the matrix expression returned -1 ([baseline](quadratic-cancellation/baseline.log)). Evaluate both expressions on exact represented inputs before rounding outputs. Six boundary cases passed twice; all 20 Chapter 14 check scripts passed. Next: check Section 14.3 output-range/underflow policy against manuscript. V-415 remains latest full run on earlier source; all 38 COV partial.

V-420 [Section 14.3 output range](quadratic-cancellation/range.py), base 4ee293669ad33f576c2d0cfb98d93c533042eb2f: smallest subnormal of either sign preserved; its quarter rounds to the corresponding signed zero in both quadratic fields. Unrepresentable Hessian rejected despite zero scalar value. Manuscript now documents field rounding and whole-report rejection. Prior cancellation oracle and native section checker passed. Next: verify gradient/Hessian directional identities on mixed-sign inputs. V-415 latest full run on earlier source; 38 COV partial.

V-421 [mixed-sign directional identities](quadratic-cancellation/directional.py), source 3be9fc0e6213f8d87967cc38bce7bfd3c0d6b336: eight point/direction pairs for an indefinite quadratic matched independently expanded first and second coefficients and centered differences on exact binary fractions. Native Section 14.3 checks passed. Next: verify the Section 14.4 classification at an exactly zero eigenvalue and adjacent representable signs against its stated tolerance. V-415 latest full run; all 38 COV partial.

V-422 [Section 14.4 absolute zero band](definiteness-boundary/review.py), source dc90b7e742167eb20883450e88336e3f34c9e147: diagonal spectrum (1,d) verified at zero, the smallest positive/negative binary64 values and both sides of ±2^-20. Equality belongs to the zero band; signs outside it distinguish definite from indefinite. Native section checker passed. Next: compare tolerance classification under simultaneous matrix/tolerance scaling for non-diagonal matrices. V-415 latest full run; 38 COV partial.

V-423 [non-diagonal scaling](definiteness-boundary/scaling.py), source 2515c72442e2a8f78e9c4bab0087a32644bd601d: 27 Section 14.4 cases at scales 2^-250, 1 and 2^250 matched the exact a+b/a-b spectra and tolerance labels. Covered definite and indefinite inputs, equality and the adjacent lower threshold, and both eigenvalues within the band. Native section checker passed. Next: compare classification with the Chapter 14 spectral report for the same indefinite input and tolerance convention. V-415 latest full run; 38 COV partial.

V-424 [classifier/report comparison](definiteness-boundary/report.py), source 19b4ed3549f4a78f56808db8dc8e4091e39a2722: Sections 14.2/14.4 retained raw spectrum (3,-1), determinant -3 and trace 2 across four classification tolerances. Compared against analytic eigenvectors, reconstructed entries and expected labels; two native regressions passed. Next: compare Section 14.2 matrix application and Section 14.3 quadratic form at cancellation boundaries. V-415 latest full run; all 38 COV partial.

V-425 [matrix application cancellation](quadratic-cancellation/application.py), base 8cf4c2511f62546df310690bfb9c2fc9c4b0b5b5: [initial failure](quadratic-cancellation/apply-baseline.log) gave 67108864 instead of -1. Section 14.2 now accumulates represented products exactly before rounding reported fields, preserving general matrix support. Both signed rank-one oracles passed twice against 14.2/14.3; all 20 Chapter 14 scripts passed. Next: refresh pinned full-book runtime after the 14.2/14.3 source changes. V-415 latest full run; 38 COV partial.

V-426 [full runtime](full-runtime-v426/README.md), source a0e84f7288d4110b9bca1807a31aaab6b533af09: 722 Python files compiled, 431/431 discovered scripts passed, all 723 required blobs verified before/after, clean checkout after execution. Seven additional Chapter 14 scripts passed separately. Next: compare the Chapter 14.2 apply overflow and non-symmetric input contract against its manuscript and native examples. All 38 COV categories remain partial.

V-427 [Section 14.2 application contract](quadratic-cancellation/apply_contract.py), base 9e2d19316ea34570a5f228f02313d300794997a3: asymmetric product (-3,-4) and scalar -2 matched hand arithmetic; spectral decomposition rejected that input. Component overflow with exact zero scalar and scalar-only overflow both rejected; max-finite boundary passed. Manuscript distinguishes the domains and whole-report overflow rule. Two scoped passes and native section checker passed. Next: verify consistency of underflow rounding for reported product versus independently rounded scalar. V-426 latest full run; 38 COV partial.

V-428 [independent rounding](quadratic-cancellation/apply_underflow.py), source 1a5ff1fabe8c766a553cb1b25788091a28584a83: exact half-subnormal product rounded to signed zero while the scalar remained one signed subnormal; converse case retained the product and rounded the scalar to signed zero. Both signs passed twice and native 14.2 checker passed. Next: check the manuscript reconstruction diagnostic against an asymmetric rounding-error fixture. V-426 latest full run; 38 COV partial.

V-429 [reconstruction norm](quadratic-cancellation/reconstruction.py), source a8da7af75ec8de98988ec2d3f8058d037161fc54: high-precision four-entry oracle agreed on two symmetric inputs with asymmetric reconstruction errors on this runtime. Mirroring the lower triangle falsely gave zero on one fixture; clarified manuscript diagnostic. Two scoped passes and native spectral range regression passed. Next: check reconstruction tolerance decisions under uniform input scaling against explicitly stated absolute and relative rules. V-426 latest full run; 38 COV partial.

[Scaled reconstruction budgets](quadratic-cancellation/reconstruction_scaling.py), source 3b7b320d6095b32d25be5e891aaa61089350c3d5. For three binary scalings of [[1,2],[2,5]], compared the chapter diagnostic with exact squared residuals from all four returned entries and exact squared input norm. The absolute budget passed at scales 2^-20 and 1 but failed at 2^20; relative budgets 2^-52 and 2^-58 respectively passed and failed at every scale on this runtime. [Observed output](quadratic-cancellation/reconstruction-scaling.log). Illustrative budgets only. Next: zero input and the transition between absolute and relative budgets. V-426 remains latest full run; 38 COV categories partial, none closed here.

[Zero and mixed tolerance crossover](quadratic-cancellation/reconstruction_scaling.py), base 7902807c5a6f093646d5e165619934f484c6b723: chapter decomposition exactly reconstructed four diagonal fixtures including zero. For scales 0, 0.5, 1, 2 the exact norm is five times scale; illustrative mixed budgets in units of 2^-52 were 5, 5, 5, 10. No division by zero; adjacent float above each budget excluded. Scoped pass only. Next: validate mixed-budget decisions on nondiagonal inputs with nonzero residual on either side of the crossover. Coverage categories unchanged.

[Mixed tolerance on nondiagonal inputs](quadratic-cancellation/reconstruction_scaling.py), chapter source 1c4276368d13be65d20f1443383a3f02a306b9b1. With absolute floor 2^-52 and relative factor 2^-55, scale 0.5 passed under the absolute floor and scale 2 failed under the relative budget. Both residuals were nonzero; exact rational squared-entry sums independently confirmed both decisions. [Output](quadratic-cancellation/mixed-budget.log). Illustrative policy, scoped runtime only. Next: examine how the manuscript explains tolerance selection versus the reported raw norm. No category closed.

Section 14.2 [reconstruction guidance](../chapter-14/14.02-symmetric-matrices-and-spectral-decomposition.md), reviewed at 44c0b3170766944f7d53ca1d1f181c3ca9cf1bfe: clarified diagnostic units, inclusive mixed budget and zero-input policy, consistent with [prior mixed-budget execution](quadratic-cancellation/mixed-budget.log). Manuscript review only. Next: compare section 14.8's implemented acceptance rule with its own stated policy. No new full run or COV closure.

[Section 14.8 acceptance boundaries](quadratic-cancellation/reference_budget.py), source 7161bd8cee9c2087e1c5a76332dece5a4b7b3002: native reference run and four zero/nonzero comparisons passed ([output](quadratic-cancellation/reference-budget.log)). Manuscript now identifies both checker tolerances and their fixed-fixture scope. Next: review section 14.9 project reporting against these fixture-specific acceptance limits. No full run or coverage closure.

[Section 14.9 project report](quadratic-cancellation/project_report_budget.py), source 59edbb47ea2c41881879f0c73fe017c7a0be4474. Native reference checks and emitted JSON agree: loss 4, bound squared 32, both review flags false ([output](quadratic-cancellation/project-report-budget.log)). Clarified scalar fixture tolerance versus exposure-loss inequality. Next: compare the section 14.10 assessment report with these project semantics. Scoped run only; no coverage closure.

[Sections 14.9/14.10 report semantics](quadratic-cancellation/assessment_report_semantics.py), source d455292dc730f131fbacc61fca79b3813d23769c. Both actual JSON reports agree with the matrix/position oracle: unreachable target component 5 (objective 12.5), matrix error 2, retained energy 16/20; project exposure loss 4 at the selected position. Native assessment and cross-report checks passed ([output](quadratic-cancellation/assessment-report.log)). Next: compare residual sign conventions at the Chapter 13 least-squares to Chapter 14 handoff. Scoped only; no category closed.

[QR/SVD residual handoff](quadratic-cancellation/residual_handoff.py), source 0279d20640336f7574b58324a9ca751169b203d1: reordered Chapter 13 target labels and positional Chapter 14 targets produce target-minus-achieved Z components -5, 0, 5. Objectives 12.5, 0, 12.5 independently follow from the zero third exposure row ([execution](quadratic-cancellation/residual-handoff.log)). Next: compare minimum-norm positions and residuals when a direction is lost and distinguish QR rank rejection from restricted SVD behavior. Scoped only; no category closed.

[Rank-loss handoff](quadratic-cancellation/residual_handoff.py), source 8119ac95cfae11a460afe68caa2f9e8efe536a49: QR explicitly rejected each zero-column matrix. Restricted SVD produced the minimum-norm positions by zeroing each unconstrained coordinate, with objectives 30.5, 44.5 and 62.5 matching the omitted target components ([run](quadratic-cancellation/rank-loss-handoff.log)). Exact zeros only. Next: separate tolerance-truncated directions from exact rank loss in reported conditioning and positions. No full run or COV closure.

[Truncated direction](quadratic-cancellation/residual_handoff.py), source c238016359312ad67efcc098b8bd670a33ccb71c. With singular values 4 and 1/1024 the original condition is 4096 throughout. At the adjacent lower cutoff the second position is -6144; at equality and just above it is zero, raising the objective from 12.5 to 30.5. [Source run](quadratic-cancellation/truncated-direction.log). Next: check how changing matrix units affects absolute SVD versus relative QR thresholds. Scoped only; no COV closure.

[Rank decisions under unit conversion](quadratic-cancellation/residual_handoff.py), base f50bb4eca90e4605be8758f7e0915f0a7d4084ec. Scaling both exposure map and target by 0.5 or 2 preserved QR positions (2,-6) at relative tolerance 1/8. Keeping the SVD absolute cutoff fixed at 1 changed rank from 1 to 2; converting that cutoff with the data preserved rank 1, positions (2,0) and correspondingly scaled signed residuals ([output](quadratic-cancellation/rank-units.log)). Next: check how the Chapter 14.6 manuscript describes cutoff units and the untruncated condition number. No full run or COV closure.

[Section 14.6 cutoff guidance](../chapter-14/14.06-singular-value-decomposition.md), source 612b0874082eccd539ca04eb5479f471e9040679: clarified strict cutoff, exposure units, original-condition ratio, and JSON null for exact rank loss. Native reference checker and [QR/SVD comparisons](quadratic-cancellation/cutoff-guidance.log) passed. Next: check the section 14.6 lab acceptance text against its rank-deficient deliverable. Scoped only; no COV closure.

[Section 14.6 lab](../chapter-14/14.06-singular-value-decomposition.md), base 274f079caded9c9d0df4742cb520a80fa3ee7ca6: prompt required the zero-column case but acceptance only specified full rank. Added the minimum-norm argument, signed residual, objective and null condition field; [CLI checker](quadratic-cancellation/deficient_lab_report.py) and [output](quadratic-cancellation/deficient-lab.log) verify the published report. Next: review section 14.7 low-rank lab acceptance for repeated singular values and nonunique optimal directions. Scoped only, no category closure.

[Section 14.7 tie acceptance](../chapter-14/14.07-low-rank-approximation.md), base f062cfffae632dc3480e853a198a845ea89e85b4. Added worked tie criterion distinguishing deterministic first-coordinate output from an equally optimal rotated rank-one projection. [Checker](quadratic-cancellation/tied-directions.py) compared the source result with the rotated candidate: both residuals rank one with squared norm 4 and retained energy 4/8 ([run](quadratic-cancellation/tied-directions.log)). Next: compare exposure losses on selected portfolios despite equal optimal errors. Scoped only; no COV closure.

[Tied portfolio directions](quadratic-cancellation/tied-directions.py), base 93a15b19b8587de537bdf822e52edcd92f8e2044: used the source coordinate approximation and supplemental rotated optimum for three portfolios. Coordinate compression preserves (1,0) exposure; rotated compression preserves (1,1) exposure and reaches its norm bound at (1,-1). All signed loss vectors and squared bounds passed ([output](quadratic-cancellation/portfolio-directions.log)). Next: test near-tied spectra for a change of selected direction and continuity of optimal error. Scoped only; no COV closure.

[Adjacent singular values](quadratic-cancellation/tied-directions.py), base 045346c7acd5638895ea6586a6552f81503111b6. Perturbed the second magnitude one representable step either side of 2. Axis zero retained below and at equality, axis one above; both optimal error norms matched the smaller magnitude in every case ([output](quadratic-cancellation/near-tie.log)). Restricted diagonal helper only. Next: compare retained-energy changes against an exact rational oracle at this boundary. No COV closure.

[Exact retained-energy oracle](quadratic-cancellation/tied-directions.py), base f212b03456e7c886ef9fbe5ad99d56942da7dc97. Independently evaluated max(4,b²)/(4+b²) as a rational at 2 and both adjacent floats. Source output matched the nearest binary64 value in all three observed cases: exactly 0.5 at equality, 0.5000000000000001 to either side ([exact fractions and output](quadratic-cancellation/retained-near-tie.log)). Next: check scale invariance at tiny nonzero magnitudes where direct squaring can underflow. Scoped only; no COV closure.

[Section 14.7 tiny energy](quadratic-cancellation/energy-underflow.py), base 9ae48a18bb33f42edad2c1d2e5016da34e4d450d. Squaring tiny nonzero magnitudes gave zero total and null retained fraction ([initial failure](quadratic-cancellation/energy-underflow-before.log)). Normalize tiny magnitudes before forming squared-energy ratios. Four scales including the smallest positive binary64, ranks 0–2: expected 0, 4/5 and 1; zero matrix remains null. Near-tie and native 14.7–14.10 regressions passed ([rerun](quadratic-cancellation/energy-underflow-after.log)). Next: refresh full-book runtime on the published chapter-source change and derive counts from that revision. No coverage closure.

[Full runtime refresh](full-runtime-5bd43f6/README.md): 734 compiled, 431/431 scripts passed, 735 blobs independently reconciled to the pin. Three separate Chapter 13/14 supplemental checks passed. Next: review the Section 14.7 manuscript and lab for zero energy versus nonzero, underflow-scale energy and their reporting semantics. No coverage closure.

[Section 14.7 scale exercise](../chapter-14/14.07-low-rank-approximation.md), base 25eee15b0e6efcf8eac0a63836ab5b5a569f2c5f. Added worked rank 0/1/2 expectations for nonzero magnitudes (2s,s), versus undefined zero-matrix fraction. Exact cancellation gives 4/5 regardless of s. Reviewed against [saved source execution](quadratic-cancellation/energy-underflow-after.log); no fresh Python execution this run. Next: run the new manuscript scale 2^-600 verbatim against the public report alongside the zero control. No COV closure.

[Manuscript scale execution](quadratic-cancellation/energy-underflow.py), source bfb8ebea5b55666e627c9b27577294b6458325ac: exercised the Section 14.7 public helper at exactly 2^-600, ranks 0–2, and serialized its reports. The nonzero 2:1 spectrum gave fractions 0, 4/5 and 1; actual zero gave JSON null at all ranks ([output](quadratic-cancellation/manuscript-scale.log)). Next: check rank-zero error reporting versus the full spectrum at the same tiny scale. No COV closure.

[Rank-zero error oracle](quadratic-cancellation/energy-underflow.py), source aa471501b0d936b0c32d61ed871ac0297e14a60a: at s=2^-600, the zero approximation left the input as residual. Frobenius error matched an 80-digit Decimal sqrt(5) times s rounded to binary64; spectral error was exactly 2s ([output](quadratic-cancellation/rank-zero-tiny.log)). No source correction needed. Next: test the same norm contract at the subnormal limit using absolute rounding bounds. Scoped only; no COV closure.

[Subnormal norm oracle](quadratic-cancellation/energy-underflow.py), base 92bff396edacb2e34edb55b9f52447c091d4906e. In units of 2^-1074, four rank-zero cases had Frobenius norms rounding to 2, 3, 5 and 1; spectral errors were exactly 2, 2, 4 and 1. Integer squared midpoint bounds determine the nearest representable results without floating-point squaring ([output](quadratic-cancellation/subnormal-norm.log)). Next: check the report behavior when the norm exceeds the largest finite float. No COV closure.

[Energy overflow](quadratic-cancellation/energy-overflow.py), source 261e8ed24af0b184303e358535dd679d341063a1. [Baseline](quadratic-cancellation/energy-overflow-before.log) rejected three finite reports on intermediate squares. Scale large values before squaring. For two maximum finite magnitudes rank one returns maximum error and half energy, rank two zero error and full energy; rank zero rejects the unrepresentable Frobenius norm. [Rerun](quadratic-cancellation/energy-overflow-after.log) includes tiny, near-tie and native 14.7–14.10 checks. Next: refresh pinned full runtime after this source fix. No COV closure.

[Full runtime refresh](full-runtime-930684b/README.md): 736 compiled, 431/431 passed, 737 blobs verified. Next: compare §14.7 manuscript with representable energy ratios versus overflowing norms. No category closed.

§14.7 upper-limit example added to complement tiny-scale discussion. At a86c93fb06d9438d5063ef84a36fab928d8c766a python -B [energy-overflow.py](quadratic-cancellation/energy-overflow.py) passed three finite reports and one Frobenius rejection. Manuscript only; next check §14.8 report consistency at this boundary. No COV closure.

88d08e719b6bbab6fe1c71987d070b3136b0f5b8: python -B [report-boundary.py](quadratic-cancellation/report-boundary.py) and check_section_14_08.py passed. Fixed assessment discards 2 of (4,2), retaining 16/20; separately applied §14.8 helper to §14.7 equal diagonals at max and 2^-600 (one discarded entry or none), rejecting norm and subtraction overflow. Next: §14.9 project report propagation. No COV closure.

d40b0a242dfae124690b2c20964fc216fc1beba7: python -B [project-json.py](quadratic-cancellation/project-json.py) and check_section_14_09.py passed. Fixed CLI positions (2,2) lose second exposure 4, bounded by 2√8; retained energy 16/20. No variable-scale project claim or COV closure. Next: reconcile §14.9 manuscript treatment of unreachable target versus compression loss.

293497216e3aff3406066d7798595d48d7c6965a: python -B [project-json.py](quadratic-cancellation/project-json.py) passed direct rank-one target subtraction and orthogonal gap sum. §14.9 now distinguishes objective 20.5 from original 12.5. Fixed positions only. Next: inspect §14.10 worked residual signs. No COV closure.

209bc9ca6dfa3a3fca56432ade61ec80d8e351eb: python -B [residual-sign.py](quadratic-cancellation/residual-sign.py) and check_section_14_10.py passed. Exercise 18 answer and CLI agree: target minus achieved gives positive 5 in the unreachable coordinate; 12.5 alone cannot detect reversal. Negative/zero/positive variations tested separately on §14.6 helper. Next: exercise 19 approximation and energy alignment. No COV closure.

6dfeaff6c3a70048686f946e5bed18c3e95e9519: python -B [compression19.py](quadratic-cancellation/compression19.py) and check_section_14_10.py passed. Exercise 19 matrix verified via §14.7 helper, error 2 and fraction 16/20 via §14.10 CLI. Exercise 20 interpretation supported by unit-axis squared exposure retention 1 versus 0, not an economic risk estimate. Next: audit Chapter 14 project-to-exercise navigation. No COV closure.

100f6703487261953cbdc05254193bc152ac7a6c: python -B [navigation14.py](navigation14.py) initially failed with all nine forward edges missing (§14.01 through §14.09). Added next links; rerun returned [] with 18 directed edges and local inline destinations checked. Excludes anchors and external URLs. Next: verify chapter index and master TOC routes. No COV closure.

799d5bc73bb74ed90f208a8f7d574339477f145b: python -B [navigation14.py](navigation14.py) passed 20 ordered section links, 20 returns and index to TOC before and after replacing stale runtime-pending labels with pinned candidate evidence. Local paths only. Next: audit Book README entry and Chapter 14 status consistency. No COV closure.

d6710665bd35fb9e212b12477fb712645df772c6: replaced stale pending runtime headers on ten Chapter 14 pages and clarified book status. python -B [navigation14.py](navigation14.py) passed reciprocal book links, section evidence links and matching pinned Chapter 14 source hashes with ten successful section records. Historical evidence only; next audit Chapter 15 index against pinned checks. No COV closure.

2502fec1353a006bd70711367c9204f2222e9340: python -B [navigation15.py](navigation15.py) initially failed on all nine missing forward routes, then missing index-to-TOC. Added forward and book/TOC links; rerun passed both indexes, returns, adjacent routes and pinned Chapter 15 code hashes with ten successful historical section records. Updated draft runtime labels; no fresh full execution or COV closure. Next: §15.1 domain boundary review.

8ffa47b89d995a53603f422019a58add3a610495: python -B [rate15.py](rate15.py) initially failed for ratios 2^2000 (recovered rate must be finite) and 2^-2000 (math domain error). Log difference outside normal quotient range fixed both. Four ratios, three exclusions, native §15.1 and navigation15 passed locally. Next: intermediate exponential overflow in scaled account values. No COV closure.

72dfe3707715e03e52e2c50be5e3447e77ebbc24: [initial failures](scaled15-before.txt) from intermediate exp overflow, underflow and lost precision in §15.1. Four scaled steps for extreme exponents and zero handling fixed both functions. python -B [scaled15.py](scaled15.py) passed 10 Decimal comparisons including genuine overflow rejection; navigation15.py and its native/rate checks passed. Scoped only. Next: test ±1500 cutoffs and extreme time products. No COV closure.

8f8d93749a7713b3e24b01dccd880fc1e2bc6dd2: python -B [cutoffs15.py](cutoffs15.py) passed 16 Decimal comparisons (±1450 and both sides of ±1500 including equality) and eight extreme product controls for account and signed present values. scaled15.py and check_section_15_01.py passed. Scoped only; next review §15.2 partial derivatives against scaled valuation behavior. No COV closure.

732b2a222949e3ce57382b10073efe5bf513ca86: python -B [partials15.py](partials15.py) initially failed at 1e300 exp(−800), zero instead of approximately 3.668e−48. Reused §15.1 scaled exponential; unrepresentable amount partials reject with ValueError. Decimal value and rate/time probes passed via navigation15.py with both native checks. Scoped only. Next: recover partials when value itself underflows. No COV closure.

023c677283fcdd8ab138dd77a549a5fd97dfeb44: python -B [recover15.py](recover15.py) initially returned zero rate partial instead of 3.100348933940119e−77. Decimal rescaling for subnormal/zero intermediate values passed 12 comparisons at exponent −800 plus navigation15.py native and scaled regressions. Next: test nonunit amounts at subnormal transition. Scoped only; no COV closure.

a40c0a82854d5a4d78dc42fb34a271b260811736: python -B [transition15.py](transition15.py) passed 32 Decimal rate/time comparisons: exp(−708) times 0.25, 0.5, 2 and 4 straddles minimum normal, with reciprocal power-of-two scales. recover15.py passed 12 comparisons and native §15.2 passed. Scoped only; next check centered differences when perturbations collapse. No COV closure.

2437ee23a7b41c5797cabf43db7a0168c6606086: python -B [span15.py](span15.py) initially gave identity slope 4/3 at rate 1 and step 3×2^-54. Divide by represented endpoint span; all six slopes now 1, four collapsed steps rejected. navigation15.py native and scaled checks passed. Does not resolve function-output cancellation. Next: assess indistinguishable endpoint valuations. No COV closure.

90aae6fed8c29cc091b12dd84cea3f93e2f51713: python -B [equal15.py](equal15.py) initially gave zero instead of +1 at unit amount/time, zero rate and step 1e−20. Reject equal endpoint values only for positive amount/time in the two known monotone functions. Two rejections and seven controls passed, plus span15.py and navigation15.py regressions. Next: check §15.2 manuscript step guidance. No COV closure.

b1de18ff4a07786b6b847eab36e0130095c2a715: python -B [steps15.py](steps15.py) verified six partials, two exact shocks and four centered slopes against Decimal; equal15.py and span15.py passed. Added §15.2 worked checks and step guidance. Fixture tolerance only. Next: §15.3 chain-rule alignment. No COV closure.

cb52f8d947a19a72925399484718756c1a0e9bc8: python -B [path15.py](path15.py) and native §15.3 checker passed. Independent 60-digit centered path at ±1e−15 verified growth slope 160.249783 and discount slope 49.766058 plus both finite changes. Discount uses sign-reversed rates in growth helper; added worked answer. Next: §15.3 scaled exponential boundaries. No COV closure.

81f29960ab2633203543c316c863a6681cba82eb: python -B [scale153.py](scale153.py) initially raised future value overflow for 1e−300 exp(800). Shared scaled exponential for value and principal increment passed nine Decimal comparisons including doubling scenarios. path15.py and navigation15.py passed including native §15.1–3. Scoped only; next: rate/time differential product ordering. No COV closure.

c47eeb3f422ce0bbaf22986411871976f93bb482: python -B [products153.py](products153.py) initially raised nonfinite differential for −2^800 at zero rate. Exact rational combination of represented base and increments avoids intermediate product range loss. Twelve signed and zero cases at ±800 binary exponents passed with path15.py and navigation15.py. Next: recover nonzero differential from underflowed base. No COV closure.

9e5c9bfdbebbc14a39f61886cfb76195eb1124a9: python -B [base153.py](base153.py) initially returned zero instead of 3.100348933940119e−77. Factor growth from the exact directional coefficient for positive principal with subnormal or zero base. Six Decimal cases, products153.py, path15.py and navigation15.py passed. Next: test cancellation between principal and rate terms at normal scale. No COV closure.

476b9ca401f71b4019040934ff91ceb57379af87: python -B [cancel153.py](cancel153.py) initially produced 3.552714e−15 versus 3.734865e−15. Factor common growth before rounding opposing terms. All 18 exact/adjacent cancellation cases passed plus products153, base153, path15 and navigation15. Next: scenario-change cancellation for tiny shocks. No COV closure.

462fcd1b4e335c1cfe22fdf92d0a98565342f324: python -B [tiny153.py](tiny153.py) initially returned zero versus 1.1051709180756475e−20. Isolated exponent increments including the cross term and used expm1 for small shifts. Sixteen Decimal comparisons plus scale153.py, path15.py and navigation15.py passed. Next: opposing tiny shocks with cancelling first-order changes. No COV closure.

acd9cb10f8705d517ca43bd39183dc0190a61455: python -B [opposing153.py](opposing153.py) initially produced −5.000009535e−21 versus −5.00000000033e−21. For opposing small shifts, combine linear terms exactly and retain exponential terms through degree 18. Twelve 140-digit Decimal comparisons passed, plus tiny153.py, path15.py and navigation15.py. Next: check transition around exponent shift 0.01. No COV closure.

343773e49527592cff3431e1bcc5df0801e2eb15: python -B [boundary153.py](boundary153.py) initially produced −4.9667913340156744e−05 versus −4.966791334026589e−05. Decimal opposing changes outside small series. Twelve comparisons passed plus opposing153.py, tiny153.py, path15.py and navigation15.py. Next: review §15.4 directional normalization. No COV closure.

fb8d1617572c2c5787de5bb674d22d03d1714354: python -B [unit154.py](unit154.py) initially returned (1,-1) instead of diagonal components ±√½ for minimum subnormal inputs. Scale before division for subnormal norms; six comparisons passed. Scoped only; no COV closure. Next: directional derivative scale invariance.

0eb6ba0757b2c84b161ae97462cf00b46e78f453: python -B [direction154.py](direction154.py) passed 16 §15.4 derivatives against the linear coefficient of the expanded quadratic across four scales and signed rotations. Scoped only; no COV closure. Next: valuation gradient underflow.

e8541baf5a12539f1e201bf2b34abec0889b2817: python -B [grad154.py](grad154.py) initially raised valuation gradient must be finite at maximum principal, −800, 1. Decimal scaling before conversion passed four triples and section script. Below exponent −3000 even two maximum factors yield less than half a subnormal. Scoped only; no COV closure. Next: positive exponent intermediate underflow.

a09e3612de7bcfc04f21f2c4cecce21076bf3c7a: python -B [growth154.py](growth154.py): corrected Decimal × float harness TypeError, then observed zero vs 5e−324 at minimum principal, r=4,t=.25. Scale before conversion for subnormal products. Four growth and four grad154.py triples plus section script passed. Scoped only; no COV closure. Next: exponent overflow boundary.

5d51a23ce78c842e651f987138795a885f5e9645: python -B [limit154.py](limit154.py) passed nine §15.4 gradient decisions around ln(max float), checking finite triples and component or exponential overflow against 100-digit Decimal. Scoped only; no COV closure. Next: §15.5 curvature oracle.

38cb3f9778232acadcba5d5c715453b08f4863a1: python -B [curve156.py](curve156.py) passed four §15.5 Jacobians and twelve §15.6 Hessians at rt=0. Curvature is in §15.6: the mixed term in P exp(t dr+r dt+dr dt) has coefficient P here. Scoped only; no COV closure. Next: nonzero rt mixed curvature.

c43cd48ccc68fd4731f74255170636cd01a7715c: python -B [mixed156.py](mixed156.py) initially returned zero instead of 2.0421411293738553e−15 for binary −1/3 times 3. Exact product plus one before rounding restored mixed curvature. Five Decimal comparisons, curve156.py and section script passed. Scoped only; no COV closure. Next: diagonal curvature scaling.

dbf938cd8ab62d4a7117bf2038950312f20867ee: python -B [diag156.py](diag156.py) initially raised rate curvature must be finite for 2^600 years and reciprocal principal. Multiplying value before squaring avoided intermediate overflow and underflow. Eight exact Hessians, mixed156.py, curve156.py and section script passed. Scoped only; no COV closure. Next: discounted curvature when value rounds to zero.

57761743a734448b4eb7582d461f9823fb446cdc: python -B [discount156.py](discount156.py) initially returned all zeros at (1,−746,1) instead of mixed −7.76e−322 and time curvature 5.7782e−319. Decimal scaling before conversion passed four Hessians; diag156, mixed156, curve156 and section script passed. Scoped only; no COV closure. Next: discounted gradient in §15.6.

36f913f5e50f1e8684b66b1abbe53e1124523cf9: python -B [slope156.py](slope156.py) initially returned negative zero instead of −7.76e−322 at (1,−746,1). Decimal scaling before conversion passed four gradients, discount156.py and section script. Scoped only; no COV closure. Next: second-order shock cancellation.

d6d1a1a0a2e8bcc703301527a3114e5069de98ba: python -B [shock156.py](shock156.py) initially gave −1.1368683772161603e−13 vs −6.035798146750803e−14 just above −2. Combining opposing Taylor coefficients before rounding passed three boundaries and six opposing shocks plus section script. Scoped only; no COV closure. Next: exact change for tiny shocks.

deb587dd9c3f2c522759e19c3525ac2b661dc87f: python -B [tiny156.py](tiny156.py) initially gave 2.4721202862565406e−10 vs 2.4722629209102537e−10. Exact exponent shift and expm1 passed twelve Decimal comparisons plus shock156.py and section script. Scoped only; no COV closure. Next: shifts below float range amplified by large principal.

75447438c0f56240ac6686e735ba125fd59816cc: python -B [amplify156.py](amplify156.py) initially gave −0 instead of −1.3234889800848443e−23. Scaling the exact subnormal shift before conversion passed eight signed power-of-two cases, tiny156.py, shock156.py and section script. Scoped only; no COV closure. Next: discounted base underflow with large principal.

8c727d5d80bb96882e4af374c200bb7110a44426: python -B [base156.py](base156.py) initially gave 2.1775527965803273e−12 vs 2.1775527965866846e−12 at exponent −720. Scale before binary conversion: four bases and eight changes passed plus discount156, slope156, tiny156, amplify156 and section script. Scoped only; no COV closure. Next: positive exponent overflow with small principal.

5b4de46c555db54fad115c99abbc21f65e55e050: python -B [positive156.py](positive156.py) initially raised future value overflow at exponent 720 with principal 2^−1000. Decimal scaling before conversion passed four bases, eight changes and six zero/overflow controls plus base156, tiny156, amplify156 and section script. Scoped only; no COV closure. Next: scaled overflow boundary around ln(max/principal).

da0219c1938afe2b2ad63435264b82f1f1fb23e3: python -B [threshold156.py](threshold156.py) passed 18 finite/overflow decisions at and adjacent to ln(max/principal) for six principals using 120-digit Decimal. Scoped only; no COV closure. Next: nonunit time products near overflow.

01d712f2324561a3072a8e3d322ac9e1a2217dfa: python -B [product156.py](product156.py) initially rejected finite 1.7976931348623093e308 at principal 2^500. Decimal product near scaled overflow passed 54 decisions plus 18 threshold156 controls and section script. Scoped only; no COV closure. Next: large principal with tiny positive rate near maximum.

bc5d0a03b51375c7b93f7ea39c6adb34ae27496e: python -B [max156.py](max156.py) passed 12 tiny-rate decisions across four principals near maximum using 160-digit Decimal and binary64 overflow midpoint 2^1024−2^970. Scoped only; no COV closure. Next: §15.7 source and oracle review.

edd27f7da4af2939895b120eb6cc66093b4f4da3: python -B [opposing157.py](opposing157.py) initially gave 0.03594327424725918 vs 0.035943274247262465. Exact exponent shift with expm1 passed eight growth/discount comparisons for exact change, first-order change/error and second-order change plus section script. Scoped only; no COV closure. Next: second-order error cancellation.

ee2f9a645d08eb51e20559e6e55a1bfd83551545: python -B [opposing157.py](opposing157.py) extended to second-order error, initially −1.754757036379756e−05 vs −1.7547570363800098e−05. Direct small-shift series remainder passed eight Decimal scenarios and section script. Scoped only; no COV closure. Next: single-axis cubic errors and series cutoff.

2eea195c0739322c62594ec80f0d44b76d13d9ab: python -B [cubic157.py](cubic157.py) initially gave 0.01161018008141923 vs 0.011610180081419482 just above 1/8. Extended degree-24 error series through unit shifts; 54 signed single-axis checks including both cutoffs, eight opposing157 reports and section script passed. Scoped only; no COV closure. Next: first-order error cancellation.

6252946df52241c158168029782ed0b020757ca8: python -B [first157.py](first157.py) initially returned zero vs −1.1446596914104524e−59 at shock 2^−100. Removing the quadratic correction from the rational remainder before conversion passed 54 first-order comparisons, 54 cubic157 controls, eight opposing157 reports and section script. Scoped only; no COV closure. Next: mixed shocks cancelling the quadratic correction.

148d4ee05ae27328ceb28f2de14209d4e4fb198a: python -B [null157.py](null157.py) initially gave 8.673617379884035e−17 vs 6.938893903907228e−17. Combining rational coefficients before conversion passed 24 mixed cancellation checks, first157, cubic157, opposing157 and section script. Scoped only; no COV closure. Next: near-zero total Taylor change.

3e2617e8aea9b28bb953bac91f6e5cb6c8ce1453: python -B [total157.py](total157.py) passed 24 growth and discount scenarios at and adjacent to the factored second-order zero. Checked total and signed error against 120-digit Decimal. Scoped only; no COV closure. Next: §15.7 valuation scaling for extreme discounts.

2a737523580cfcb6b3673879ab201411d1a116d0: python -B [deep157.py](deep157.py) initially gave 2.1775527965803273e−12 vs 2.1775527965866846e−12 at exponent −720. Decimal scaling passed eight base/shocked/change reports plus total157, opposing157 and section script. Scoped only; no COV closure. Next: large positive exponents with tiny amounts.

b9068b3b9729d2e04187bc6394290274c4e3d64a: python -B [grow157.py](grow157.py) initially raised valuation overflow at exponent 720 with amount 2^−1000. Decimal scaling passed eight growth reports and six zero/overflow controls plus deep157, total157, opposing157 and section script. Scoped only; no COV closure. Next: scaled valuation boundary at nonunit maturities.

8aebf6cb3dc884409915c82344ede3adc60b8bd6: python -B [product157.py](product157.py) passed 108 §15.7 growth and negative-rate discount valuation decisions using 120-digit Decimal around ln(max/amount)/t for six amounts and maturities 3,7,11. Scoped only; no COV closure. Next: shocked maturity domain and zero-time boundary.

c3d066d82fccd6d8fa8e6ef3a70d2147d965ddd9: python -B [time157.py](time157.py) initially misclassified growth at 400 digits. At 1100 digits discount at minimum positive maturity gave −38 instead of −37 subnormal units: the positive quadratic breaks the −37.5 tie. Retaining it passed 24 decisions, first157, total157, opposing157 and section script. Scoped only; no COV closure. Next: subnormal midpoint parity for growth and discount.

5c44dfa9525524b20bd681333de18f04b907364e: python -B [parity157.py](parity157.py) passed 32 §15.7 growth/discount midpoint decisions including signed zero across both parities and two rate/time factorizations; 1100-digit Decimal checked against strict convexity. Scoped only; no COV closure. Next: adjacent non-midpoint shifts.

6c28f03fbffbb023f2c29a774d1a166516bca916: [adjacent157.py](adjacent157.py) passed 64 exact-source §15.7 decisions immediately above/below eight subnormal rounding midpoints, both signs and two factorizations. Compared float hex to 1100-digit Decimal expectations, including signed zero. Run with python -B. Scoped only; no COV closure. Next: §15.8 source and numerical contract review.

ba4f14ff59cb318af51d11377df2246d58f036a4: [Tangent oracle](tangent158.py), python -B: initial adjacent-slope equality failed; (45,-5) also returned a finite slope at an exactly vertical tangent. Using the common-factor-free exact normal (4x+y,x+9y) corrected both. Four vertical cases rejected and eight neighboring finite slopes matched rational expectations; existing section checker passed. Scoped only; no COV closure. Next: review §15.8 future-value range handling.

bc790596e051274a2c9e14ea0a48dc0e5b52cf2b: [Future value range](range158.py), python -B. Initial (1e-300,720,1) raised ValueError: future value overflow despite a representable product. Scaling before binary64 conversion passed three split-exponential references and two final range rejections; section checker and tangent regression passed. Scoped only; no COV closure. Next: refresh full-book runtime against the published source changes.

bacbe6403741b50d7083137ec39009f1690cb7ff: [Full runtime evidence](full-runtime-bacbe64/runtime.json.gz), [manifest verifier](full-runtime-bacbe64/verify.py). Initial runner refused untracked caches; second checkout exceeded workspace space; clean detached temporary checkout rerun via full-runtime-v415/replay.py passed 431/431 discovered scripts, 791 Python files compiled, 792 required blobs matched before and after, checkout clean. One environment; standalone QA not named check_/test_ is outside execution discovery. No COV closure. Next: review §15.8 constrained portfolio derivative at the minimum-variance weight.

f5a82e8a61b17a99e2a9800db4d59b502accf288: [Minimum-variance neighborhood](minimum158.py), python -B. At w=0.7272727272727272, subtracting rounded gradients gave -2.7755575615628914e-17 versus exact symmetric difference -1.9984014443252817e-17. Combining coefficients before rounding passed the nearest float to 8/11 and both neighbors; existing §15.8 checker and tangent regression passed. Scoped only, no COV closure. Next: reconcile §15.8 manuscript examples with corrected derivative and tangent behavior.

b76236c4054c011079fb555d830d43fac2475667: [§15.8 manuscript](../chapter-15/15.08-level-sets-and-sensitivity-interpretation.md) reference examples and answers 16–19 agree with the section checker. Added exact constrained quadratic and its minimum at 8/11 versus a vertical unconstrained tangent at (45,-5). Section checker, minimum158.py and tangent158.py passed; rational derivation is manuscript review, not a new runtime count. No COV closure. Next: §15.9 manuscript/lab contract review.

531bb1b4a94cea4d886b3fdb62896e87e9522c59: §15.9 lab CLI and existing section checker passed. [Independent shock-path check](lab159.py) verified step 10 signed and absolute errors at both orders for each instrument and portfolio; manuscript now clarifies sign and aggregation. Algebraic derivation and one-environment runtime only. No COV closure. Next: review §15.9 finite-difference step/perturbation contract.

34891b668689b2896ba3a4e215e1006fa50b1519: [Finite-difference spacing](spacing159.py): for linear valuation at P=1 and h=0.75 ulp the nominal denominator produced slopes 1.3333333333333333 and 0.6666666666666666 instead of 1 and 0.5. Using the represented endpoint span passed all 16 pairs, the existing section checker and lab159 report regression. Scoped only; no COV closure. Next: review finite-difference cancellation in the rate/time columns.

658fd10323956529fa601d8bcc6cc4badc949095: [Rate/time cancellation](cancellation159.py) reproduced zero numerical slopes for two nonzero analytical columns with distinct one-ulp perturbations. Both recovered at h=0.0001 within 1e-9 relative tolerance. Corrected the stale §15.9 denominator description; this is a finite-difference accuracy limit. Existing spacing and section checks passed. No COV closure. Next: inspect §15.10 applied exercise answers against the project conventions.

7904bc393756119a6b2fc062ec76f1a7e9773cbc: [§15.10 applied answers](applied1510.py), python -B. Compared answers 41–49 (base/shocked values, signed changes, gradients, linear changes, portfolio sum) with independently evaluated 60-digit Decimal expectations and emitted §15.9/15.10 fields. Answer 50 conceptually explains omitted higher-order terms. Both commands in the assessment lab ran successfully; these results do not validate all 50 exercises. No COV closure. Next: audit the remaining §15.10 polynomial/differential worked answers against the printed coefficients.

b7914672ae084093d2a88061edeeca26f2cda280: [Polynomial oracle](polynomial1510.py): §15.10 exercises 1–12 reviewed (domain conceptual); exact rational differences of the factored polynomial independently matched the printed gradient, Hessian, determinant, linear change −1.4, correction +0.03 and exact change −1.37. Assessment JSON fields and existing checker passed. No COV closure. Next: review §15.10 exercises 13–40, starting with valuation derivatives and financial application units.

92508171ccaa3083913b085ce132bfc57ae94de1: [Valuation exercise review](valuation1510.py), python -B. §15.10 answers 13–17 and 21–31 checked against the fixed-principal exponential and discount gradients, along-path expansion, error sign and constant-product maturity. At decimal annual rate 0.05, slope −40 means years per unit rate (−0.04 years locally per 0.001). Definitions 18–20 reviewed conceptually. Scoped only; no COV closure. Next: exercises 32–40 on constrained variance and Jacobian rank.

09d61542b4f2295f0efd8b663c492ee326c463d7: [Portfolio and rank](rank1510.py) reconciled §15.10 exercises 32–40: exact quadratic differences recover the variance gradient and Hessian; feasible and contour derivatives agree with §15.8. At the reference input the §15.5 Jacobian is the outer product of two nonzero vectors, hence rank one. Distinct positive rate/time pairs with equal product yield identical outputs. §15.10 checker also passed. Scoped only; no COV closure. Next: review Chapter 16 opening section and its numerical contract.

4e03565ca49f00aece269793db1cbce9fc907212: [§16.1 optimal rate](optimum161.py). At target 999.9999999999999, divide-then-subtract returned -5.551115123125783e-17 versus the affine root -5.684341886080802e-17. Computing the represented target minus 1000 exactly before division by 2000 passed six targets including adjacent targets, the reference target and largest finite positive float. Existing section checker passed. This checks the optimizer only; no COV closure. Next: verify loss and gradient near this same optimum against exact residuals.

7db59aa63f9cc0e575505c709ba9868e285e4a6b: [Root-distance oracle](residual161.py). At rate 0.049999999999999996 and target 1100, rounded valuation subtraction gave three zeros instead of residual -8.326672684688674e-15, loss 6.933347799794049e-29, gradient -3.3306690738754696e-11. Computing the affine error from represented inputs before rounding each result passed nine cases and both optimizer and section regressions. The exact decimal optimum can differ from its nearest float. Scoped only; no COV closure. Next: check weighted-loss multiplication and aggregation at extreme scales.

4018cd7775226b10949581fc36458b3e5dcfca5a: [Weighted loss at extreme scales](weighted161.py). Initial four positive contributions rounded away separately, yielding zero instead of the smallest positive binary64 (5e-324). Accumulate exact represented weighted squares before rounding once. Three scale cases in forward and reverse order, final overflow rejection, residual regression and section checker passed. No COV closure. Next: §16.1 two-variable objective range and domain.

ecc9a079cb8f1dcc7b10b7cb979a48852adffb88: [Translated quadratic](quadratic161.py). Initial squared displacements at ±2^-538 rounded to zero before weighting, losing a representable result of one minimum subnormal. Computing exact translated differences and weighted squares before final conversion passed five numerical cases and three overflow/domain rejections; section checker passed. No COV closure. Next: inspect §16.2 objective/domain claims and runtime.

ad59509c58887de2efdfe14de3e4219ee391800f: [§16.2 saddle domain](saddle162.py): at x=y=2^512 the printed difference of squares is exactly zero, yet intermediate overflow raised ValueError. Computing the represented squares exactly before final conversion passed four equal-magnitude, two neighboring finite-result cases and three domain/range rejections. Existing section checker passed. No COV closure. Next: check §16.2 coupled loss near its stationary point.

27fb4584ca6554fdf3818226eab15fb448284560: [Coupled loss near (2,1)](coupled162.py). For the preceding floats on both axes, rounding the two residuals before squaring gave 2.0954117794933126e-31 instead of 1.232595164407831e-31. Twice the exact squared distance to (2,1) avoids the cancellation; nine grid points matched independently squared rational residuals. Existing section checker passed. No COV closure. Next: reconcile §16.2 financial calibration with §16.1 near the optimizer.

ec4eae4fb6d59b8fad3f8952408abd6c49d8efc7: [Calibration consistency](calibration162.py). Initial §16.2 optimum at target 999 disagreed with the exact root and §16.1. Reused the same affine calibration functions; four target optima and loss/gradient at 12 neighboring or optimal rates matched exact represented-input expectations. Existing §16.2 checker passed. Scoped only; no COV closure. Next: refresh pinned full-book runtime after accumulated §16 changes.

b78d1543fb98a564850f02d361c54018546a3f8a: [Full pinned runtime and replay instructions](full-runtime-b78d154/README.md). 807 Python sources compiled; 431/431 discovered scripts passed; 808 source/fixture blobs verified before and after, checkout clean. Seven supplemental Chapter 16 oracles passed separately. One environment only; no COV closure. Next: §16.3 manuscript and second-order classification contract.

760aa744d2b7dae5d9d0428d57afb0e8f65bd9b2: [Diagonal Hessians](diagonal163.py). Initial diag(1,2^-60) returned (1,0) and an inconclusive classification at zero tolerance. Reading the diagonal eigenvalues directly passed eight ordered/sign configurations plus a tolerance-equality check. Existing §16.3 checker passed. Non-diagonal cancellation is not addressed by this case. No COV closure. Next: test a non-diagonal nearly singular Hessian against an independently derived spectrum.

84b5ee5a5e66de66ed9b177b3cc02158ef29857c: [§16.3 coupled Hessians](coupled163.py): at a=1, b=2^-30, c=nextafter(b²,+∞), the original smaller eigenvalue was 0 instead of 1.925929944387236e-34, changing positive definite to inconclusive. Compute the dominant root without subtraction and recover the smaller root using the represented inputs’ exact determinant. After repair, all 12 positive/negative, rank-one and indefinite configurations (including swapped coordinates) matched independent 100-digit quadratic roots, determinants and classifications. The diagonal regression and existing §16.3 checker passed. Scoped binary64 tests only; no COV closure or platform acceptance. Next: verify the tolerance boundary and subnormal-scale coupled cases.

f369f33fec805e8d9d7cc88dd4e60ea6d37bdef7: [Equal-diagonal coupled spectra](subnormal163.py). For diagonal 3u and coupling u (u=minimum positive binary64), separately halving the diagonals rounded the midpoint to 4u. Using a±|b| directly passed eight signed subnormal/unit-scale spectrum and tolerance checks; coupled, diagonal and section regressions passed. Scoped only; no COV closure. Next: unequal subnormal diagonals with analytically known roots.

de5feb31648e9dbd5e00146fe5d7aa67020b931b: [Unequal subnormal Hessians](unequal163.py). With u=minimum positive binary64, (-7,2,-4)u returned roots (-3,-9)u instead of (-3,-8)u. Exact power-of-two rescaling before midpoint arithmetic passed 52 analytical spectra (shifts, coordinate swaps, both coupling signs). Equal-diagonal subnormal, near-singular coupled, diagonal and section checks passed. No COV closure. Next: compare the section manuscript’s tolerance interpretation with the computed classifications at equality.

7f827c6447c6bd3083dce58b44a3974acdcf62f2: [Tolerance boundary](tolerance163.py). Mixed signs of magnitude nextafter(1,0) at tolerance 1 previously hit the positive-semidefinite-or-inconclusive branch. Both roots inside the closed band now return numerically inconclusive without a directional label. Manuscript clarifies caller-selected absolute units and equality. Boundary, adjacent-float, four spectrum regressions and existing section checker passed; no COV closure. Next: refresh pinned full-book runtime after accumulated classifier changes.

742fbb7280a936770f96d5de1ccaa5dafd58e7b6: [Pinned runtime refresh](full-runtime-742fbb7/README.md). Verified 814 input blobs before and after, compiled 813 Python files and passed 431/431 discovered scripts. Five additional §16.3 oracles passed separately. One local environment; no independent acceptance or COV closure. Next: §16.4 convexity and domain contracts.

4cbf32612a7becdf1df5828dfca38ae1ae0a7062: [Convex interpolation](combination164.py). A half-weight mixture of two identical minimum positive floats returned zero, outside the singleton interval. Exact represented-input weighting before one conversion passed 20 rational-reference comparisons and three invalid weights. Existing §16.4 checker passed. Scoped only; no COV closure. Next: evaluate the quadratic Jensen gap against its squared-distance identity.

446b44d889a5adcf335ce1cf3b4b63d65043af30: [Quadratic Jensen gap](jensen164.py). For endpoints 2^52 and 2^52+1 the half-weight gap was misreported by the rounded callback expression. The built-in quadratic now uses w(1-w)(x-y)² before final conversion. Twelve comparisons against the exact defining difference passed, plus the interpolation and section regressions. Generic callback accuracy is not established. No COV closure. Next: check generic gap callback domain and finite-result handling.

e19034931f5a37ded046da5cd4511557862310cf: [Generic callback contract](callback164.py). Initial Boolean at the first endpoint silently entered the Jensen difference as 1. Each returned objective value is now checked before arithmetic. Sixteen invalid cases rejected, including an inactive endpoint; affine and concave controls, built-in quadratic oracle and section checker passed. No generic precision guarantee or COV closure. Next: assess cancellation for constant and affine generic objectives.

156c1fb2106169b3676cf572ec4e334e82481fcc: [Generic affine gap](affine164.py). A constant minimum subnormal at half weight gave a negative one-subnormal gap rather than zero. Accumulate represented objective samples with exact weights before converting once. Nine constants, two affine controls, and a rounded-midpoint limitation passed, plus callback, quadratic and section regressions. No global convexity inference or COV closure. Next: check portfolio variance against its covariance quadratic form.

568c6c3bea4389fa9d7870168583e3319fcb55f2: [Portfolio variance](variance164.py). At weights (0.6,0.4) the prior output 0.033600000000000005 differed from 0.0336 obtained by rounding the exact represented-weight covariance form once. Using the printed rational coefficients passed six matrix contractions and overflow rejection; existing section checker passed. No COV closure. Next: check gradient and Hessian consistency with the same covariance matrix.

5c61ffa3d677df8ff3229b2988b33b109c922433: [Portfolio derivatives](gradient164.py). Initial second component at (0.6,0.4) was 0.08399999999999999 instead of 0.084. Compared with exact centered differences of the printed covariance form. Accumulate the rational gradient before rounding each component; five vectors including cancellation, subnormal and large weights, and both Hessian columns passed. Variance and section regressions passed. No COV closure. Next: check weighted-linear loss against its completed-square form.

9b3aba6aed27e38c70ca7006c84e243556fe2282: [Weighted linear loss](linear_loss164.py). At (2^512,-1) the intermediate square raised OverflowError although the weighted loss rounds to 2^1023. Exact translated squares before final conversion passed six expanded-polynomial comparisons and final overflow rejection; existing section checker passed. No COV closure. Next: review §16.5 gradient-descent step and convergence contracts.

cdc3d07a385758940f70073d0398de663ada85e7: [Fixed-step trajectories](descent165.py). The §16.5 diagnostics request step norm, but the retained trace lacked that field (KeyError). Record actual displacement magnitude, zero initially. Four quadratic trajectories matched exact iterates, gradients, objectives, step norms and termination at tolerance equality, initial convergence, one-step convergence or oscillating budget exhaustion. Existing section checker passed. No COV closure. Next: examine rounded fixed-step stagnation with a nonzero gradient.

cfc1712344ce6fa6b9a782f98f223fa9c85edcaa: [Rounded fixed-step stagnation](stagnation165.py). At x=1, unit gradient and step 2^-55, the old loop recorded four ineffective updates and reported budget exhaustion. Fixed-step descent now reports stagnation before counting an unchanged point; tolerance still takes precedence. Sub-half and exact half-spacing cases, a full predecessor step, tolerance equality, prior trajectories and section checks passed. No COV closure. Next: check Armijo sufficient-decrease arithmetic near the acceptance boundary.

59d3b13cfb0af2f44c32a6d253101f5c71d953f7: [Armijo boundary](armijo165.py). A 2^52 objective offset rounded the threshold up to the trial value and accepted c just above 1/2 despite a decrease of exactly 1/2. Compare exact represented decrease and required decrease. Six equality/adjacent decisions across two offsets and existing section checker passed. Callback rounding remains; no COV closure. Next: check backtracking budget and reporting after a rejected first trial.

46a75b12dc8611a8949336cc156aec28974c78e2: [Armijo budgets](backtracks165.py). Starting at 1 on x² with initial step 2, trial points -3,-1,0 require two reductions to accept. Four budgets matched analytic call traces, statuses, returned points/objectives and counts. Stationary result originally lacked backtracks (KeyError); it now reports zero, and the final failed trial no longer computes an unused reduction. Boundary and section regressions passed. No COV closure. Next: refresh pinned full-book runtime after accumulated §16.4–16.5 changes.

ec771cd07e8f04b52d4e181009a6544fe5bf7511: [Full-book runtime and replay evidence](full-runtime-ec771cd/README.md). Verified 826 required blobs before and after, compiled 825 Python files, and passed all 431 discovered scripts in a clean detached checkout. Eleven additional §16.4–16.5 validation scripts passed separately. One environment; no COV closure or release acceptance. Next: §16.6 Newton-step and stopping contracts.

b6fdf8a54260e066e7ef3d520dbd82a5bc429cef: [Newton stopping boundary](newton166.py). A unit gradient at 1 with curvature 2^54 rounded the update back to 1, yet reported one completed iteration and budget exhaustion. Solver now reuses the recorded gradient and reports stagnation without counting a duplicate point. Half-spacing stagnation, full-spacing one-step convergence, call traces, tolerance precedence and existing section checker passed. No COV closure. Next: validate scalar secant curvature when endpoint differences exceed binary64 range.

5c643440666914be205d0537456cb8fa52057468: [Wide secant curvature](secant166.py). Opposite maximum finite endpoints originally failed with displacement must be finite even for the identity gradient (slope 1). Compute both differences and the threshold comparison exactly from represented endpoints, then round the ratio. Six wide-span slopes in both orders and three negative/out-of-range rejections passed; section checker passed. No COV closure. Next: check the secant threshold at equality and adjacent values for endpoint differences that round.

824ecc420d6acb679d05679b1d8fd7a809c95dbe: [Strict secant boundary](secant_boundary166.py). For the identity gradient the product is the exact squared span. Around threshold 1 the spans 1+2^-54, 1 and 1-2^-55 distinguish above, equal and below although floating subtraction can erase those differences. All 18 decisions (three thresholds and both orders) matched the rational oracle. Wide-span and section checks passed; no code correction or COV closure. Next: review the scalar quasi-Newton step against its curvature and damping assumptions.

113f4cd416a7b6c008b9117a95704786a7e477a5: [Supplied-curvature full step](quasi166.py). Clarified that the scalar quasi-Newton helper has unit damping. On x² the exact error multiplier 1-2/B explains loss increase for B<1, equality at B=1 and decrease above 1 (positive B only). Ten signed point/objective comparisons and four invalid curvature rejections passed, as did the section checker. No general descent guarantee or COV closure. Next: inspect §16.7 parameter scaling and initial-guess diagnostics.

9f2c1055d595eccdd7d5d71135ae54516263e568: [Quadratic scaling](scaling167.py). On the second axis at y=2^512, the raw square overflowed although the halved objective is representable. Evaluate both raw and scaled squared norms before one final rounding. Five coordinate/round-trip and exact objective comparisons plus two out-of-range rejections passed; existing section checker passed. Arbitrary coordinate round trips need not be exact. No COV closure. Next: compare multistart termination and best-observed selection across initial guesses.

b7006a8a8f9a3d7f1b99b71cf97fb21dddd483d9: [Multistart selection](multistart167.py). Exact rational bisection on the stationary cubic independently located the two minima. Six permutations of the three starts preserved run order and selected the negative well; start 10 failed descent without an update, and alone returned no best. Objective comparisons and section checker passed. No global certificate or COV closure. Next: check local descent stopping near the intervening stationary maximum.

184c3c4b80b16843f350c368c25f9c44348c2e6a: [Neighborhood of stationary maximum](maximum167.py). Beyond the existing middle-root test, rational bisection and gradient comparisons predicted termination for four perturbed starts. On both sides a 1e-10 displacement stopped immediately in negative curvature; 1e-8 displacements reached opposite wells. Section checker passed. No solver change, minimum certificate or COV closure. Next: inspect §16.8 residual scaling and validation contracts.

§16.8 at 693b8c8bfd20aea0177f8d741494ca3265c62ded: [signed par residual probe](residual168.py) distinguishes mathematical residuals from differences against a rounded model price. Across six signed dyadic rates the latter predicted all residual, gradient and loss outputs; four small nonzero economic residuals appeared as zero. The [initial mathematical oracle](residual168-before.txt) failed; trial rounding only the final residual [broke the published exact-fit fixture](residual168-trial.txt), so the source contract was preserved. [Corrected oracle and section regression](residual168-after.txt). Zero reported loss cannot certify exact model fit. No COV closure or full-book runtime refresh. Next: inspect whether the §16.8 manuscript and report explain the residual precision limit.

0bcc1f5: §16.8 now illustrates rounding to par and its JSON assessment states the precision limit. [Six-case oracle, section regression and emitted report note](residual168-report.txt). COV remains open. Next: inspect §16.9 report for the same inference and its distinct objective scaling.

baa4aaec: [§16.9 units and par rounding](scale169.py). Added missing units/precision note to assessment; raw RMSE 125 corresponds to normalized loss 1/128 on the selected fixture. [Initial missing field](scale169-before.txt); [rerun](scale169-after.txt). No COV closure. Next: §16.10 exercise report units and acceptance wording.

3c868ba4: [§16.10 stationary nonzero loss](exercise1610_units.py). Added calibration units to report; synthetic-only acceptance already explicit. [Initial missing field](exercise1610-before.txt); [rerun and section regression](exercise1610-after.txt). No COV closure. Next: review chapter 16 navigation to exercise evidence and accumulated runtime changes.

e23e0433084b7173eae2b4b38be03117b2313926: [Pinned full runtime](full-runtime-e23e043/runtime.json.gz), [verification](full-runtime-e23e043/verification.txt), [three separate calibration probes](full-runtime-e23e043/supplemental.txt). Clean detached checkout; replay with full-runtime-v415/replay.py then full-runtime-e23e043/verify.py. Verifier initially retained the previous pin, corrected and rerun. Verified 837 blobs before/after; 836 compiled, 431/431 discovered scripts passed. All 34 relative targets in Chapter 16 README resolve, including new exercise evidence links. Single environment; no COV closure. Next: review Chapter 17 first open numerical contract against the register.

f4b4c23: [§17.1 exact budget and cap boundary](cap171.py), [initial false zero](cap171-before.txt), [corrected probes and regression](cap171-after.txt). At weights near one half a rounded intermediate sum hid a budget shortfall; bounded-weight equality and cap admission now retain the small difference. Zero tolerance distinct from the default. No COV closure. Next: evaluate strict budget residuals for offsetting weights outside the unit box.

1580deb3: [Offset weights](offset171.py), [initial false zero](offset171-before.txt), [corrected checks](offset171-after.txt). Accurate budget residual summation now applies outside the unit box too. Both orderings and three adjacent weights agreed with exact rational arithmetic; long-only violations remained infeasible. Prior cap probes and section regression passed. Next: review representability of returned optimal weights at asymmetric cap boundaries. No COV closure.

22586b1c: [Asymmetric caps](asymmetric171.py), [initial violation](asymmetric171-before.txt), [rerun](asymmetric171-after.txt). §17.1 now clamps the nearest variance minimizer to inward cap bounds on the binary64 grid of exactly complementary weights. Four controls checked budget, caps and adjacent feasible objective comparisons; cap boundary and section regression passed. Next: document the exact-complement grid and why a feasible cap pair always admits a grid point (at least one cap is at least one half). No COV closure.

ee5fb615: §17.1 manuscript proves two-weight grid feasibility by an endpoint witness. [Exact-rational cap sweep](grid171.py) and [section regression](grid171.txt) cover 100 ordered cap pairs, including subnormal and adjacent-half bounds. No COV closure. Next: §17.2 multiplier sign and stationarity contracts.

86433f1a: [§17.2 multiplier scale probe](multiplier172.py), [initial lost derivative](multiplier172-before.txt), [rerun](multiplier172-after.txt). Compute multiplier from negative value derivative rather than twice rounded variance divided by budget. Six signed scales and zero passed; stationarity compared against a four-ulp bound for nonzero cases. Section regression passed. Next: reconcile the variance and value-function reports near underflow. No COV closure.

2cff8e80: [§17.2 subnormal variance](subnormal172.py), [first discrepancy](subnormal172-before.txt), [corrected run](subnormal172-after.txt). Variance at represented weights and optimal value at requested budget now round separately after complete rational evaluation. 64 small budgets, prior multiplier probe and section checker passed. Next: check derivative rounding at subnormal budgets. No COV closure.

3012f151: [§17.2 subnormal derivatives](derivative172.py), [baseline](derivative172-before.txt), [rerun](derivative172-after.txt). Integer quotient/remainder oracle for 2,048 signed budgets checks tie parity and signed zeros. Compute the complete rational derivative before binary64 rounding. Prior multiplier and section regressions passed. Next: reconcile feasibility residuals for nearly offsetting §17.2 weights. No COV closure.

6dfa3827: [§17.2 feasibility cases](feasibility172.py), [initial failures](feasibility172-before.txt), [corrected run](feasibility172-after.txt). Adding the weights first erased a signed 2^-53 residual and overflowed before budget subtraction. Evaluate the complete rational residual before rounding. Signed cancellation, finite range endpoints, genuine overflow and the section checker passed. Next: check stationarity cancellation against exact coefficient equations. No COV closure or full-book rerun.

d98648cd: [Stationarity cancellation](stationarity172.py), [before](stationarity172-before.txt), [after](stationarity172-after.txt). Exact integer null directions for each gradient component exposed spurious residuals. Evaluate rational coefficient equations before rounding. Twelve signed component checks and section regression passed. Next: test cancellation against nonzero multipliers and range limits. Scoped only; no COV closure.

e902e5a1: [Nonzero multiplier and range oracle](multiplier_range172.py), [execution](multiplier-range172.txt). For equal weights 10u, the two gradients are u and 2u. Exact and adjacent multipliers at three signed scales matched subtraction; both genuine first-component overflows rejected. Section regression passed. Next: compare the §17.2 manuscript worked solution and reported residuals with current code. Scoped; no category closure.

744557b8: [Worked solution reconciliation](worked172.py), [CLI and checker evidence](worked172.txt). Reduced quadratic independently reproduces exercises 12–19; variance within one ulp and represented-weight residuals agree componentwise. Linked scoped execution in the manuscript; no platform or independent acceptance. Next: §17.3 worked KKT example and active/inactive residual reporting. No COV closure.

d933ee1f: [§17.3 cap regimes](worked173.py), [results](worked173.txt). Corrected the manuscript: at exactly 8/11 the cap binds with zero multiplier. Checked signed residuals and complementary products for three regimes, comparing binary inputs to rational expectations within 1e-15. Next: test false KKT certificates with independently perturbed multipliers. No COV closure.

e723ec5f: [False certificate control and perturbations](false_certificate173.py), [results](false-certificate173.txt). At cap 1/2 independently derived the gradients and residual changes: accepted the control, rejected wrong equality and cap prices and rejected violated complementarity even with balanced stationarity. Section checker passed. Next: check tolerance boundaries for these residuals. No COV closure.

b8b767b0: [KKT tolerance boundaries](tolerance173.py), [execution](tolerance173.txt). Isolated five controlling violations with dyadic magnitudes and tested adjacent binary64 tolerances: all 15 verdicts matched inclusive comparison. Section checker passed. Next: inspect nonfinite intermediate residual reporting for finite extreme inputs. No COV closure.

eba3253e: [Overflow probe](overflow173.py), [initial failures](overflow173-before.txt), [rerun](overflow173-after.txt). Finite inputs produced infinite equality, stationarity and complementarity diagnostics. Reject nonfinite diagnostics before returning a certificate; large finite control serialized strictly. Tolerance and section regressions passed. Next: distinguish recoverable intermediate overflow from truly unrepresentable final stationarity values. No COV closure.

68529ce9: [Recovery oracle](cancel173.py), [baseline](cancel173-before.txt), [rerun](cancel173-after.txt). With zero weights, opposing maximum-float multipliers can produce a representable final stationarity residual despite intermediate overflow. Recompute nonfinite stationarity using the exact equations, then round. Signed recoverable and genuine overflows, prior range/tolerance and section regressions passed. Next: review finite cancellation errors at zero tolerance. No COV closure.

db1345cd: [Finite cancellation](finitecancel173.py), [baseline](finitecancel173-before.txt), [rerun](finitecancel173-after.txt). Six algebraically zero stationarity components at zero tolerance; finite intermediate rounding left a spurious residual before the fix. Evaluate complete rational stationarity equations before reporting at all magnitudes. Overflow, tolerance and section regressions passed. Next: check equality residual rounding at zero tolerance. Scoped; no COV closure.

4ee7b148: [Zero-tolerance budget residual](equality173.py), [initial failure](equality173-before.txt), [corrected run](equality173-after.txt). Adjacent weights around one half produced false zero when added before subtracting the budget. Reused exact represented weights to round only the final residual. Signed neighbor, exact control, overflow, tolerance and section regressions passed. Next: examine complementarity product underflow and the implied zero-tolerance verdict. No COV closure.

49708e31: [Complementarity underflow](product173.py), [before](product173-before.txt), [after](product173-after.txt). Both signs of a nonzero half-minimum product rounded to zero; reject an unreportable product before issuing any verdict. Genuine zero and both minimum representable products retained. No false overall pass demonstrated; other residuals can independently reject. Next: audit the analogous stationarity underflow contract. No COV closure.

004fdc9f: [Stationarity underflow](understation173.py), [before](understation173-before.txt), [after](understation173-after.txt). Reject nonzero exact components that would be reported as zero. Both signs, representable subnormals and true zero checked; prior cancellation, product, tolerance and section regressions passed. No false overall pass demonstrated. Next: audit cap slack rounding in complementary products. No COV closure.

1fdffa69: [Cap-slack product oracle](capslack173.py), [before](capslack173-before.txt), [after](capslack173-after.txt). Rounding x−cap first displaced a product by one binary64 step. Form all products with exact represented slacks and round once. Four signed boundary cases and the underflow, overflow, tolerance and section regressions passed. Next: review whether rounded diagnostics and exact tolerance comparisons differ at the cap boundary. No COV closure.

5c30d2db: [Cap verdict](capverdict173.py), [baseline](capverdict173-before.txt), [rerun](capverdict173-after.txt). Three adjacent caps produced the same displayed excess; the smallest was incorrectly accepted. Compare inequality tolerance against exact represented slacks while preserving rounded diagnostics. Next: audit complementary-product verdicts at rounded tolerance ties. No COV closure.

9e00837e: [Complementarity verdict](compverdict173.py), [baseline](compverdict173-before.txt), [rerun](compverdict173-after.txt). Product magnitude 6−3·2^-52 exceeded tolerance 6−2^-50 despite rounding to that tolerance. Compare exact products for the verdict; retain rounded diagnostics. Next: check analogous stationarity verdict boundary. Scoped only; no COV closure.

7cbfdf04: [Stationarity verdict](statverdict173.py), [before](statverdict173-before.txt), [after](statverdict173-after.txt). Displayed 0.5 masked a larger exact gradient residual and falsely passed. Verdict uses exact gradient components. Replaced the old nominal tie control with a truly dyadic tie; kept the old case in the new regression. Next: reconcile equality verdict with the exact represented budget residual. No COV closure.

d6a9449e: [Budget verdict](eqverdict173.py), [baseline](eqverdict173-before.txt), [rerun](eqverdict173-after.txt). Excess and shortfall of magnitude 1+2^-54 both displayed as 1 in magnitude; exact feasibility comparison rejects tolerance 1 and accepts its successor. Section and tolerance regressions passed. Next: document the distinction between displayed diagnostics and exact verdict comparisons in the §17.3 lab. No COV closure.

c43548f7: §17.3 lab now distinguishes rounded diagnostics from the exact represented-input comparisons behind the verdict. [Replay](lab-verdict173.txt) verified the worked stress case, its signed counterpart, and the section regression. Next: review §17.4 active-set classifications against this tolerance convention. Scoped; no COV closure.

411f8ec6: [§17.4 cap activity probe](active174.py), [initial failure](active174-before.txt), [rerun](active174-after.txt). Three adjacent caps display the same gap. Use exact represented slacks for near-active membership and inequality feasibility so the outside case is neither marked active nor accepted. Section regression passed. Next: reconcile equality feasibility in §17.4 with §17.3. No COV closure.

1984f0c8: §17.4 weights (0.5, nextafter(0.5,1)) have budget excess 2^-53. Original reported 0 and passed tolerance 2^-54. Corrected [probe](../chapter-17/code/check_equality174_boundary.py) reports 1.1102230246251565e-16 and rejects at 2^-54, accepts at 2^-53. Scoped execution only. Next: reconcile stationarity arithmetic with §17.3. No COV closure.

c6af42d892dc90261bf432a79ae27dca9c18db31: [Equal-weight stationarity regression](../chapter-17/code/check_stationarity174_half.py): original zero-tolerance probe failed its residual oracle (0, -1.3877787807814457e-17). Exact gradients are 1/20 and 1/10; corrected residuals (-2.7755575615628915e-18, -5.551115123125783e-18) reject at zero and pass at 2^-57. Scoped run; no COV closure. Next: compare complementarity classification with §17.3.

e7439a798841e13f57f05c38f306aa3404dffdcc: [Complementarity boundary check](../chapter-17/code/check_complementarity174_underflow.py) failed on original §17.4: AssertionError: nonzero half-subnormal reported as zero. At weight 1/2 the lower-bound product is minus half the multiplier. Corrected code uses represented-input products for tolerance decisions and rejects nonzero products that display as zero, matching §17.3. Rerun passed zero, representable subnormal and underflow cases; assessment entry point ran successfully. Scoped, no COV closure. Next: audit §17.4 residual overflow handling and verify full-book runtime inventory against latest full checkpoint.

c650509e9f1f579c312d28d6e5b558590e684ba2: [Budget overflow probe](../chapter-17/code/check_equality174_overflow.py): baseline leaked OverflowError: integer division result too large for a float; fixed conversion now raises the field-specific ValueError for either sign. Two signed finite controls and both overflows passed; section assessment executed. Comparing full-runtime pin e23e0433084b7173eae2b4b38be03117b2313926 to this source revision found 30 added and four modified Book 2 Python paths (before this new probe). Latest recorded full baseline: 836 compiled, 431 scripts passed, 837 blobs verified; no fresh full execution claimed. Next: refresh complete inventory and runtime in a clean checkout. Direct Git endpoint failed certificate verification in this environment. No COV closure.

de0eaa7a061c0c68a1c8cec08766989beb2ad684: [Runtime refresh](runtime-de0eaa7/README.md), reconstructed source set and single-environment results. See per-script status for scoped limitations and next action. No COV closure.

fe2f4b182ce81af11bda21c6243c4d3892a42099: [Exact-pin dependency rerun](runtime-de0eaa7/pinned-dependency.json) at de0eaa7a061c0c68a1c8cec08766989beb2ad684, clean detached checkout before and after. Initial shared-clone fetch failed on a missing parent; fetching the pin into an empty repository succeeded. Unmodified wrapper exited 0: 12 native tests OK, separate NumPy solution [1,2]. This resolves the one Git-metadata failure in the prior 434/435 run: all 435 now have passing evidence at the pin across two executions, not a single clean-checkout suite. Original failure retained. Next: audit §17.4 diagnostic input validation against §17.3. No COV closure.

1e1c36d97d38c02c341dc0a1510813f3b1c0b0b5: [§17.4 diagnostic inputs](../chapter-17/code/check_diagnostic174_inputs.py): baseline AssertionError: accepted invalid multipliers: [0.0, 0.0, 0.05, 0]. Aligned shape, finite numeric fields and cap domain with §17.3. Corrected rerun rejected eight malformed inputs and distinguished feasible from infeasible well-formed candidates. Assessment entry point passed; scoped only. Next: inspect manuscript wording on candidate vs input-domain rejection. No COV closure.

84f8fe87f43bbf9a2297b644a082c109cb497349: §17.4 manuscript distinguishes malformed multiplier shape (exception) from negative candidate weight (lower-bound residual and failed report), and describes the represented-input slack comparison used for activity. [Diagnostic regression](../chapter-17/code/check_diagnostic174_inputs.py) reran successfully: eight invalid inputs rejected plus feasible/infeasible controls. No code change or COV closure. Next: check diagnostic explanations for primal-feasible but nonstationary candidates.

66147f8bec390110c34d32dbbf46d31e75facae5: [Feasible nonstationary candidate](../chapter-17/code/check_feasible_nonstationary.py): equal weights, cap 1, zero multipliers; budget and complementarity residuals zero, all slacks strictly interior, stationarity (1/20,1/10). Diagnostic failed as expected. A rational step 1/16 toward asset one lowers variance. Manuscript now explains the distinction. Next: verify the feasible descent step against the source variance function. Scoped only; no COV closure.

4c4843204fe1ad9e88712d268ae48dac8a72d62f: [Variance replay](../chapter-17/code/check_feasible_nonstationary.py): at steps +1/16, -1/16 and zero, source variance matched the rational targets 891/25600, 1051/25600 and 3/80 within two ulps. Strict descent and reverse-direction increase passed. Scoped only. Next: compare the line minimum with the unconstrained-cap optimizer and its reported variance. No COV closure.

2dbaf97d06c8af955cf3d834e15067abc6f27d32: [Line-minimum replay](../chapter-17/code/check_feasible_nonstationary.py): completing the square gives minimum 7/220 at weights (8/11,3/11). Caps 1, 7/8 and 3/4 returned the rounded weights, inactive classification, variance within two ulps and passing default KKT reports. Next: compare constrained objective increase with the squared distance from this minimum for binding caps. Scoped only; no COV closure.

be6abf7bd43ac1618b7c612e883216371408d21b: [Binding-cap excess replay](../chapter-17/code/check_feasible_nonstationary.py): three constrained optima matched cap weights, binding classification, KKT and squared-distance excess within two ulps of total variance. For caps 1/8, 1/2 and 11/16 the exact penalties are 2809/70400, 1/176 and 49/281600. Next: inspect the manuscript’s shadow-price interpretation against a finite cap relaxation. Scoped only; no COV closure.

53ea28351a1bb80356817135ebf674ac89d312d3: [Finite cap relaxation](../chapter-17/code/check_feasible_nonstationary.py): starting cap 1/2 has marginal benefit 1/20. Actual gains at relaxations 1/16, 1/8, 1/4 matched 69/25600, 29/6400, 1/176 respectively, below the initial linear estimates. The last crosses into the flat regime. §17.4 exercise clarifies finite vs marginal benefit. Next: check a tightening perturbation across the transition. Scoped only; no COV closure.

ebebf362046dad14a020b8f1604d9a5774cd1db0: [Cap tightening replay](../chapter-17/code/check_feasible_nonstationary.py): starting at 7/8, tightening to 3/4 cost zero; crossing 8/11 to 11/16 or 1/2 cost 49/281600 or 1/176. Source value differences and ending shadow prices matched exact piecewise predictions. Next: review endpoint multiplier interpretation for tightening at cap zero, where negative caps are outside the model. Scoped only; no COV closure.

f509c3b6d9cf987c1d0eeb46e8aaa425636dbb4b: [Endpoint replay](../chapter-17/code/check_feasible_nonstationary.py): negative cap rejected; relaxation quotients at 1/16 and 1/64 matched 4/25−11h/100. §17.4 distinguishes the selected endpoint multiplier from arbitrary degenerate multipliers and excludes tightening below zero. Next: check endpoint sensitivity interpretation against the worked answers. Scoped only; no COV closure.

63c7ef1bc9b7384613679a98354bf75f6317a005: [Endpoint certificates](../chapter-17/code/check_feasible_nonstationary.py): three lower/cap multiplier pairs shifted equally by 0, 1/4 and 1 all passed the source KKT report at default tolerance; only the unshifted cap multiplier matched right-hand sensitivity. §17.4 answer 19 now gives the fixed difference and interpretation. Next: advance to §17.5 linear-programming contract review. Scoped only; no COV closure.

866038a73aa6e99a555d989f7804b618b86dd92a: [§17.5 complementarity display regression](../chapter-17/code/check_lp_complementarity_display.py). Original failure: AssertionError: nonzero complementary product displayed as zero. With multiplier 1/2 and slack one minimum subnormal, the exact product cannot be displayed as nonzero. Corrected rerun rejects that report and retains zero and minimum-subnormal controls; section reference checker passed. This concerns displayed residuals, not an observed false optimality decision. Next: audit displayed dual objective and gap underflow separately. Scoped only; no COV closure.

ae0e024eccb6cec51d0dc476a40714d16236e2b2: [Dual objective and gap display regression](../chapter-17/code/check_lp_objective_gap_display.py): baseline reported +0.0/-0.0 for both signed half-minimum-subnormal objectives and gaps. Gap fixture subtracts 4 from exact 4+b/2, so its objective is representable at display precision. Corrected rerun rejects all four lost nonzero displays; six zero/signed minimum controls and section reference checker passed. Scoped display contract, no COV closure. Next: audit rounded vertex coordinates against exact feasibility at extreme scales.

1f76bcfc30c01cf6c283ae25bc89ba63cb3fd5af: [Rounded vertex feasibility](../chapter-17/code/check_lp_rounded_vertex.py): initial AssertionError: displayed vertex violates resource bound. With resource 3 minimum subnormals the exact axis intercept is 1.5 units, rounded to 2, consuming 4. Both public vertex APIs now reject outward rounding; 2- and 4-unit resource controls and section reference checker passed. Next: audit inward rounding that collapses distinct vertices. Scoped only; no COV closure.

73e6eecfa02c6ee218509052f4fc04d0371f7233: [Vertex collision regression](../chapter-17/code/check_lp_rounded_vertex.py): original AssertionError: a three-corner region silently became two displayed points. At resource one minimum subnormal the positive x intercept rounds to the origin. Both vertex APIs now reject distinct exact corners with identical float coordinates. True singleton, previous outward-rounding checks and section reference checker passed. Next: review manuscript wording on rounded vertex reports and rejected displays. No COV closure.

8644adcca53a99536d46bfc3b5c495d606f041d4: §17.5 manuscript now distinguishes infeasible rounded coordinates and collapsed displays from mathematical LP infeasibility. [Display regression](../chapter-17/code/check_lp_rounded_vertex.py) reran: outward and collision rejections, representable intercepts and genuine singleton passed for both APIs. Next: check sensitivity claims at the boundary where the budget shadow price changes. Scoped only; no COV closure.

aeb4774e50fb2fdb662422cdce0b89f473e6fdd1: [Budget breakpoint check](../chapter-17/code/check_budget_breakpoints.py): at fixed resource 10, six source solutions attained min(5B,3B+10,40); both adjacent dual certificates passed with zero tolerance at budgets 5 and 10. §17.5 now specifies the directional marginal benefits. Next: verify resource-side sensitivity with budget fixed. Scoped only; no COV closure.

4ec941b408a68f65fdfc97a2157abfa7fb0de159: [Resource sensitivity replay](../chapter-17/code/check_budget_breakpoints.py): budget 8, six resource caps; allocations attained min(4R,24+R,40), and both adjacent duals certified at zero tolerance at 8 and 16. Manuscript states the one-sided slopes. Next: verify joint budget/resource perturbations that cross a basis boundary. Scoped only; no COV closure.

80fac9ab5906af27b8507c2b506843383c503850: [Joint constraint sensitivity](../chapter-17/code/check_budget_breakpoints.py) passed against §17.5 source: B=4+t and R=10−t crossed both basis boundaries; four attainable dual bounds gave 20, 24, 28, 24. Scoped checker only; no COV closure. Next: inspect the report’s sensitivity interpretation when the active constraints change.

16d21bc57690545c301b69f21681ad746faf65a1: [§17.5 sensitivity reporting](../chapter-17/17.05-linear-programming.md): derived breakpoints by equating adjacent dual bounds and documented slopes 5, 2, −4. Reran [pinned solver check](../chapter-17/code/check_budget_breakpoints.py): four joint values 20,24,28,24; extrapolation to 40 is invalid. Manuscript and scoped execution only; no COV closure. Next: audit lab answer interpretation of dual nonuniqueness at a breakpoint.

ebe4ecde51bd603b99fe87b0a8ff93930aaaa4d3: [Breakpoint answer](../chapter-17/17.05-linear-programming.md) derives the entire optimal dual segment at (B,R)=(5,10). [Certificate replay](../chapter-17/code/check_budget_breakpoints.py) verified endpoints and midpoint, rejected two equal-cost infeasible controls. Scoped check only; no COV closure. Next: inspect directional predictions along the boundary itself.

4463d59a56cd46961fa7b088e00559e3dd434f17: [Tangent sensitivity](../chapter-17/17.05-linear-programming.md): (B,0) attains 5B along R=2B. [Scoped solver replay](../chapter-17/code/check_budget_breakpoints.py) verified shifts −1.25 and +0.75; both endpoint prices and midpoint certified and predicted −6.25 and +3.75. No COV closure. Next: assess accumulated checker changes against latest full-book runtime inventory.

ef0c8896a95d067c5476a0b7411a6aff7be25167: [Runtime inventory checkpoint](runtime-ef0c889-checkpoint.md): six newly discovered chapter scripts passed; 441 expected across book. Full refresh pending source reconstruction. No COV closure.

e633c75f5a68747e8ddcb2f47a2108ebfec90dec: [Reconstructed runtime](runtime-e633c75/README.md): 875 inputs verified, 874 Python files compiled, 441 scripts discovered; see evidence for partial results. Next: retain complete script outcomes and reverify inputs. No COV closure.

e633c75f5a68747e8ddcb2f47a2108ebfec90dec: [Full discovered runtime](runtime-e633c75/README.md): 440/441 scripts passed in the reconstructed source directory; 874 compiled, 875 input hashes verified before and after. Next: rerun remaining failing scripts in a clean checkout of this pin; preserve original errors. No COV closure.

605017e9ab934efdb3ee51fb347e444970445cac: [Book 2 runtime dependency rerun](runtime-e633c75/pinned-dependency.json) on clean sparse detached e633c75: three required blobs verified, twelve native tests and NumPy [1,2] passed. All 441 discovered checks now have passing evidence at that source pin across two executions (original 440/441 reconstructed run plus this one). Original Git-metadata failure retained. [Section 17.6 QP contract review](ch17-qp-contract-2026-12-21/README.md): 16 initial failures, 24 corrected predicates pass, original check and assessment pass. New code changes are scoped, not included in earlier full runtime. Next: review §17.6 standalone variance/gradient range and report alignment. No COV closure.

058b38a87345bdb9e8cfd6a144484416dd99aa62: [§17.6 standalone range](ch17-qp-range-2026-12-21/README.md): selected finite cancellation and tiny nonzero fields exposed three range defects; five one-ulp policy mismatches separately noted. Complete-expression rational reporting fixed these. 17/17 new predicates and 24/24 prior contract predicates passed, original independent reference checker and assessment exited zero. Next: §17.7 financial allocation assumptions, compare numeric and manuscript contracts. No COV closure.

95c9df7b457e741d56f1c45b902c5a849c9418e2: [§17.7 covariance and financial report boundaries](ch17-allocation-assumptions-2026-12-21/README.md): 5/15 passed on original source; ten final baseline failures corrected with exact represented-input covariance principal-minor signs and complete rational variance/trade reporting. 15/15 corrected, original checker and strict JSON assessment pass, three Python files compile. Initial oracle error separately retained. Next: review cap-sum feasibility, rounded feasible flag and boundary allocation. No COV closure; no new full runtime.

2fffc5fd87a3ec6ebe391e62f457f90ab2d867ec: [§17.7 cap feasibility](ch17-cap-feasibility-2026-12-21/README.md): original 10/14, four failures corrected by exact represented cap sum and independently rounded complementary weights; corrected 14/14, previous 15/15, original reference checker, strict JSON assessment and four compiled files. Next: §17.7 trade weight-shape/budget tolerance contracts, then §17.8. No COV closure or full refresh. [Initial release scope](RELEASE-SCOPE.md): platform-specific lab execution and external independent review deferred but not passed; all other feasible substantive validation remains required.
