# Book 1 — Validation Plan and Progress Tracker

**Initial release scope (2026-12-21):** [User-authorized deferrals and required remaining verification](RELEASE-SCOPE.md). Platform-specific execution and external independent review remain open/deferred; all other feasible validation and final pinned regression remain required.

**Scope:** Book 1 — Python Foundations for Financial Mathematics  
**Status:** IN PROGRESS — manuscript complete; comprehensive validation and canonical acceptance pending.  
**Tracker initialized:** 2026-10-27.  
**Baseline:** The initial inventory used manuscript revision `f429fb81b8d8f7d228100333c76019d583200d64`; later corrections and evidence commits are identified below. Results apply only to the recorded revision, environment and scope. Changes to a reviewed file may require affected checks to be rerun.

## How to use this tracker

Work through the validation checklist and chapter matrix. For each check, record the actual command or review method, input or controlled data reference, expected and actual outcome, environment, source revision or artifact hash, reviewer, date, evidence link and finding disposition. Update the relevant status and evidence link when work is completed. Do not describe unrun, skipped or blocked work as passed; include the reason and owner or next action.

**Statuses:** NOT STARTED; IN PROGRESS; PASS (scoped check only); FAIL; BLOCKED; NOT APPLICABLE (with rationale). A runtime PASS is not mathematical review, model approval or canonical acceptance. Earlier canonical and validation claims in the manuscripts remain historical claims until independently reconciled with their evidence and current revisions.

## Current snapshot

- **Latest V10/18.5:** [Return distribution assumptions](v10-return-distribution/README.md):56predicates pass twice,four controlled laws;matchinglogmean/variance not sufficient fornormal exponential expectation. Source unchanged;next18.6path/horizon/discretizationcrosswalk. No newanswer/workflow/historicalmethod totals.

- **Latest V10/18.4 (F216):** [Fee/threshold integration](v10-outcome-thresholds/README.md):28/3 baseline/replay retained;31 corrected predicates pass twice plus75 retained regression predicates/three commands. Strict cost100 classification guard added;arbitrary thresholds/measure andbroaderacceptance open. Next18.5return-modelcrosswalk.

- **Latest V10/18.3:** [Partition/replay assumptions](v10-reproducibility-partitions/README.md):66predicates pass twice,five chunk designs;native fresh-seed prefixes differ fromexternal statecontinuation. Allfourpriorfences identical;next18.4outcome/model/measurecrosswalk. No newanswer/workflow/historicalmethod totals.

- **Latest V10/18.2:** [Generator resolution](v10-generator-resolution/README.md):47predicates pass twice,11thresholdcases;controlledsource maps andconditionaluniform-gridreferences distinct. Allsixpriorfencesidentical;no sourcechange/newanswer/workflow/historicalmethodcounts. Next18.3reproducibility/draw-ordercrosswalk.

- **Latest V10/18.1:** [Estimator assumptions](v10-simulation-foundations/README.md):105predicates pass twice,16IIDpaths exhaustivelyenumerated;source-summary/callerinterval/dependent-joint references distinct. V10 scopedINPROGRESS;next18.2generator/seedcrosswalk. No sourcechange ornewanswer/workflow/historical-method totals.

- **Latest F209:** [Collection boundary](collection-f209-review/README.md):21 explicit-policy baseline failures/replay;35 corrected predicates pass twice;45 retained source predicates/five commands pass. Direct mapping/set/text/buffer ingestion rejected;upstream order/resources remain OPEN. Next:V10 simulation/statistical crosswalk starting18.1.

- **Latest F32 follow-up:** [Shared-input guards](shared-input-f32-review/README.md):22 baseline failures/replay retained;38 corrected predicates pass twice plus34-case/256-predicate regression. Representation crashes addressed;F32 broader parsing/context/integration remains OPEN. Next:F209 collection/order boundary.

- **Latest 21.18:** [Transition](chapter-21-transition-review/README.md): 40 answers/12 lab steps; six commands and12 independent observer predicates pass twice.18 scoped workflows/720 answers; next F32 shared-input integration follow-up. Comprehensive validation remains open.

- **Latest21.17:** [Integratedcase](chapter-21-integrated-case-review/README.md):40answers/12labs;23commands/491installedpredicates,158methods.17workflows/680answers;next21.18. Broadergapsopen.

- **Latest21.16:** [Documentation/reproducibility](chapter-21-documentation-review/README.md):40answers/12labs,34predicates/twoformalruns,12reference methods.16workflows/640answers;next21.17. Broadersecurity/independent/platformgapsopen.

- **Latest21.15:** [Verification review](chapter-21-verification-review/README.md):40answers/12labs,12traceabilityrows;22commands/459installedpredicates,146reference methods.15workflows/600answers;next21.16. Broadergaps remainopen.

- **Latest21.14:** [Plot formal review](chapter-21-visualization-review/README.md):40 answers/12 labs,updated wheel/445 installed predicates;14 workflows/560 answers. Next21.15;provided dependency provenance and broader gaps remain open.

- **Latest21.14 partial:** [Plot contracts/F215](chapter-21-visualization-contract-review/README.md):41 plot+3 dependency predicates,five commands and134 reference methods pass;PNG inspected. Formal40-answer/12-lab and updated plotting artifact remain OPEN;13 workflows/520 answers unchanged.

- **Latest21.13:** [Validation review](chapter-21-validation-review/README.md):40 answers/12 labs,updated wheel and401 installed predicates;13 scoped workflows/520 local answers. Next21.14;F28/broad F32 and broader acceptance remain open.

- **Latest21.13 partial:** [Source contracts/F214](chapter-21-validation-contract-review/README.md):46 corrected predicates/four commands and122 existing methods pass;initial UTC boundary failures/replay retained. Formal40-answer/12-lab and updated artifact remain OPEN;12 scoped workflows/480 local answers unchanged.

- **Latest21.12:** [Simulation review](chapter-21-simulation-review/README.md):40 answers /12 labs,updated clean-consumer wheel,355 predicates;12 scoped workflows /480 local answers. Next21.13;broader F28/F32/model/platform/independent gaps remain open.

- **Latest21.11:** [Statistics review](chapter-21-statistical-review/README.md):40 answers /12 labs,updated clean-consumer wheel,299 predicates;11 scoped workflows /440 local answers. Next21.12;broader F28/F32/model/platform/independent gaps remain open.

- **Latest21.10:** [Portfolio review](chapter-21-portfolio-review/README.md):40 answers /12 labs,updated clean-consumer wheel,243 predicates;10 scoped workflows /400 local answers. Next21.11;broader F28/F32/model/platform/independent gaps remain open.

- **Latest21.9:** [Return review](chapter-21-return-review/README.md):40 answers /12 labs,updated clean-consumer wheel,204 predicates;9 scoped workflows /360 local answers. Next21.10;broader F28/F32/model/platform/independent gaps remain open.

- **Latest21.8:** [Bond review](chapter-21-bond-review/README.md):40 answers /12 lab steps, updated clean-consumer wheel and162 predicates;8 scoped workflows /320 local answers. Next21.9; broader F28/F32/model/platform/independent gaps remain open.

- **Latest 21.7:** [Loan review](chapter-21-loan-review/README.md): 40 answers /12 lab steps, updated clean-consumer wheel, 129 installed predicates and 48 existing methods. Seven scoped workflows /280 local answers in Chapter 21. Next: 21.8; [partial bond source checkpoint](chapter-21-bond-resume/README.md) passes 60 existing methods. Broader F28/F32 and independent/model/platform/release gaps remain open.

- **Latest21.6:** [Cashflow](chapter-21-cashflow-review/README.md):updatedartifact,62wheelpredicates+3sourceproperties,40answers/12labreviews;documentedrangelimitsretained.Next21.7;broadergapsopen.

- **Latest21.5:** [TVM](chapter-21-tvm-review/README.md):updatedartifact,38wheelpredicates,40answers/12labreviews;sequentialrangelimitretained.Next21.6;broadergapsopen.

- **Latest21.4:** [Decimalpolicy](chapter-21-policy-review/README.md):45sourcepredicates,40answers/12labreviews;fencesunchanged. Next21.5;broaderowner/platform/model/independentgaps retained.

- **Latest21.3:** [Structure](chapter-21-structure-review/README.md):offlineeditable/build andcleanwheelconsumerchecks pass;40answers/12labreviews. Next21.4;broaderplatform/model/independentgaps retained.

- **Latest21.2 scope:** [Requirements](chapter-21-requirements-review/README.md):32sourcepredicates,40answers/12labreviews and10requirement mappings. R08-10 and owner/independent gaps remain;next21.3.

- **Latest21.1 scope:** [Architecture](chapter-21-architecture-review/README.md):oneworkflow/40answers/12labsteps,36sourcepredicates;3source-identicalcommands reused and2freshcommands pass. No codefix invented;owner/reviewer/install/platform and othergaps remain. Next21.2.

- **Latest scoped batch —20.16:** [Exercises](chapter-20-exercises-review/README.md):40answers/12lab steps,28source predicates/eightcommands/three supplemental demonstrations pass;24existing methods/72invocations,zero new historical methods. Source unchanged. Chapter20 broader acceptance remains open;next21.1 formal review,with[resume observations](chapter-21-architecture-resume/README.md). F28/F32 and other gaps retained.

- **Section18.12 scoped review:** [Risk simulation](chapter-18-risk-review/README.md): one workflow,40 local answers,twelve steps,three exact-source commands,58 supplemental predicates and twelve existing methods passed;fourteen baseline failures retained (F184), including two explicit decimal-boundary/reportability policies. Independent empirical-quantile integration separated from source execution; F185 negative-terminal conversion integration newly OPEN. No new historical unique methods. Next: Section18.13; F28/F32,F165/F185 and comprehensive/independent acceptance remain open.

- **Section18.11 scoped review:** [Portfolio simulation](chapter-18-portfolio-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,90 supplemental predicates and twelve existing methods passed;fifteen baseline failures retained (F183), including two explicit weight-normalization policy probes. Independent covariance/moment/central loss algebra, shared-normal replay and actual seeded moments separate; negative normal-model values retained, summary return reconciliation remains external. No new historical unique methods. Next: Section18.12; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.10 scoped review:** [Confidence and simulation error](chapter-18-error-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,88 supplemental predicates and twelve existing methods passed;19 baseline failures retained (F182), including one labeled positive-endpoint policy probe. Rounded-SE prompt corrected; mean/Wilson/planning algebra and observer transitions separate from unexecuted nominal coverage/sequential/Student-t acceptance. No new historical unique methods. Next: Section18.11; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.9 scoped review:** [Monte Carlo convergence](chapter-18-mc-convergence-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,88 supplemental predicates and twelve existing methods passed;twelve baseline failures retained (F181). Dependent source prefixes, supplemental discount/spawned-stream workflows and theoretical large-count arithmetic distinguished. Observed error rises .040 to .048 asN10000 to40000, despite lower SE; no convergence-rate/coverage certification. No new historical unique methods. Next: Section18.10; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.8 scoped review:** [Monte Carlo estimation](chapter-18-estimation-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,104 supplemental predicates and twelve existing methods passed;thirteen baseline failures retained (F180). Analytical moments/CI arithmetic, source seeded/nested samples and supplemental NumPy spawned samplers distinguished; no independence/nominal coverage acceptance. No new historical unique methods. Next: Section18.9; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.7 scoped review:** [Scenario analysis](chapter-18-scenarios-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,69 supplemental predicates and ten existing methods passed;21 baseline failures retained (F179), including two explicit normalization-policy probes. Independent scenario/bond/FX arithmetic separated from source portfolio execution and conceptual Monte Carlo/dependence discussion. Common baseline/horizon/metadata consistency remains an external contract. No new historical unique methods. Next: Section18.8; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.6 scoped review:** [Price-path simulation](chapter-18-paths-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,76 supplemental predicates and ten existing methods passed;fourteen baseline failures retained (F178), including one labeled scaled-benchmark extension. Initial three observer arithmetic errors corrected separately. Analytical GBM moments/deterministic grid, shared-shock replay, and distinct hit-path/observed-hit counts separated; no continuous monitoring or independence certification. No new historical unique methods. Next: Section18.7; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.5 scoped review:** [Return simulations](chapter-18-returns-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,78 supplemental predicates and ten existing methods passed;fifteen baseline failures retained (F177), including two explicit scaled-exponential support extensions. Decimal model expectations, fixed central CDF-series oracle and sample arithmetic separated from generator/model certification; F165 tail limits remain open. No new historical unique methods. Next: Section18.6; F28/F32 and comprehensive/independent acceptance remain open.

- **Section18.4 scoped review:** [Simulating financial outcomes](chapter-18-outcomes-review/README.md): one workflow,40 local answers,twelve lab steps,three exact-source commands,75 supplemental predicates and ten existing methods passed;eleven baseline failures retained (F176). Separate mistaken intermediate-SD/SE observer expectation and corrected reruns retained. Analytical three-state/fee/discount expectations distinguished from shared-generator count replay and controlled threshold injection. No new historical unique methods. Next: Section18.5; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.3 scoped review:** [Reproducible simulation](chapter-18-reproducibility-review/README.md): one workflow,40 local answers,twelve lab steps,six exact-source commands,63 supplemental predicates and ten existing methods passed;six baseline failures retained (F175), including two explicit decimal-boundary contract probes. Canonical manifest bytes/digests, rational expectations, shared-generator replay and paired-comparison design evidence remain separate. No new historical unique methods. Next: Section18.4; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.2 scoped review:** [Random number generators](chapter-18-generators-review/README.md): one workflow,40 local answers,twelve lab steps,eight exact-source commands,78 supplemental predicates and ten existing methods passed;thirteen baseline failed predicates retained (F174), including one explicit used-branch policy extension. Separate observer serialization failure retained. Analytical moments, sample/count arithmetic and shared-generator replay/spawn checks distinguished; no independence or tail certification. No new historical unique methods. Next: Section18.3; F28/F32,F165 and comprehensive/independent acceptance remain open.

- **Section18.1 scoped review:** [Simulation fundamentals](chapter-18-simulation-review/README.md): one workflow,40 local answers,twelve lab steps,eight separate process controls,three exact-source commands,55 supplemental predicates and ten existing methods passed;ten baseline failures retained (F173). Analytical distribution moments, exact-count arithmetic and shared-generator replay remain distinct; no independence/rare-event certification. No new historical unique methods. Next: Section18.2; F28/F32,F165 tail limits and comprehensive/independent acceptance remain open.

- **Chapter 17 assessment scoped review:** [Section17.15](chapter-17-applied-answers-review/README.md): one assessment workflow,50 chapter-wide answers including ten applied cases,twelve lab steps,five exact-source commands,64 supplemental predicates and twelve existing linked project methods passed. No substantive manuscript numerical defect found; initial observer failure/correction retained separately (F172). Chapter17 listed formal scope recorded: fourteen core/project workflows plus one assessment,555 local answers and50 chapter-wide answers. No new historical unique methods. Next: Chapter18 Section18.1; F28/F32,F165 tail limits and comprehensive/independent acceptance remain open.

- **Section 17.14 scoped review:** [Financial numerical solver project](chapter-17-solver-project-review/README.md): one project workflow,40 local answers,twelve lab steps,six architecture/four worked-example/five extension records,four primary exact-source commands,36 supplemental predicates and twelve existing methods passed;ten baseline failures retained (F171). Actual clean Linux venv/SciPy install plus four clean source commands rerun the same twelve methods; setup, duplicate invocations and unique methods remain separate. No new historical unique methods. Next: Section17.15; F28/F32,F165 tail limits and comprehensive/independent acceptance remain open.

- **Section 17.13 scoped review:** [Validation of numerical results](chapter-17-validation-review/README.md): one workflow,40 local answers,twelve lab steps,ten separate process-control records,four exact-source commands including SciPy,47 supplemental predicates and eight existing methods passed;12 baseline failed predicates retained (F170). Displayed-decimal comparator semantics and zero-flow timing prerequisites explicit. No new historical unique methods. Next: Section17.14; F28/F32,F165 tail limits and comprehensive/independent acceptance remain open.

- **Section 17.12 scoped review:** [Convergence and error](chapter-17-convergence-review/README.md): one workflow,40 local answers,twelve lab steps,five exact-source commands including both SciPy examples,48 supplemental predicates and eight existing methods passed;16 baseline failed predicates retained (F169). Finite-step/refinement diagnostics remain separate from rigorous error certification. No new historical unique methods. Next: Section17.13; F28/F32,F165 tail limits and comprehensive/independent acceptance remain open.

- **Section 17.11 scoped review:** [Numerical stability](chapter-17-stability-review/README.md): one workflow,40 local answers,twelve lab steps,seven exact-source commands including contextual and SciPy examples,55 supplemental predicates and twelve existing methods passed;29 baseline failed predicates and a separate Decimal-underflow correction transition retained (F168). No new historical unique methods. Next: Section17.12; F28/F32,F165 tail limits and comprehensive/independent acceptance remain open.

- **Section 17.10 scoped review:** [Curve construction concepts](chapter-17-curve-construction-review/README.md): one workflow,40 local answers,twelve lab steps,twelve separate acceptance-control records,four exact-source commands including SciPy,43 supplemental predicates and twelve existing methods passed;16 baseline failed predicates retained (F167). Direct zero-node sensitivity remains separate from quote-rebuild acceptance. No new historical unique methods. Next: Section17.11; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.9 scoped review:** [Interpolation](chapter-17-interpolation-review/README.md): one workflow,40 local answers,twelve lab steps,four exact-source commands including SciPy,45 supplemental predicates and twelve existing methods passed;16 final-observer baseline failed predicates retained (F166), with separate incorrect QA cubic oracle and source precision-transition records. No new historical unique methods. Next: Section17.10; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.8 scoped review:** [Numerical integration](chapter-17-integration-review/README.md): one workflow,40 local answers,twelve lab steps,four exact-source commands including SciPy,52 supplemental predicates and twelve existing methods passed;22 baseline failed predicates retained (F165), with explicit contract additions and remaining CDF-tail limits. No new historical unique methods. Next: Section17.9; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.7 scoped review:** [Portfolio optimization](chapter-17-portfolio-review/README.md): one workflow,40 local answers,twelve lab steps,twelve separate acceptance-control records,four exact-source commands including SciPy,55 supplemental predicates and twelve existing methods passed;11 baseline failed predicates retained (F164). No new historical unique methods. Next: Section17.8; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.6 scoped review:** [Constrained optimization](chapter-17-constrained-review/README.md): one workflow,40 local answers,twelve lab steps,four exact-source commands including SciPy,52 supplemental predicates and twelve existing methods passed;16 baseline failed predicates retained (F163). Supplemental analytic KKT certificate distinguished from source exports. No new historical unique methods. Next: Section17.7; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.5 scoped review:** [Optimization fundamentals](chapter-17-optimization-review/README.md): one workflow,40 local answers,twelve lab steps,four exact-source commands including SciPy,52 supplemental predicates and twelve existing methods passed;17 baseline failed predicates retained (F162), with PSD/strict-policy extensions distinguished. No new historical unique methods. Next: Section17.6; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.4 scoped review:** [Yield and IRR](chapter-17-yield-irr-review/README.md): one workflow, 40 local answers, twelve lab steps, four exact-source commands including SciPy, 55 supplemental predicates and twelve existing methods passed; nineteen baseline failed predicates retained (F161). No new historical unique methods. Next: Section17.5; F28/F32 and comprehensive/independent acceptance remain open.

- **Section 17.3 scoped review:** [Numerical root finding](chapter-17-root-finding-review/README.md): one workflow, 40 local answers, twelve lab steps, four exact-source commands including SciPy, 53 supplemental predicates and twelve existing methods passed; sixteen baseline failed predicates and separate observer transitions retained (F160). No new historical unique methods. Next: Section 17.4; F28/F32 and comprehensive/independent acceptance remain open.

- **Structure and indexes:** V01 passed its scoped audit: 322 locked sections, 21 chapter indexes and 8 companions verified, with exact section titles and required index navigation. The locked Master TOC is unchanged; [evidence](structure-and-links-2026-10-28/README.md).
- **Initial syntax screening:** 1,152 fenced Python blocks parsed without syntax errors at that baseline; execution, numerical correctness and illustrative fragments were not established by this check.
- **Reference runtime evidence:** Scoped runs exist for Chapters **1–21**: 2,996 passing test methods in the recorded runs (31 + 101 + 80 + 148 + 156 + 132 + 152 + 174 + 168 + 204 + 180 + 204 + 180 + 192 + 160 + 154 + 158 + 204 + 218). Chapter 18.15 and 19.15 have separately executed snippets rather than reference test suites. This is **21 chapters with scoped evidence**, not twenty-one comprehensively validated chapters. Chapter 5 counts the eight base installed tests only once within its twelve-method extended suite. Chapter 3's 21 doctest examples and assertion-based lab runs are recorded separately and are not added to the unit-test method total. Chapter 2's script executions and controlled analyzer cases add no unittest methods to that total. Chapter 1's interactive cases and selected examples also add no unittest methods.
- **Visualization:** Selected Chapter 8/21 synthetic charts were rendered and visually inspected; the latest [dashboard, tables and price chart are retained](later-examples-2026-10-28/README.md). A complete visualization and accessibility review is pending.
- **Markdown and internal links:** V02 passed the defined parser-based checks after documentation corrections. See the [audit summary](structure-and-links-2026-10-28/final-summary.json) for the exact document/link counts and deferred scope. MathJax rendering, external-reference validation and broad style/editorial acceptance remain separate.
- **External references:** V03 passed the defined explicit-URL and publisher/topic scope after repairing current citations. [Evidence](external-references-2026-10-28/README.md) distinguishes accessible sources, public summaries, background portals, historical guidance and moving documentation; statement-level proof/copyright and compatibility approval are not inferred.
- **Syntax and dependencies:** V04 checked all 1,160 manuscript Python fences on three actual interpreters: 1,158 compile, two intentional loop-context fragments. Five scientific/Excel dependency probes and clean Python 3.12 pip check passed. The exact NumPy/SciPy profile requires Python >=3.11 by metadata; cross-version runtime support is not inferred. [Evidence](syntax-dependencies-2026-10-28/README.md).
- **Example/lab mapping:** [Source-fence mapping is complete](later-examples-2026-10-28/README.md): all 1,160 manuscript Python fences have a selection or explicit disposition, with zero unmapped. There are 543 historical selections, 590 supplemental runtime source selections and 27 other dispositions. The supplemental batches comprise 192 workflow cases; two static cases are separate, and the 2,996 reference-method total is unchanged. Source selection does not establish complete execution, branch coverage, input-domain coverage, lab-step/answer review or platform acceptance. The [Chapter 1 V06 follow-up](chapter-01-lab-answer-review/README.md) updates one changed snippet hash and retains prior-payload evidence.
- **Lab/answer review:** Chapters 1–8 now have records for their listed formal review scope; see the [chapter tracker](LAB-ANSWER-TRACKER.md) for exact answer, workflow, checklist and local-exercise counts and limitations. Chapter 6 has 20 chapter-wide answers, 16 core workflows, 20 separate project records and all 128 local prompts with scoped records; [latest extensions and queue audit](chapter-06-project-extensions/README.md). This is not comprehensive or independent acceptance. F28 notebook/platform and F32 shared-input integration remain open, as do conceptual-only implementation, numerical, statistical and broader acceptance limits. [Chapter 7 answers](chapter-07-answer-review/README.md): 20 scoped records, 35 predicates and unchanged source execution/observer rerun; 0 formal workflows and 24 local prompts pending. [Sections 7.1–7.4](chapter-07-early-lab-review/README.md): 4 scoped workflows, 32 derived review units, 17 command checks, 38 predicates and 32 existing methods passed; setup partial. [Sections 7.5–7.8](chapter-07-ingestion-lab-review/README.md): 4 scoped workflows, 32 derived units, 17 command checks, 36 predicates and 32 existing methods passed; source-byte, conversion, coverage and audit limits retained. [Sections 7.9–7.12](chapter-07-time-group-merge-review/README.md): 4 scoped workflows, 32 derived units, 17 command checks, 44 predicates and 32 existing methods passed; temporal, reporting, denominator and merge limits retained. [Sections 7.13–7.16](chapter-07-bars-returns-panel-review/README.md): 4 scoped workflows,32 derived units,17 command checks,45 predicates and32 existing methods passed; empty-bin,warm-up,interval and panel-coverage limits retained. [Section 7.17 project/checklists](chapter-07-project-review/README.md): 1 scoped workflow,8 derived units,18 separate project records,6 command checks,38 predicates and8 existing methods passed;setup/independent acceptance partial/open. All 17 core workflows scoped. [Section 7.1 local exercises](chapter-07-alignment-exercises/README.md): 8 answers,4 command checks,23 predicates and8 existing methods passed;metadata design and supplemental renderer separate. 8/136 local prompts reviewed;128 remain. [Section 7.2 local exercises](chapter-07-series-exercises/README.md): 8 answers, 3 command checks, 23 predicates and 8 existing methods passed; units/valuation metadata design remains conceptual. 16/136 local prompts reviewed; 120 remain. [Section 7.3 local exercises](chapter-07-dataframe-exercises/README.md): 8 answers, 3 command checks, 22 predicates and 8 existing methods passed; derived-field/assignment probes and valuation design scope separated. 24/136 local prompts reviewed; 112 remain. [Section 7.4 local exercises](chapter-07-selection-exercises/README.md): 8 answers, 4 command checks, 21 predicates and 8 existing methods passed; unknown-condition supplement and source financial limits separated. 32/136 local prompts reviewed; 104 remain. [Section 7.5 local exercises](chapter-07-csv-exercises/README.md): 8 answers, 3 command checks, 22 predicates and 8 existing methods passed; exact byte/coverage probes separate from unimplemented expected-set/chunked designs. 40/136 local prompts reviewed; 96 remain. [Section 7.6 local exercises](chapter-07-conversion-exercises/README.md): 8 answers, 4 command checks, 28 predicates and 8 existing methods passed; Y/N adapter separate from scaled-cents/downstream arithmetic designs. 48/136 local prompts reviewed; 88 remain. [Section 7.7 local exercises](chapter-07-missingness-exercises/README.md): 8 answers,3 final command checks,24 final predicates and8 existing methods;initial QA variable-shadow failure/corrected rerun retained (F37);quote-age/zero-weight exceptions remain designs. 56/136 local prompts reviewed;80 remain. [Section 7.8 local exercises](chapter-07-cleaning-exercises/README.md): 8 answers, 4 command checks, 25 predicates and 8 existing methods passed; separate field-change/record-hash audit implemented,lot/expected-set designs unimplemented. 64/136 local prompts reviewed;72 remain. [Section 7.9 local exercises](chapter-07-date-exercises/README.md): 8 answers, 3 command checks, 16 predicates and 8 existing methods passed; host timezone versions and key/availability design limits recorded. 72/136 local prompts reviewed;64 remain. [Section 7.10 local exercises](chapter-07-screen-exercises/README.md): 8 answers, 3 command checks, 18 predicates and 8 existing methods passed; two-sector query mechanics and richer-evidence design separated. 80/136 local prompts reviewed; 56 remain. [Section 7.11 local exercises](chapter-07-group-exercises/README.md): 8 answers, 3 command checks, 20 predicates and 8 existing methods passed; rational denominators and completeness limits recorded;account-key integration remains design. 88/136 local prompts reviewed; 48 remain. [Section 7.12 local exercises](chapter-07-merge-exercises/README.md): 8 answers, 3 command checks, 18 predicates and 8 existing methods passed; strict coverage and cardinality executed;account/provenance integrations remain designs. 96/136 local prompts reviewed; 40 remain. [Section 7.13 local exercises](chapter-07-resampling-exercises/README.md): 8 answers, 3 command checks, 18 predicates and 8 existing methods passed; event/bin semantics executed;simultaneous-event and calendar/feed controls remain designs. 104/136 local prompts reviewed; 32 remain. [Section 7.14 local exercises](chapter-07-window-exercises/README.md): 8 answers, 3 command checks, 21 predicates and 8 existing methods passed; scalar prefix/variance oracles and row alignment executed;availability contract remains design. 112/136 local prompts reviewed; 24 remain. Next: Section 7.15 local exercises. [Section 7.15 local exercises](chapter-07-price-return-exercises/README.md): 8 answers, 3 command checks, 24 predicates and 8 existing methods passed after F38 correction. 120/136 local prompts reviewed; 16 remain. Next: Section 7.16 local exercises. [Section 7.16 local exercises](chapter-07-panel-exercises/README.md): 8 answers, 3 command checks, 13 predicates and 8 existing methods passed. 128/136 local prompts reviewed; 8 remain. Next: Section 7.17 local exercises. [Section 7.17 local exercises](chapter-07-project-exercises/README.md): 8 answers, 6 command checks, 43 predicates and 8 existing methods passed. 136/136 local prompts reviewed; none remain.
- **Certification:** No Book 1-wide canonical, production, mathematical or model certification is implied.

## Validation checklist

| ID | Validation area | Required work / acceptance evidence | Status |
|---|---|---|---|
| V01 | Inventory and locked structure | Confirm 322 section files, exact titles, companion files and index consistency against the locked TOC; investigate duplicate or missing materials. | PASS (scoped) — 322 sections, 21 chapter indexes and 8 companions verified; locked TOC unchanged |
| V02 | Markdown and internal links | Check document structure, fences, relative paths and anchors with a suitable parser; reconcile false positives. | PASS (scoped) — parser-based fences/tables, paths and index links; anchor logic self-tested; [evidence](structure-and-links-2026-10-28/README.md) |
| V03 | External references | Check availability, relevance, authoritative source attribution and version sensitivity; record unavailable links. | PASS (scoped) — URL availability, cited fragments, publisher/topic attribution and version registration; claim-level editorial/legal review remains pending; [evidence](external-references-2026-10-28/README.md) |
| V04 | Python syntax and dependencies | Parse relevant code, identify complete files versus fragments, verify declared dependencies and supported versions. | PASS (scoped) — 1,158 fences compile on Python 3.10/3.12/3.13; two intentional context fragments; clean 3.12 dependency profile verified; [evidence](syntax-dependencies-2026-10-28/README.md) |
| V05 | Reference runtime by chapter | Run documented reference suites and snippets in isolated environments; preserve failures, skips, commands and results. | IN PROGRESS — source-fence mapping complete (1,160 selections/dispositions); 192 supplemental workflows passed; [current-source native regression](final-reference-regression-2026-12-21/README.md) 268 suites/2,929 methods passed; [Chapter 5 exact installed-package regression](dependency-safety-2026-12-21/README.md) passed twice on corrected backend; branch/input/platform scope remains open; [current ledger](chapter-01-lab-answer-review/current-coverage-ledger.json) |
| V06 | Labs and exercises | Execute feasible labs, independently verify worked answers and outputs, and record prerequisites and unresolved cases. | IN PROGRESS — Chapter 1 core 48 answers and 23-item project checklist reviewed; 40 controlled cases passed after corrections; 40 short section exercises reviewed with 76 checks passed; three challenges reviewed with 67 checks passed; environment/platform scope open; all 60 Chapter 2 Section 2.13 exercises reviewed with 60/106/133 scoped predicate batches ([latest evidence](chapter-02-applied-review/README.md)); [challenge evidence](chapter-01-integrated-challenges/README.md); [short-exercise evidence](chapter-01-short-exercises/README.md); [evidence](chapter-01-lab-answer-review/README.md) / [chapter tracker](LAB-ANSWER-TRACKER.md) |
| V07 | Mathematical and financial correctness | Independently derive formulas and benchmarks; verify units, signs, timelines, rates, assumptions and edge cases. | IN PROGRESS — Chapter 2 bounded analyzer fixtures checked against closed-form accumulation; broader independent review pending |
| V08 | Numerical behavior | Assess precision, cancellation, overflow, underflow, convergence, tolerances and supported ranges. | IN PROGRESS — Section 10.7 and other scoped numerical findings addressed; broader review pending |
| V09 | Integration and data validation | Check module contracts, limits, data alignment, timestamps, availability, revisions, missingness and security boundaries. | IN PROGRESS — scoped Chapter 21 tests and DST fix |
| V10 | Simulation and statistical review | Review model assumptions, generator and seed, distribution behavior, sampling uncertainty and reproducibility. | IN PROGRESS — [remaining queue refreshed](v10-remaining-scope-2026-11-28/README.md);next6.13 RNG then marked sections/companions;broader acceptance open |
| V11 | Visualization and accessibility | Render representative outputs and inspect data, labels, units, time zones, scale, readability and accessibility. | IN PROGRESS — selected Chapter 8/21 charts inspected; fresh dashboard and price-chart artifacts retained; [evidence](later-examples-2026-10-28/README.md) |
| V12 | Packaging and platform | Build and hash artifacts, install in clean environments, run outside checkout, review dependency versions and test supported operating systems. | IN PROGRESS — Chapter 5 offline fixture/env and regular installed-wheel workflows passed; cross-platform review pending |
| V13 | Security and privacy | Review secrets, sensitive data, file/network behavior, dependencies and evidence handling appropriate to the work. | IN PROGRESS — [scoped release safety/source scan](release-safety-audit-2026-12-21/README.md); three corrected teaching safety checks, selected call sites and credential patterns reviewed; [selected dependency advisory fixes and current package checks](dependency-safety-2026-12-21/README.md) verified; full dependency graph/advisory scan and broader privacy review pending |
| V14 | Editorial, source and copyright | Review clarity, consistency, accessibility, attribution, original expression and verified references. | IN PROGRESS — [scoped inventory](release-safety-audit-2026-12-21/README.md) confirms 322 sections with reference headings or companion links; clarified manuscript labels; [Chapter 13](ch13-claim-review-2026-12-21/README.md), [Chapter 12](ch12-claim-review-2026-12-21/README.md), [Chapter 11](ch11-claim-review-2026-12-21/README.md), [Chapter 10](ch10-claim-review-2026-12-21/README.md), [Chapter 9](ch09-claim-review-2026-12-21/README.md) and [Chapter 8](ch08-claim-review-2026-12-21/README.md) selected claims reviewed; [scoped Chapters 12–13 static render](ch12-ch13-render-2026-12-21/README.md) and Chapter 8–11 static render passed; remaining detailed claim/copyright/render review pending |
| V15 | Findings and remediation | Assign severity and owner, preserve failing evidence, fix or explicitly accept limitations, rerun affected checks and record disposition. | IN PROGRESS — runtime and documentation corrections recorded; scoped V01–V02 findings closed; broader reviews pending |
| V16 | Final acceptance | Reconcile all evidence against agreed criteria and obtain required independent review and decision. | NOT STARTED |

## Chapter-by-chapter progress

The runtime column reports only evidence explicitly reviewed for this tracker. **Not assessed here** means the tracker has not yet verified historical chapter-specific runs; it does not assert that no earlier tests were performed. The remaining review columns are intentionally not inferred from runtime results.

| Chapter | Topic | Reference runtime status and evidence | Math / model / data | Editorial / sources | Acceptance |
|---|---|---|---|---|---|
| 01 | Introduction to Python for Financial Mathematics | PASS (scoped) — 52 supplemental workflow cases covering 128 previously unmapped fences; [follow-up](early-examples-2026-10-28/README.md); earlier 11 selected example groups, 55 interactive cases and 17 compilation checks after a rounding-basis correction (F14); no unittest suite; [evidence](chapter-01-runtime/README.md) | V06 core answer/checklist review scoped; remainder and independent review pending | F26/F27 corrected; broader review pending | NOT CERTIFIED |
| 02 | Python Control Flow for Financial Models | PASS (scoped) — 31 supplemental workflows covering 173 previously unmapped fences; [follow-up](early-examples-2026-10-28/README.md); earlier 12 selected example groups, 12 controlled analyzer cases and 24 compilation checks; no unittest suite; [evidence](chapter-02-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 03 | Functions and Reusable Financial Models | PASS (scoped) — 15 supplemental workflows covering 104 previously unmapped fences and expected typing diagnostics; [follow-up](early-examples-2026-10-28/README.md); earlier 31 unit-test methods, 21 doctest examples, 9 standalone labs, selected snippets, project demonstration and 15 compilation checks; [evidence](chapter-03-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 04 | Python Data Structures for Financial Information | PASS (scoped) — 14 supplemental workflows / 49 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 101 reference tests, holdings-manager demonstration and 14 compilation checks; [evidence](chapter-04-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 05 | Modules, Packages, Environments, and Reproducibility | PASS (scoped) — 3 supplemental workflows / 4 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 80 distinct reference methods, 7 demonstrations and 3 offline workflows; regular-wheel project/extension checks passed (F13 resolved); [initial evidence](chapter-05-runtime/README.md) and [follow-up](chapter-05-runtime/backend-resolution/README.md) | Pending | Pending | NOT CERTIFIED |
| 06 | NumPy for Financial Mathematics | PASS — 148 reference tests, 16 demonstrations and 17 compilation checks; [evidence](chapter-06-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 07 | pandas for Financial Data Analysis | PASS (scoped) — 16 supplemental workflows / 40 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 156 reference tests, 17 demonstrations and 18 compilation checks; [evidence](chapter-07-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 08 | Visualization for Financial Mathematics | PASS (scoped) — 10 supplemental workflows / 21 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 132 extracted reference tests and dashboard visual inspection; [evidence](chapter-08-runtime/README.md); [current scoped claim/source/render review](ch08-claim-review-2026-12-21/README.md), 132 existing native methods and 336 independent comparisons passed | Pending | Pending | NOT CERTIFIED |
| 09 | Time Value of Money with Python | PASS — 152 extracted reference tests after formatting corrections; [evidence](chapter-09-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 10 | Cash Flows, Annuities, and Perpetuities | PASS — 174 extracted reference tests after corrections; [evidence](chapter-10-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 11 | Loans, Mortgages, and Amortization | PASS (scoped) — 1 supplemental workflows / 2 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 168 extracted reference tests; [evidence](chapter-11-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 12 | Fixed-Income Mathematics and Bond Analytics | PASS — 204 extracted reference tests; [evidence](chapter-12-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 13 | Returns and Investment Performance | PASS (scoped) — 4 supplemental workflows / 5 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 180 reference tests after correction; [evidence](chapter-13-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 14 | Probability for Financial Mathematics | PASS (scoped) — 3 supplemental workflows / 3 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 204 extracted reference tests; 14.03 exit-status fix; [evidence](chapter-14-runtime/README.md) and [chapter tracker](../chapter-14/QA-VALIDATION-TRACKER.md) | Pending | Pending | NOT CERTIFIED |
| 15 | Statistics for Financial Data | PASS (scoped) — 1 supplemental workflows / 1 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 180 reference tests after corrections; [evidence](chapter-15-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 16 | Portfolio Mathematics | PASS (scoped) — 1 supplemental workflows / 1 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 192 reference tests after two corrections; [evidence](chapter-16-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 17 | Numerical Methods with SciPy | PASS (scoped) — 11 supplemental workflows / 15 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 160 reference tests after correction; 17.15 snippet ran; [evidence](chapter-17-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 18 | Monte Carlo Simulation for Finance | PASS (scoped) — 7 supplemental workflows / 9 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 154 reference tests; 18.15 snippet ran; [evidence](chapter-18-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 19 | Financial Data Engineering Foundations | PASS — 158 reference tests; 19.15 snippet ran; [evidence](chapters-19-20-runtime/README.md) | Pending | Pending | NOT CERTIFIED |
| 20 | Testing and Engineering Financial Python | PASS — 204 reference tests across 16 suites; [evidence](chapters-19-20-runtime/README.md) and [initial run](initial-2026-10-27/README.md) | Pending | Pending | NOT CERTIFIED |
| 21 | Integrated Capstone: Financial Mathematics Toolkit | PASS (scoped) — 10 supplemental workflows / 19 mapped source fences; [follow-up](later-examples-2026-10-28/README.md); earlier 218 reference tests, including DST regressions; one chart inspected; [evidence](initial-2026-10-27/README.md) | 18 scoped workflows/720 local answers through21.18; standalone transition checks and independent references passed; [evidence](chapter-21-transition-review/README.md). F32/shared-input follow-up and comprehensive math/model/data review remain open | Pending | NOT CERTIFIED |

A chapter's runtime entry does not mean all snippets, lab steps, exercise answers, platforms or dependencies have been tested. Refer to each evidence record for the exact scope.

## Findings register

| ID | Finding | State / evidence | Remaining work |
|---|---|---|---|
| F01 | Section 21.13 could compare repeated local times in the wrong instant order during a daylight-saving transition. | Corrected to compare UTC instants; two regression checks passed in the scoped [Chapter 21 run](initial-2026-10-27/README.md). | Broader timestamp, data and platform review pending. |
| F02 | Section 17.12 asserted a price residual tighter than warranted by its default rate-width stopping tolerance. | Test requests a tighter width and separately checks residual; original failure and rerun are retained in [Chapter 17 evidence](chapter-17-runtime/README.md). | Independent solver, tolerance and range review pending. |
| F03 | Initial heuristic notation candidates were previously dismissed as false positives; parser-based review identified six actual formula-generated Markdown links. | Earlier disposition revised; accidental links corrected under F16 and initial evidence retained in the [structure/link audit](structure-and-links-2026-10-28/README.md). | External-reference review remains V03 work; scoped parser audit now passes. |
| F04 | Section 16.6's short-position test and worked answer omitted net covariance effects and expected 0.0576 instead of 0.0564. | Corrected test and worked calculation; original failure and rerun are retained in [Chapter 16 evidence](chapter-16-runtime/README.md). | Independent covariance and numerical review pending. |
| F05 | Section 16.9's invalid-input test expected an exception for a valid degenerate case where all weights have identical variance. | Test now checks the documented result; original failure and rerun are retained in [Chapter 16 evidence](chapter-16-runtime/README.md). | Broader review of degeneracy and numerical tolerances pending. |
| F06 | Section 15.3 compared a tiny floating-point variance of constant observations to zero exactly. | Test now uses an illustrative absolute tolerance; original failure and rerun are retained in [Chapter 15 evidence](chapter-15-runtime/README.md). | Broader numerical range and tolerance review pending. |
| F07 | Section 15.4 used an incorrect adjusted-kurtosis expected value, and centering identical decimal floats could produce a spurious nonzero moment. | Corrected benchmark and added a constant-input guard and regression case; [evidence](chapter-15-runtime/README.md). | Broader estimator and numerical stability review pending. |
| F08 | Section 14.3's standalone test runner returned exit code zero even when a test failed. | Runner now exits nonzero on failure; intentional failure probes and scoped rerun retained in [Chapter 14 evidence](chapter-14-runtime/README.md). | Broader automation and CI review pending. |
| F09 | Section 13.14 compared computed float returns with decimal literals using exact list equality. | Test now checks length and uses an absolute return tolerance; original failure and rerun retained in [Chapter 13 evidence](chapter-13-runtime/README.md). | Broader financial, numerical and performance-method review pending. |
| F10 | Section 10.1 used escaped Markdown backticks, preventing its reference code fences from rendering. | Markdown fences and inline code corrected; the extracted suite passed in [Chapter 10 evidence](chapter-10-runtime/README.md). | Broader Markdown and link review pending. |
| F11 | Section 10.7 lost precision near equal discount and growth rates when subtracting nearly equal logarithms. | Uses a stable log-ratio where representable; Decimal benchmark and fallback regressions passed; original failure retained in [Chapter 10 evidence](chapter-10-runtime/README.md). | Extreme inputs, error bounds and financial review pending. Section10.9: [confirmed follow-up and rerun](chapter-10-growing-perpetuities-review/README.md). |
| F12 | Sections 9.11–9.17 used escaped Markdown backticks, preventing fenced code and inline code from rendering as intended. | Backticks corrected; 152 Chapter 9 reference tests passed in [Chapter 9 evidence](chapter-09-runtime/README.md). | Broader Markdown, source and mathematical review pending. |
| F13 | Chapter 5.12 and companion were blocked by unavailable setuptools 84.0.0 in the original builder. | RESOLVED — exact wheel downloaded and verified against published PyPI SHA-256; dedicated builder passed 8 base and 12 extended installed tests plus CLI, origin and pip checks; [follow-up](chapter-05-runtime/backend-resolution/README.md). Original failure retained. | No remaining prerequisite blocker; wider platform, packaging and acceptance review pending. |
| F14 | Section 1.12 rounded profit/loss before classification and percentage-return calculation, turning a raw 0.004 gain on a 0.10 purchase into break-even and 0% instead of PROFIT and 4%. | CORRECTED — retains raw profit/loss for classification and return, rounds only the monetary display, and documents the basis; original gain/loss failures and 55-case rerun retained in [Chapter 1 evidence](chapter-01-runtime/README.md). | Broader numerical, financial and platform review pending. |
| F15 | Section 10.12 used an expanded heading instead of the exact locked title NPV. | Heading restored to the approved title; filename and section number retained; [evidence](structure-and-links-2026-10-28/README.md). | Broader editorial review pending. |
| F16 | Six formula expressions parsed as unintended internal links. | Corrected bracket escaping/native math fencing; zero remaining path findings in the scoped rerun; [evidence](structure-and-links-2026-10-28/README.md). | External sources and visual math rendering remain separate reviews. |
| F17 | Unescaped conditional-probability separators split six table rows into extra cells. | Escaped table separators; parsed table-column counts now agree; [evidence](structure-and-links-2026-10-28/README.md). | Broader probability and editorial review pending. |
| F18 | Legacy math delimiters did not use GitHub's documented math presentation syntax. | Normalized 221 display blocks and 347 inline expressions in 60 files; display bodies and existing fenced code preserved; [evidence](structure-and-links-2026-10-28/README.md). | MathJax/TeX visual and accessibility acceptance pending. |
| F19 | Indexes omitted 29 section links, two companion links and four chapter links, and retained stale runtime-pending statements. | Navigation repaired; 21 chapter evidence links added; 174 pending-runtime phrases made consistent with scoped runs; [evidence](structure-and-links-2026-10-28/README.md). | Ongoing index maintenance after future edits. |
| F20 | Section 20.14 cited the unavailable SR 11-7 page without identifying its replacement by SR 26-2. | Corrected to current SR 26-2 with the April 17, 2026 supersession date; historical attachment explicitly labelled; [evidence](external-references-2026-10-28/README.md). | Applicability/legal and independent model review remain outside this source audit. |
| F21 | Six Chapter 12 references used a Treasury interest-rate URL returning 404. | Updated to current Interest Rate Statistics; added precise curve methodology/FAQ sources where relevant; successful corrected probes retained in [evidence](external-references-2026-10-28/README.md). | Future availability and data-vintage review remain ongoing. |
| F22 | Two dictionary citations used a missing anchor in moving Python documentation. | Pinned to the Python 3.12 mapping-types anchor, which was found; [evidence](external-references-2026-10-28/README.md). | Supported-version semantics remain V04 work. |
| F23 | Some source labels implied a specific article while pointing to homepages or broader pages. | Added specific public CFA/GIPS topic sources, clarified background portals, and aligned Investor.gov/FINRA/NumPy labels; [evidence](external-references-2026-10-28/README.md). | Sentence-level source support and copyright review remain V07/V14 work. |

| F24 | Initial Chapter 21 assembly tested Section 21.3 tests against the later toolkit module, leaving the exact scaffold/example workflow unmapped. | RESOLVED (scoped) — exact Section 21.3 package assembled; example output and all 12 reference methods passed without skips; [evidence](coverage-and-labs-2026-10-28/README.md). | Broader per-example, lab-step and installed-platform coverage remains pending; existing test methods are not double counted. |

| F25 | New early-example validation harness had malformed oracle strings, a shared-state fixture error, a wrong valuation oracle and companion selection failure. | RESOLVED — original 67-case partial attempt (seven failures) retained; fixture/oracle syntax preflight, explicit assembly and rational benchmark added; final 98 workflows and two static checks passed; [evidence](early-examples-2026-10-28/README.md). | These were harness defects; manuscript code unchanged. Broader coverage and independent review remain pending. |

| F26 | Companion Solution 12 printed an incorrect unrounded compound-growth value. | CORRECTED — exact Fraction benchmark gives 6842.845252026368; the displayed $6,842.85 is unchanged; failing and passing comparisons retained in [V06 evidence](chapter-01-lab-answer-review/README.md). | Broader independent mathematical review remains pending. |
| F27 | Several companion answers omitted requested explanatory/display details, and two reflection-guide responses were absent. | CORRECTED (listed scope) — input display, explanatory categories/examples, grouped expression and reflection responses added; changed snippet revalidated and ledger hash updated; [evidence](chapter-01-lab-answer-review/README.md). | Integrated challenge implementations, section exercises and independent editorial review remain open. |

| F28 | Chapter 1 real notebook validation could not start a kernel in the QA runtime: socket/interface Operation not permitted, then kernel died before kernel_info. | OPEN ENVIRONMENT GAP — original failed attempt retained; 14 non-network checks passed; JupyterLab authenticated local HTTP now passed in the [2026-12-21 retry](chapter-01-environment-retry-2026-12-21/README.md); browser UI and Windows/macOS remain unexecuted; TCP/IPC notebook startup still blocked; [evidence](chapter-01-environment-review/README.md). | Run the retained notebook/interactive checks on a capable host and close the explicit platform checklist; do not infer notebook success from CLI availability. |

| F29 | Companion 2.13.6/7/11–13 omitted some requested boundary analysis or implementations. | SUPPLEMENTED (scoped) — prompt-aligned answers and implementations added in linked QA supplement; all 60 predicates passed; [evidence](chapter-02-conditions-review/README.md). Original code unchanged. | Remaining Chapter 2 exercise/project review and independent editorial acceptance remain open. |

| F30 | Several companion answers 2.13.14–32 provided results/principles without the full requested loop, output, period-0 or horizon/failure behavior. | SUPPLEMENTED (scoped) — runnable implementations and per-prompt reasoning linked; 106 predicates passed, including published numeric claims and exact rational benchmarks; [evidence](chapter-02-iteration-review/README.md). Original code unchanged. | Exercises 33–60, project/section checklists and independent editorial acceptance remain open. |

| F31 | Companion 2.13.33–60 includes rule/result-only answers and input-only integrated code; the model checklist omits explicit failure consequences. | SUPPLEMENTED (scoped) — full analyzer, applied/validation implementations, conceptual detail and review checklist linked; 133 predicates passed; [evidence](chapter-02-applied-review/README.md). Original numeric claims and source code unchanged. | Section 2.12 requirements, section checklists and independent acceptance remain open. |

| F32 | Section2.12 shared-input representation crash; broader parsing/context integration. | OPEN INTEGRATION — explicit Decimal guards now prevent21 individual andone aggregate representation crashes;38 corrected predicates/two runs and34-case/256-predicate regression pass. Original failures retained. [Follow-up](shared-input-f32-review/README.md) · [Historical evidence](chapter-02-project-review/README.md). | External parsing, currency/unit schema, Decimal context/traps/resources and independent integration acceptance remain open; no silent conversion policy introduced. |

| F33 | New Sections5.6–5.8 QA observer failed to restore direct-script sibling import semantics; evidence aggregation then tried decoding absent5.8 stdout. | RESOLVED QA HARNESS — low severity; owner QA executor; affected new harness against main `aae5aa16`; original observer/runner and reproduced failure retained in [failure/rerun record](chapter-05-environment-review/FAILURE-AND-RERUN.md). Observer now matches direct-file path/argv; source remains unchanged;27 final predicates pass. | Broader input/platform/independent acceptance remains open; this was not a manuscript defect. |

| F34 | New Section5.11 exercise runner selected the same whitespace.json input/output path and aborted after correct source exclusive-create rejection. | RESOLVED QA HARNESS — low severity; owner QA executor; baseline `015fa852`; original runner, reproduced child FileExistsError/validator rejection and corrected rerun retained in [failure record](chapter-05-repro-exercises/FAILURE-AND-RERUN.md). Distinct report filenames now used;7 final command expectations and54 predicates pass,9 existing methods rerun. Source unchanged. | Broader platform/input/independent acceptance remains open; no manuscript defect inferred. |

| F35 | Section6.17 Problem18 requested two list-to-list P&L functions, but the companion supplied only inline test expressions. | CORRECTED (scoped) — low instructional severity; owner manuscript maintainer/QA executor; baseline `ddb83924`; original20-method pass and failing prompt alignment retained in [F35 record](chapter-06-answer-review/FAILURE-AND-RERUN.md). Callable functions/list contracts/unequal-length checks added;20-method suite and same20 observer rerun pass;45 predicates pass; source ledger hash/history updated. | Arbitrary-input APIs, benchmark/platform and independent acceptance remain open. |

| F36 | New Section 6.7 exercise QA entered variance 4376 instead of independently derived 3616 for the five-scenario fixture. | RESOLVED QA HARNESS — low severity; owner QA executor; baseline `e2f090f789910a5dec18ffa72a7be615edbe0330`; original 26-pass/1-fail predicate run and corrected 27-pass rerun retained in [failure record](chapter-06-aggregation-exercises/FAILURE-AND-RERUN.md). Original source/demo/eight methods passed in both runs; manuscript unchanged. | Broader numerical/platform and independent acceptance remain open; no manuscript defect inferred. |

| F37 | New Section7.7 QA runner used re for an explicit-missing report,shadowing the regex module and causing UnboundLocalError before source execution. | RESOLVED QA HARNESS — low severity;owner QA executor;baseline `8cbba0741fd27713b7cf67b2c5d97c558a1b6e04`;[exact initial runner,reproduced traceback and corrected rerun](chapter-07-missingness-exercises/FAILURE-AND-RERUN.md) retained. Renamed local explicit_report;3 final commands,24 predicates and8 existing methods pass;source unchanged. | Broader numerical/input/platform and independent acceptance remain open;zero initial source commands or methods counted. |
| F38 | Section 7.15 admitted a cumulative return rounded to −100% on a strictly positive path whose adjacent returns were supported. | RESOLVED — Book 1 manuscript and existing regression method corrected; [initial failure and corrected rerun](chapter-07-price-return-exercises/README.md). |
| F39 | Section 8.1 could silently lose a plotted return when a finite fractional value overflowed during percentage conversion. | RESOLVED — source now rejects before drawing; [initial failure and corrected rerun](chapter-08-visualization-purpose-review/README.md). |
| F40 | Section 8.2 used a NumPy finiteness check incompatible with valid Fraction scalars and lacked a post-conversion range check. | RESOLVED — [initial failures and corrected rerun](chapter-08-matplotlib-fundamentals-review/README.md). |
| F41 | Section 8.9 rejected valid Fraction real scalars with TypeError in NumPy finiteness validation. | RESOLVED — [initial failure and corrected rerun](chapter-08-payoff-review/README.md); normalized scalar boundary and regression in existing method. |
| F42 | Section 8.10 rejected valid Fraction principal/rate inputs with TypeError in NumPy finiteness validation. | RESOLVED — [initial failure and corrected rerun](chapter-08-growth-curves-review/README.md); normalized scalar boundary and regression in existing method. |
| F43 | Section 8.11 rejected a valid Fraction principal with TypeError in NumPy finiteness validation. | RESOLVED — [initial failure and corrected rerun](chapter-08-scenarios-review/README.md); scalar normalization and regression in existing method. |
| F44 | Section 8.12 QA harness reconstructed an incorrect module filename, causing unittest import failure. | RESOLVED QA HARNESS — [initial runner, command failure and corrected rerun](chapter-08-chart-design-review/README.md); manuscript unchanged. |
| F45 | Chapter 8 answer-review QA reconstruction omitted prices.csv required at import by the separate project suite. | RESOLVED QA HARNESS — [initial runner/import failure and corrected rerun](chapter-08-answer-review/README.md); manuscript unchanged. |
| F46 | Nonzero Real inputs below float range became zero before principal/payment loss validation in Sections9.1,9.3,9.4,9.5,9.6,9.7,9.8,9.9,9.10,9.11,9.12. | RESOLVED — [four initial failures and corrected source reruns](chapter-09-present-value-review/README.md); scalar underflow rejection and assertions within existing methods; [9.12 follow-up](chapter-09-continuous-review/README.md); [9.11 follow-up](chapter-09-frequency-review/README.md); [9.10 follow-up](chapter-09-rate-conventions-review/README.md); [9.9 follow-up](chapter-09-npv-review/README.md); [9.8 follow-up](chapter-09-multiple-flows-review/README.md); [9.7 follow-up](chapter-09-discount-factors-review/README.md); [9.6 initial failure and rerun](chapter-09-future-value-review/README.md). Section 9.15 combined-module follow-up: [initial failures, QA correction and final rerun](chapter-09-tvm-functions-review/README.md). Section9.16 confirmed follow-up: [initial failures and corrected source](chapter-09-project-review/RUNTIME-REVIEW.md). |
| F47 | Section 9.11 reverse nominal conversion silently returned zero for nonzero float effective rate5e-324 at frequency12 due intermediate underflow. | RESOLVED — [initial failure and corrected rejection](chapter-09-frequency-review/README.md); regression in existing method, not a new unique method. Section 9.15 combined-module follow-up: [initial failures, QA correction and final rerun](chapter-09-tvm-functions-review/README.md). |
| F48 | Section 9.13 silently returned zero inferred rates after nominal total-period overflow or nonzero-growth division underflow. | RESOLVED — [five initial failures and corrected rejection](chapter-09-solving-rate-review/README.md); total-period and zero-result checks, regression assertions in existing method. Section 9.15 combined-module follow-up: [initial failures, QA correction and final rerun](chapter-09-tvm-functions-review/README.md). Section9.16 confirmed follow-up: [initial failures and corrected source](chapter-09-project-review/RUNTIME-REVIEW.md). |
| F49 | Section 9.14 erased nearby-balance log growth, missed opposed-target reachability, and silently returned zero after division underflow/nonfinite nominal growth. | RESOLVED — [five initial failures and corrected rerun](chapter-09-solving-time-review/README.md); stable nearby log ratio, finite-factor and nonzero-time safeguards with existing-method regressions. Section 9.15 combined-module follow-up: [initial failures, QA correction and final rerun](chapter-09-tvm-functions-review/README.md). Section9.16 confirmed follow-up: [initial failures and corrected source](chapter-09-project-review/RUNTIME-REVIEW.md). |
| F50 | Section9.16 CSV ingestion ignored surplus fields and lost nonzero amount/negative time values during float conversion before validation. | RESOLVED (scoped) — medium instructional/data-integrity severity; owner manuscript maintainer/QA executor; baseline0e875ff0; surplus fields rejected and Decimal lexical/range boundary added; [three initial CSV failures and corrected rerun](chapter-09-project-review/RUNTIME-REVIEW.md), genuine zeros retained. |
| F51 | Section9.17 Problem20 asks for computed NPV but its answer stopped at the formula and an evaluation instruction. | RESOLVED (scoped) — low instructional severity; owner manuscript maintainer/QA executor; baselinebaf06212851ca7949fad4376e4b9857184fb1cb9; [initial prompt-alignment failure and corrected run](chapter-09-answer-review/README.md); independently derived31.819158817… and added31.8192 USD display; Python source unchanged. |
| F52 | Section10.2 NPV silently returned zero after discount-factor or nonzero PV underflow. | RESOLVED (scoped) — medium severity; owner manuscript maintainer/QA executor; baseline329a968b; [two initial failures and corrected source](chapter-10-timelines-review/README.md); explicit factor/value range guards and regressions in existing method. |
| F53 | Section10.2 skipped origin/basis validation on empty schedules and accepted datetime values whose intraday elapsed time was truncated. | RESOLVED (scoped) — medium input-contract severity; owner manuscript maintainer/QA executor; baseline329a968b; [four initial failures and corrected source](chapter-10-timelines-review/README.md); explicit calendar-date contract and unconditional schedule configuration validation. Section10.11: [confirmed follow-up and rerun](chapter-10-irregular-cash-flows-review/README.md). |
| F54 | Section10.3 lost representable payments through tiny-rate multiplication before division, returned unchecked infinity at zero rate, and silently lost nonzero timeline values. | RESOLVED (scoped) — medium numerical/instructional severity; owner manuscript maintainer/QA executor; baselinebad500a1; [six initial failures and corrected source](chapter-10-level-annuities-review/README.md); factor-first ordering and factor/result guards, with regressions in existing method. [Section10.4 follow-up](chapter-10-ordinary-annuities-review/README.md) records five further initial failures and corrected source. Section10.5 confirmed follow-up: [initial failures and corrected source](chapter-10-annuities-due-review/README.md). Section10.6 confirmed follow-up: [initial failures and corrected source](chapter-10-deferred-annuities-review/README.md). Section10.7: [confirmed follow-up and rerun](chapter-10-growing-annuities-review/README.md). Section10.8: [confirmed follow-up and rerun](chapter-10-perpetuities-review/README.md). Section10.9: [confirmed follow-up and rerun](chapter-10-growing-perpetuities-review/README.md). Section10.10: [confirmed follow-up and rerun](chapter-10-payment-stream-values-review/README.md). Section10.11: [confirmed follow-up and rerun](chapter-10-irregular-cash-flows-review/README.md). Section10.12: [confirmed follow-up and rerun](chapter-10-npv-review/README.md). Section10.13: [confirmed follow-up and rerun](chapter-10-irr-review/README.md). Section10.14: [confirmed follow-up and rerun](chapter-10-engine-project-review/README.md). Section10.15: [assessment rerun](chapter-10-applied-answers-review/README.md). Section11.1: [confirmed follow-up](chapter-11-loan-mathematics-review/README.md). Section11.2: [confirmed follow-up and rerun](chapter-11-loan-variables-review/README.md). Section11.3: [confirmed follow-up and rerun](chapter-11-level-payment-review/README.md). Section11.4: [confirmed follow-up and rerun](chapter-11-payment-solver-review/README.md). Section11.5: [confirmed follow-up and rerun](chapter-11-interest-principal-review/README.md). Section11.6: [confirmed follow-up and rerun](chapter-11-outstanding-balance-review/README.md). Section11.7: [confirmed follow-up and rerun](chapter-11-amortization-schedule-review/README.md). Section11.8: [confirmed follow-up and rerun](chapter-11-mortgages-review/README.md). Section11.9: [confirmed follow-up and rerun](chapter-11-prepayment-review/README.md). Section11.10: [confirmed follow-up and rerun](chapter-11-refinancing-review/README.md). Section11.11: [confirmed follow-up and rerun](chapter-11-borrowing-cost-review/README.md). Section11.12: [confirmed follow-up and rerun](chapter-11-rounding-review/README.md). Section11.13: [confirmed follow-up and rerun](chapter-11-analyzer-review/README.md). Section11.14: [confirmed follow-up and rerun](chapter-11-applied-answers-review/README.md). Section12.1: [confirmed follow-up and rerun](chapter-12-fixed-income-intro-review/README.md). Section12.2: [confirmed follow-up and rerun](chapter-12-bond-cash-flows-review/README.md). Section12.3: [confirmed follow-up and rerun](chapter-12-coupon-bonds-review/README.md). Section12.4: [confirmed follow-up and rerun](chapter-12-zero-coupon-review/README.md). Section12.5: [confirmed follow-up and rerun](chapter-12-bond-pricing-review/README.md). Section12.6: [confirmed follow-up and rerun](chapter-12-ytm-review/README.md). Section12.7: [confirmed follow-up and rerun](chapter-12-yield-price-review/README.md). Section12.8: [confirmed follow-up and rerun](chapter-12-accrued-interest-review/README.md). Section12.9: [confirmed follow-up and rerun](chapter-12-duration-review/README.md). Section12.10: [confirmed follow-up and rerun](chapter-12-modified-duration-review/README.md). Section12.11: [confirmed follow-up and rerun](chapter-12-convexity-review/README.md). Section12.12: [confirmed follow-up and rerun](chapter-12-interest-rate-sensitivity-review/README.md). Section12.13: [confirmed follow-up and rerun](chapter-12-yield-curves-review/README.md). Section12.14: [confirmed follow-up and rerun](chapter-12-discount-factors-review/README.md). Section12.15: [confirmed follow-up and rerun](chapter-12-forward-rates-review/README.md). Section12.16: [confirmed follow-up and rerun](chapter-12-bond-engine-review/README.md). Section12.17: [confirmed follow-up and rerun](chapter-12-applied-answers-review/README.md). Section13.1: [follow-up](chapter-13-investment-returns-review/README.md). Section13.2: [confirmed follow-up and rerun](chapter-13-simple-returns-review/README.md). Section13.3: [confirmed follow-up and rerun](chapter-13-gross-returns-review/README.md). Section13.4: [confirmed follow-up and rerun](chapter-13-log-returns-review/README.md). Section13.5: [confirmed follow-up and rerun](chapter-13-multi-period-review/README.md). Section13.6: [confirmed follow-up and rerun](chapter-13-annualization-review/README.md). Section13.7: [confirmed follow-up and rerun](chapter-13-dividend-returns-review/README.md). Section13.8: [confirmed follow-up and rerun](chapter-13-mean-returns-review/README.md). Section13.9: [confirmed follow-up and rerun](chapter-13-twr-review/README.md). Section13.10: [confirmed follow-up and rerun](chapter-13-mwr-review/README.md). Section13.11: [confirmed follow-up and rerun](chapter-13-volatility-review/README.md). Section13.12: [confirmed follow-up and rerun](chapter-13-drawdowns-review/README.md). Section13.13: [confirmed follow-up and rerun](chapter-13-risk-adjusted-review/README.md). Section13.14: [confirmed follow-up and rerun](chapter-13-analyzer-review/README.md). Section13.15: [confirmed follow-up and rerun](chapter-13-applied-answers-review/README.md). |
| F55 | Section10.4 inverse-payment solver accepted bool/nonfinite targets and returned unchecked zero/infinity after output range loss. | RESOLVED (scoped) — medium numerical/input severity; owner manuscript maintainer/QA executor; baseline40095cc4; [five initial failures and corrected source](chapter-10-ordinary-annuities-review/README.md); shared input/result validation and regressions in existing method. Section10.5 confirmed follow-up: [initial failures and corrected source](chapter-10-annuities-due-review/README.md). Section10.6 confirmed follow-up: [initial failures and corrected source](chapter-10-deferred-annuities-review/README.md). |
| F56 | Section10.4 FV unnecessarily depended on a representable PV and failed for a finite long negative-rate future value. | RESOLVED (scoped) — medium numerical severity; owner manuscript maintainer/QA executor; baseline40095cc4; [initial exception and corrected finite-series result](chapter-10-ordinary-annuities-review/README.md); direct FV factor with existing-method regression. Section10.5 confirmed follow-up: [initial failures and corrected source](chapter-10-annuities-due-review/README.md). Section10.6 confirmed follow-up: [initial failures and corrected source](chapter-10-deferred-annuities-review/README.md). Section10.7: [confirmed follow-up and rerun](chapter-10-growing-annuities-review/README.md). Section10.8: [confirmed follow-up and rerun](chapter-10-perpetuities-review/README.md). Section10.9: [confirmed follow-up and rerun](chapter-10-growing-perpetuities-review/README.md). Section10.10: [confirmed follow-up and rerun](chapter-10-payment-stream-values-review/README.md). Section10.11: [confirmed follow-up and rerun](chapter-10-irregular-cash-flows-review/README.md). Section10.12: [confirmed follow-up and rerun](chapter-10-npv-review/README.md). Section10.13: [confirmed follow-up and rerun](chapter-10-irr-review/README.md). Section10.14: [confirmed follow-up and rerun](chapter-10-engine-project-review/README.md). Section10.15: [assessment rerun](chapter-10-applied-answers-review/README.md). Section11.1: [confirmed follow-up](chapter-11-loan-mathematics-review/README.md). Section11.2: [confirmed follow-up and rerun](chapter-11-loan-variables-review/README.md). Section11.3: [confirmed follow-up and rerun](chapter-11-level-payment-review/README.md). Section11.4: [confirmed follow-up and rerun](chapter-11-payment-solver-review/README.md). Section11.6: [confirmed follow-up and rerun](chapter-11-outstanding-balance-review/README.md). Section11.10: [confirmed follow-up and rerun](chapter-11-refinancing-review/README.md). Section11.13: [confirmed follow-up and rerun](chapter-11-analyzer-review/README.md). Section11.14: [confirmed follow-up and rerun](chapter-11-applied-answers-review/README.md). |
| F57 | Section10.9 due PV accepted a boolean initial payment after arithmetic converted it to a numeric value. | RESOLVED (scoped) — input-contract defect; baseline5813a24f; [initial acceptance and corrected rejection](chapter-10-growing-perpetuities-review/README.md). |
| F58 | Section10.9 P11 described increasing PV without conditioning on the sign of the fixed first payment. | RESOLVED (scoped) — answer-alignment defect; baseline5813a24f; [initial wording, corrected signed reasoning and numerical probes](chapter-10-growing-perpetuities-review/ANSWERS.md). |
| F59 | Section10.12 PI replaced the initial amount before validating finiteness, accepting infinite and NaN costs. | RESOLVED (scoped) — input-contract defect; baseline503edbdc; [initial and corrected evidence](chapter-10-npv-review/README.md). |
| F60 | Section10.13 bisection could accept a wrong scaled root or same-sign bracket and overflow when averaging finite endpoints. | RESOLVED (scoped) — numeric solver defect; baseline7725bff3; [three initial failures and corrected checks](chapter-10-irr-review/README.md). Section10.14: [confirmed follow-up and rerun](chapter-10-engine-project-review/README.md). Section10.15: [assessment rerun](chapter-10-applied-answers-review/README.md). |
| F61 | Section10.13 accepted infinite tolerance and boolean rate, flow and iteration inputs. | RESOLVED (scoped) — solver contract defect; baseline7725bff3; [four initial failures and corrected rejections](chapter-10-irr-review/README.md). Section10.14: [confirmed follow-up and rerun](chapter-10-engine-project-review/README.md). Section10.15: [assessment rerun](chapter-10-applied-answers-review/README.md). |
| F62 | Section10.14 reported one IRR for a stream whose net amount is exactly zero at every date. | RESOLVED (scoped) — indeterminate-root contract; baseline12c27a35; [initial result and corrected rejection](chapter-10-engine-project-review/README.md). Section10.15: [assessment rerun](chapter-10-applied-answers-review/README.md). |
| F63 | Section10.14 schedule builders skipped payment validation on empty input or coerced a boolean first payment; IRR accessed record fields before type validation. | RESOLVED (scoped) — input-contract defect; baseline12c27a35; [four initial failures and corrected rejections](chapter-10-engine-project-review/README.md). Section10.15: [assessment rerun](chapter-10-applied-answers-review/README.md). |
| F64 | Section10.15 left eight requested numerical answers unfinished and described comparing absolute NPVs. | RESOLVED (scoped) — [independent rounded values, signed comparison and rerun](chapter-10-applied-answers-review/README.md). |
| F65 | Section10.15 bisection consumed a one-shot stream at the first endpoint and could return a false endpoint root. | RESOLVED (scoped) — [initial iterator result and corrected materialization](chapter-10-applied-answers-review/README.md). |
| F66 | Section11.1 subtracted nearly equal values, losing a nonzero near-payoff balance or first principal repayment. | RESOLVED (scoped) — [independent schedule, initial and corrected cases](chapter-11-loan-mathematics-review/README.md). Section11.2: [confirmed follow-up and rerun](chapter-11-loan-variables-review/README.md). Section11.3: [confirmed follow-up and rerun](chapter-11-level-payment-review/README.md). Section11.4: [confirmed follow-up and rerun](chapter-11-payment-solver-review/README.md). Section11.5: [confirmed follow-up and rerun](chapter-11-interest-principal-review/README.md). Section11.6: [confirmed follow-up and rerun](chapter-11-outstanding-balance-review/README.md). Section11.7: [confirmed follow-up and rerun](chapter-11-amortization-schedule-review/README.md). Section11.13: [confirmed follow-up and rerun](chapter-11-analyzer-review/README.md). Section11.14: [confirmed follow-up and rerun](chapter-11-applied-answers-review/README.md). |
| F67 | Section11.4 first_interest skipped loan-input validation. | RESOLVED (scoped) — [initial invalid-input acceptances and corrected rejections](chapter-11-payment-solver-review/README.md). |
| F68 | Section11.5 printed three inconsistent cents values across rows 2 and 3 of its allocation table. | RESOLVED (scoped) — [exact schedule and original/corrected display checks](chapter-11-interest-principal-review/README.md). Section11.7: [confirmed follow-up and rerun](chapter-11-amortization-schedule-review/README.md). |
| F69 | Section11.6 accepted extra principal above the modeled balance by an absolute tolerance. | RESOLVED (scoped) — [initial overpayment acceptances and corrected rejection](chapter-11-outstanding-balance-review/README.md). |
| F70 | Section11.7 rounded a binary-float installment, used unbooked principal for the installment, accepted a zero booked opening, and failed on a finite large cent balance. | RESOLVED (scoped) — [booked-cent policy, baseline failures and rational benchmark](chapter-11-amortization-schedule-review/README.md). Section11.12: [confirmed follow-up and rerun](chapter-11-rounding-review/README.md). |
| F71 | Section11.8 could accept a fractional decimal payment count after float multiplication rounded it to a whole number. | RESOLVED (scoped) — [original acceptance, exact term conversion and corrected rerun](chapter-11-mortgages-review/README.md). |
| F72 | Section11.9 used an absolute payoff cutoff that erased positive residual balances. | RESOLVED (scoped) — [initial false payoff and corrected exact recurrence](chapter-11-prepayment-review/README.md). Section11.13: [confirmed follow-up and rerun](chapter-11-analyzer-review/README.md). Section11.14: [confirmed follow-up and rerun](chapter-11-applied-answers-review/README.md). |
| F73 | Section11.10 accepted nonboolean fee-financing flags and lost exact payment differences or whole-period thresholds to float rounding. | RESOLVED (scoped) — [original failures, rational comparison and corrected rerun](chapter-11-refinancing-review/README.md). Section11.13: [confirmed follow-up and rerun](chapter-11-analyzer-review/README.md). |
| F74 | Section11.11 lost tiny positive roots, failed to bracket a large finite root, and accepted invalid present-value or annualization inputs. | RESOLVED (scoped) — [original failures, independent roots and corrected rerun](chapter-11-borrowing-cost-review/README.md). Section11.14: [confirmed follow-up and rerun](chapter-11-applied-answers-review/README.md). |
| F75 | Section11.12 used assertions for reconciliation, allowing inconsistent rows under Python optimization. | RESOLVED (scoped) — [optimized acceptance and corrected explicit rejection](chapter-11-rounding-review/README.md). |
| F76 | Section11.13 audit accepted inconsistent schedule composition, period labels and false payoff; demo omitted the intermediate balance step. | RESOLVED (scoped) — [audit, demo and corrected rerun](chapter-11-analyzer-review/README.md). |
| F77 | Section11.14 accepted invalid input types and omitted numeric refinancing and applied-case outputs. | RESOLVED (scoped) — [assessment and output rerun](chapter-11-applied-answers-review/README.md). |
| F78 | Section12.1 accepted fractional or zero payment counts and used a tolerance that could misclassify a non-par price. | RESOLVED (scoped) — [whole-period and exact-classification rerun](chapter-12-fixed-income-intro-review/README.md). Section12.2: [confirmed follow-up and rerun](chapter-12-bond-cash-flows-review/README.md). Section12.3: [confirmed follow-up and rerun](chapter-12-coupon-bonds-review/README.md). |
| F79 | Section12.2 accepted mismatched schedule/discount frequency and invalid bullet rows or nonfinite totals. | RESOLVED (scoped) — [row contract and corrected rerun](chapter-12-bond-cash-flows-review/README.md). |
| F80 | Section12.3 lost small coupon income when subtracting face from a rounded nominal total. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-coupon-bonds-review/README.md). |
| F81 | Section12.4 lost finite yields or sensitivities through intermediate range loss and accepted boolean sensitivity rates. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-zero-coupon-review/README.md). |
| F82 | Section12.5 accepted mismatched frequency or malformed cash-flow rows, cancelled tiny yield shocks, and did not supply the curve fixture its project called for. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-bond-pricing-review/README.md). |
| F83 | Section12.6 used an absolute residual floor and a fixed bracket ceiling, accepted invalid solver inputs, and could return a yield without checking the final repricing residual. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-ytm-review/README.md). |
| F84 | Section12.7 finite differences could lose derivatives to intermediate rounding and accepted boolean steps. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-yield-price-review/README.md). |
| F85 | Section12.8 accepted timestamps as calendar dates and silently truncated elapsed partial days. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-accrued-interest-review/README.md). |
| F86 | Section12.9 accepted boolean yield shocks in the first-order price-change helper. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-duration-review/README.md). |
| F87 | Section12.10 divided before validating frequency and lost tiny exact shock changes to rounded price subtraction. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-modified-duration-review/README.md). |
| F88 | Section12.11 cancelled tiny relative repricing changes and could report nonfinite approximations next to a finite exact scenario. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-convexity-review/README.md). |
| F89 | Section12.12 shifted explicit frequencies into the shock slot, lacked portfolio base analytics, and lost tiny exact changes. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-interest-rate-sensitivity-review/README.md). |
| F90 | Section12.13 showed incorrect two-year price rounding, accepted invalid spot nodes and lost small forwards to factor rounding. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-yield-curves-review/README.md). |
| F91 | Section12.14 fixed periodic multi-flow valuation at semiannual frequency and could return an inverted quote rounded to the excluded rate boundary. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-discount-factors-review/README.md). |
| F92 | Section12.15 accepted unnormalized time-zero factors, bypassed validation of the supplied start quote and lost tiny forwards before reporting. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-forward-rates-review/README.md). |
| F93 | Section12.16 accepted incorrect small-notional roots, unchecked tolerances and lost tiny shocks after float conversion. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-12-bond-engine-review/README.md). |
| F94 | Section12.17 omitted executable case outputs, accepted an unnormalized time-zero factor, and cancelled tiny price changes. | RESOLVED (scoped) — [assessment and corrected case rerun](chapter-12-applied-answers-review/README.md). |
| F95 | Section13.1 lost small gains, accepted losses below the unlevered boundary and misdescribed the linked account example. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-investment-returns-review/README.md). Section13.2: [confirmed follow-up and rerun](chapter-13-simple-returns-review/README.md). Section13.3: [confirmed follow-up and rerun](chapter-13-gross-returns-review/README.md). Section13.7: [confirmed follow-up and rerun](chapter-13-dividend-returns-review/README.md). |
| F96 | Section13.2 lost small FX returns, accepted negative terminal wealth and omitted worked project totals. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-simple-returns-review/README.md). |
| F97 | Section13.3 cancelled tiny geometric gains and could report total loss for positive annualized gross growth. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-gross-returns-review/README.md). |
| F98 | Section13.4 lost finite log ratios or aggregate small changes, allowed inverse saturation and misrounded a worked log. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-log-returns-review/README.md). |
| F99 | Section13.5 lost tiny linked gains or reported false total loss, and the project stopped before final reconciliation. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-multi-period-review/README.md). |
| F100 | Section13.6 stopped validation at total loss, silently truncated timestamps and misstated the 90-day annualization. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-annualization-review/README.md). |
| F101 | Section13.7 lost tiny dividend returns and could report total loss despite positive terminal value. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-dividend-returns-review/README.md). |
| F102 | Section13.8 lost finite wealth after rounded cumulative saturation and omitted the final diagnostic outputs. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-mean-returns-review/README.md). |
| F103 | TWR arithmetic erased small returns, overflowed before offsetting terms, or rounded positive gross to total loss; mini-project lacked event-order keys and worked index. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-twr-review/README.md). |
| F104 | MWR bisection returned scale-dependent or unidentified roots, mishandled dated endpoints and date order, and two worked rates were incorrect. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-mwr-review/README.md). Section13.14: [confirmed follow-up and rerun](chapter-13-analyzer-review/README.md). Section13.15: [confirmed follow-up and rerun](chapter-13-applied-answers-review/README.md). |
| F105 | Volatility arithmetic erased tiny or near-offset dispersion and failed on representable extreme values; downside accepted a non-boolean sample flag. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-volatility-review/README.md). |
| F106 | Drawdowns erased tiny losses or recovery gains, reported false depletion or out-of-range wealth, and misdated a later episode after an equal-peak recovery. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-drawdowns-review/README.md). |
| F107 | Risk metrics erased dispersion or drawdowns, overflowed before producing finite results, and accepted invalid annualization controls. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-risk-adjusted-review/README.md). |
| F108 | Analyzer precision and input handling diverged from the chapter methods; scaled IRR could return a false root, Dataset C printed an incorrect rate, and reporting omitted annualized volatility or discarded defined results. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-analyzer-review/README.md). |
| F109 | Assessment listing inherited precision and IRR scale defects, accepted coerced inputs, and omitted or misstated applied answers. | RESOLVED (scoped) — [original failures and corrected rerun](chapter-13-applied-answers-review/README.md). |
| F110 | Scenario analytics used unnormalized near-unit weights and overflowed before weighting or averaging; tiny nonzero metrics could round to zero. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-scenario-probability-review/README.md). |
| F111 | Invalid Cartesian axes could silently produce incomplete or repeated outcomes, and accepted near-unit mass could give a probability above one. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-sample-spaces-review/README.md). |
| F112 | Probability rules could conceal unknown event members, return mass above one, or classify rare dependent events as independent by default. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-probability-rules-review/README.md). |
| F113 | Conditional probability could conceal undeclared outcomes, mishandle single-pass regimes or near-unit mass, and reject positive evidence after premature rounding. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-conditional-probability-review/README.md). |
| F114 | Independence lab erased tiny union probabilities, hid rare dependence and undeclared conditional outcomes, and did not normalize accepted mass. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-independence-review/README.md). |
| F115 | Random-variable aggregation could merge distinct integer payoffs, overflow before weighting, or use unnormalized near-unit probability mass. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-random-variables-review/README.md). |
| F116 | Discrete PMF arithmetic could overflow before weighting or binomial scaling, erase small dispersion and use unnormalized near-unit mass. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-discrete-review/README.md). |
| F117 | Exponential interval and density arithmetic could erase representable tails, and unreportable waiting times were not rejected. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-continuous-review/README.md). |
| F118 | Expected-value paths could erase representable differences, overflow before discounting, and use unnormalized near-unit weights. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-expected-value-review/README.md). |
| F119 | Variance calculations lost small dispersion and could overflow or underflow before reporting a representable standard deviation. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-variance-review/README.md). |
| F120 | Covariance and correlation lost scale information and could accept infeasible portfolio covariance. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-covariance-review/README.md). |
| F121 | Distribution formulas could overflow intermediate binomial coefficients or CDF standardization, and erase representable normal tails. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-distribution-survey-review/README.md). |
| F122 | Normal intervals and quantiles could erase tail mass or overflow before standardization; some unreportable draws were not rejected. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-normal-review/README.md). |
| F123 | Sampling could overflow before scaling weights or averaging, and interpolation or confidence intervals could return infinity. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-sampling-review/README.md). |
| F124 | Random-generation examples could overflow before scaling or averaging, erase tiny paired shifts, or return infinite draws. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-rng-review/README.md). |
| F125 | Simulator summary and stress arithmetic could overflow or lose spread, and the manifest could discard one-pass inputs. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-simulator-review/README.md). |
| F126 | Chapter assessment inherited precision, range and one-pass-input defects in probability and sampling methods. | RESOLVED (scoped) — [baseline and corrected rerun](chapter-14-applied-answers-review/README.md). |
| F127 | Descriptive summaries lost integer spread or overflowed before averaging; compounded return reporting could erase small changes or misstate total loss. | RESOLVED (scoped) — [baseline and rerun](chapter-15-descriptive-review/README.md). |
| F128 | Mean/median/quantile routines overflowed intermediate arithmetic, lost integer ranks, and selected the wrong nearest rank at a decimal boundary; lab metadata and weighted inputs were underspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-quantiles-review/README.md). |
| F129 | Dispersion routines lost integer spread, overflowed or underflowed intermediate arithmetic, and accepted infeasible small-scale covariances; project inputs were underspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-variance-review/README.md); observer arithmetic correction retained separately. |
| F130 | Shape statistics lost integer-offset spread and overflowed/underflowed higher powers; project stress values and supplemental output boundaries were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-shape-review/README.md). |
| F131 | Covariance routines lost integer spread, failed correlation at extreme scales, and overflowed portfolio cancellation; timestamp alignment contract overstated numeric validation. | RESOLVED (scoped) — [baseline and rerun](chapter-15-covariance-review/README.md). |
| F132 | Correlation routines lost integer order and spread, overflowed/underflowed products, and accepted decimal constants as nonconstant; lab fixtures and window sizes were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-correlation-review/README.md). |
| F133 | Sampling routines lost integer identities/spread or overflowed/underflowed; finite-population correction mismatched the sample-SD denominator, and project sampling inputs were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-sampling-estimation-review/README.md). |
| F134 | Confidence routines lost integer spread or small SE, overflowed interpolation/bootstrap/Wilson arithmetic, and silently collapsed positive-width intervals; project metadata and sampling parameters were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-confidence-review/README.md). |
| F135 | Hypothesis routines lost integer spread/signs, failed tiny or large t ratios, accepted decimal constants and silently erased positive tail probabilities; exercise 23 mislabeled post-selection as look-ahead bias. | RESOLVED (scoped) — [baseline and rerun](chapter-15-hypothesis-review/README.md). |
| F136 | OLS routines lost predictor precision, accepted decimal constant predictors, overflowed fits/prediction/RMSE or erased small errors; project windows, holdout and baseline were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-regression-review/README.md). |
| F137 | Return routines erased integer price increments/spread, overflowed or underflowed logs/moments/ES, selected wrong decimal tail ranks and falsely rounded positive wealth to total loss; project data and conventions were underspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-return-statistics-review/README.md). |
| F138 | Rolling routines lost integer spread, overflowed/underflowed moments and correlations, mishandled decimal constants, falsely reported total loss and invented an empty lag element; project data/timing contracts were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-rolling-review/README.md). |
| F139 | Timing audit accepted invalid clocks and missed repeated-hour leakage; means/ACF/overlap arithmetic failed at extreme scales and erased small multiplicity thresholds; project real-data acceptance claims were underspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-15-pitfalls-review/README.md). |
| F140 | Toolkit CSV loader accepted invalid dates/schema/extra values; numeric routines lost precision, mishandled constants/rank boundaries, overflowed and collapsed valid CIs; project acceptance scope needed separation from real-data readiness. | RESOLVED (scoped) — [baseline and rerun](chapter-15-toolkit-review/README.md). |
| F141 | Assessment routines lost precision or overflowed, mishandled constants, erased thresholds and falsely reported total loss; applied references omitted requested numeric/array outputs and stress policy. | RESOLVED (scoped) — [baseline and rerun](chapter-15-applied-answers-review/README.md). |
| F142 | Portfolio helpers rejected allowed tuple/list combinations, overflowed before cancellation/normalization, accepted invalid policy controls and erased positive allocations; lab rebalance inputs/cost funding were unspecified. | RESOLVED (scoped) — [baseline and rerun](chapter-16-fundamentals-review/README.md). |
| F143 | Weight/exposure/trade routines lost precision, overflowed before reportable normalization/trades, accepted invalid policies and amplified tolerated weight residuals into cash imbalances; lab rebalance stages and funded costs were ambiguous. | RESOLVED (scoped) — [baseline and rerun](chapter-16-weights-review/README.md). |
| F144 | Return/path helpers erased tiny gains, overflowed before cancellation or bankruptcy, created tolerance-based gains and inconsistently handled depletion/domain policies; one existing contribution test hardcoded floating-point noise. | RESOLVED (scoped) — [baseline and rerun](chapter-16-return-review/README.md). |
| F145 | Expectation/scenario routines overflowed before cancellation/weighting, lost forecast-error precision, used nonunit tolerated probability mass and implicit signed policy, and mishandled malformed shapes; lab model dimensions and one historical-mean test expectation were inconsistent. | RESOLVED (scoped) — [baseline and rerun](chapter-16-expectation-review/README.md). |
| F146 | Covariance and quadratic forms lost integer precision or overflowed before reporting, invalid matrices passed untested directions and correlation shape/finite checks were absent; scaled PSD and output contracts now explicit, with initial QA serialization failure retained separately. | RESOLVED (scoped) — [baseline and rerun](chapter-16-covariance-review/README.md). |
| F147 | Variance/attribution routines lost integer precision, overflowed intermediate arithmetic, amplified tolerated budgets and hid negative tiny variance; policy/tolerance/output contracts corrected, full-matrix screening added beyond the disclosed original boundary, and QA finite-range expectation failure retained separately. | RESOLVED (scoped) — [baseline and rerun](chapter-16-variance-review/README.md). |
| F148 | Volatility/realized/scaling routines lost precision, overflowed/underflowed before roots and accepted invalid policies; full-matrix screening and output reconciliation added, including a retained Section 16.6 attribution-reporting follow-up failure, with distinct lab targeting models. | RESOLVED (scoped) — [baseline and rerun](chapter-16-volatility-review/README.md). |
| F149 | Diversification routines amplified budget residuals, erased tiny benefits and mishandled underflow/overflow, generated equicorrelation endpoints outside bounds after float reporting, and lacked arbitrary-matrix PSD screening; baseline and boundary transition retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-diversification-review/README.md). |
| F150 | Two-asset solvers erased small distinct means/denominators, falsely classified degeneracy, overflowed squares/hedges, lost integer precision and accepted nonboolean policies; finite-report and displayed-budget contracts corrected with baseline retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-two-asset-review/README.md). |
| F151 | Multi-asset routines amplified weight/probability residuals, overflowed allocations/scenario moments, lost integer precision and mishandled reporting/container contracts; full PSD and explicit scenario permission added, with local source API chain and distinct forecasts validated. | RESOLVED (scoped) — [baseline and rerun](chapter-16-multi-asset-review/README.md). |
| F152 | Correlation routines lost integer precision, overflowed/underflowed moments and erased valid SD; tolerated weights/correlation bounds were unnormalized and invalid tiny forms accepted; full PSD screening and explicit lab models added, with separate QA oracle failure retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-correlation-review/README.md). |
| F153 | Efficient-grid defaults erased small Pareto tradeoffs/improvements and relaxed target feasibility; numeric/Sharpe/budget precision, candidate and tolerance validation and report contracts corrected, with full PSD screening added and baseline retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-efficiency-review/README.md). |
| F154 | Constraint checker hid small breaches under absolute tolerances, lost expectation precision and mishandled schemas/reporting; Exercise15 understated traded-notional fees by two; strict rules, explicit policy/residual records and corrected fee answer validated with baseline retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-constraints-review/README.md). |
| F155 | Rebalancing bisection invented zero/no-trade fees and lost tiny costs/returns, overflowed at large NAV, amplified tolerated budgets and mishandled exact bands/false total loss; rational segment solution and reporting contracts validated, with separate QA accumulator failure retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-rebalancing-review/README.md). |
| F156 | Project engine lost precision, amplified budget residuals, overflowed estimator/stress/turnover arithmetic and accepted invalid caps/reporting states; marginal-variance answers lacked factor two; full PSD and explicit model chains/checklist records validated with baseline retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-engine-review/README.md). |
| F157 | Assessment repeated half-gradient/VC-label errors and numeric budget/moment/drift/turnover/reporting defects; full PSD screening, corrected answers and five linked-source case routes validated, with separate QA linked-path failure retained. | RESOLVED (scoped) — [baseline and rerun](chapter-16-applied-answers-review/README.md). |
| F158 | Motivation solver sign-product/midpoint/grid arithmetic admitted invalid brackets or lost scale, float stagnation and callback/domain/reporting contracts were incomplete; corrected NPV/quadrature and diagnostics validated, with separate QA zero-tolerance expectation correction retained. | RESOLVED (scoped) — [baseline and rerun](chapter-17-motivation-review/README.md). |
| F159 | Closed-form comparisons lost inverse-rate differences, overflowed powers/annuities/discriminants or erased roots, and lacked finite-report/stagnation contracts; stable rational/Decimal paths validated with independent expectations, retaining separate QA serialization and root-tolerance corrections. | RESOLVED (scoped) — [baseline and rerun](chapter-17-closed-form-review/README.md). |

| F160 | Root-finding updates/midpoints overflowed, Newton rejected scaled nonzero derivatives, NPV lost precision/range, and stopping/input/reporting contracts were incomplete. Baseline and separate observer transitions retained. | RESOLVED (scoped) — [source runs, derivations and limits](chapter-17-root-finding-review/README.md). |

| F161 | Periodic/dated discounting and coupon schedules lost precision/range; reused generators produced spurious XIRR roots, and non-identifiability/date/input/diagnostic contracts were incomplete. | RESOLVED (scoped) — [baseline, corrected source runs and limits](chapter-17-yield-irr-review/README.md). |

| F162 | Search coordinate overflow/stagnation, variance-scale/nonuniqueness and budget/reporting defects corrected; full generic PSD screening and strict budget policy added beyond the disclosed original boundary. | RESOLVED (scoped) — [baseline, corrected runs and limits](chapter-17-optimization-review/README.md). |

| F163 | Box feasibility was relaxed by tolerance, tiny-scale/PSD/nonuniqueness and singleton decisions were wrong, and variance/grid/slack/reporting contracts were incomplete. | RESOLVED (scoped) — [baseline, corrected source runs and analytic limits](chapter-17-constrained-review/README.md). |

| F164 | Two-asset scale/PSD/nonuniqueness, target tolerance, Sharpe ratio and input/reporting contracts were incorrect or incomplete; independent finite-grid and continuous tangency expectations separated. | RESOLVED (scoped) — [baseline, corrected runs and acceptance limits](chapter-17-portfolio-review/README.md). |

| F165 | Quadrature accumulation/coordinates and financial product/exponential arithmetic lost range, while payoff discounting and typed/domain contracts were absent or incomplete. | RESOLVED (scoped defects/contracts) — [baseline, corrected runs and limits](chapter-17-integration-review/README.md); disclosed relative-tail CDF/error-certification limits remain open. |

| F166 | Interpolation spans/ordinates and log/forward paths lost scale or integer identity, with incomplete query/reporting contracts; an initial QA cubic oracle error and later source precision failure are retained separately. | RESOLVED (scoped) — [baseline, corrected runs and limits](chapter-17-interpolation-review/README.md). |

| F167 | Zero/log/forward, bootstrap and signed cashflow arithmetic lost numeric range/precision, while malformed-input and finite reporting contracts were incomplete. | RESOLVED (scoped) — [baseline, corrected runs and acceptance limits](chapter-17-curve-construction-review/README.md). |

| F168 | Stability helpers lost coupled range/precision in annuities, returns, summation, NPV, quadratic and log-sum-exp calculations, with incomplete finite/typed/reporting contracts; a first Decimal-underflow reporting failure is retained. | RESOLVED (scoped) — [baseline, corrected runs and limits](chapter-17-stability-review/README.md). |

| F169 | Bisection/quadrature spans, error-estimate denominator/differences and derivative numerator/coordinates lost numeric range, with incomplete finite/typed/callback contracts. | RESOLVED (scoped) — [baseline, corrected runs and diagnostic limits](chapter-17-convergence-review/README.md). |

| F170 | Mixed comparisons, NPV/full-price residuals and covariance arithmetic lost precision/range, while timing-invariant and typed/finite/reporting contracts were incomplete. | RESOLVED (scoped) — [baseline, corrected runs and process limits](chapter-17-validation-review/README.md). |

| F171 | Project NPV/sensitivity arithmetic lost scale and exact bump differences, one-bp helpers consumed iterables twice, and non-identifiability/reporting contracts were incomplete. | RESOLVED (scoped) — [baseline, corrected two-file/clean-environment runs and limits](chapter-17-solver-project-review/README.md). |

| F172 | QA observer incorrectly assumed exp(−1e−16) rounds to1 and included an unrelated NPV probe mislabeled as a quadratic benchmark; no assessment source defect inferred. | RESOLVED (observer scope) — [initial failure, corrected64-predicate baseline and limits](chapter-17-applied-answers-review/README.md). |

| F173 | Terminal integer identity, active-branch arithmetic and typed/finite summary/discount reporting contracts were incomplete; seeded replay must not be mistaken for independent statistical validation. | RESOLVED (scoped numeric/policy contracts) — [baseline, corrected runs and limits](chapter-18-simulation-review/README.md); generator quantization/independence/model acceptance remain open. |
| F174 | Generator reference lost terminal/zero-SD integer precision, allowed nonfinite normal output and silent terminal/variance underflow, and leaked inconsistent input/reporting exceptions; unused-branch policy was ambiguous. | RESOLVED (scoped arithmetic/explicit policy) — [original failures, corrected run and limits](chapter-18-generators-review/README.md); observer serialization correction separate. Statistical independence, rare-event and broader acceptance remain open. |
| F175 | Additive tolerance arithmetic falsely accepted overflow/subnormal cases; huge integer probability/comparator inputs leaked OverflowError; displayed-decimal boundary semantics were unspecified. | RESOLVED (scoped numeric/explicit policy) — [six baseline failures, corrected execution and limits](chapter-18-reproducibility-review/README.md). Manifest completeness, statistical/model/platform and independent acceptance remain open. |
| F176 | Fee/discount integer identity, sample-profit cancellation, finite profit/discount reporting and typed input handling were incomplete; intermediate sample SD could overflow despite reportable SE. | RESOLVED (scoped numeric contracts) — [eleven original failures, corrected execution and limits](chapter-18-outcomes-review/README.md). Initial observer rejection of reportable SE corrected separately; statistical/model/platform and independent acceptance remain open. |
| F177 | Return reference lost integer zero-log identity and tiny mean returns, allowed nonfinite draws/return summaries and leaked input exceptions; scaled-exponential range was explicitly limited. | RESOLVED (scoped numeric contracts plus labeled support extension) — [fifteen baseline failures and corrected execution](chapter-18-returns-review/README.md). Two range probes are extensions, not prior promise violations; F165 tails/statistical/model/platform and independent acceptance remain open. |
| F178 | One-pass barrier iterators missed hits, zero dynamics/benchmark lost integer identity, tiny rounded time steps discarded drift and input errors leaked; scaled benchmark range was explicitly limited. | RESOLVED (scoped contracts plus labeled range extension) — [fourteen baseline failures, observer correction and final evidence](chapter-18-paths-review/README.md). Discrete monitoring/statistical/model/platform and independent acceptance remain open. |
| F179 | Scenario integer/P&L precision erased tiny modeled losses; invalid inputs leaked exceptions and nonzero outputs could underflow. Probability normalization inside accepted sum tolerance was unspecified. | RESOLVED (scoped arithmetic/input contracts plus explicit normalization policy) — [21 baseline failures and corrected execution](chapter-18-scenarios-review/README.md). Common baseline/horizon/units and scenario calibration remain external requirements, not independent acceptance. |
| F180 | Constant normal intervals and zero-rate discounts lost integer identity; malformed/huge inputs leaked exceptions, discounted nonzero values underflowed and interval endpoints could be nonfinite. | RESOLVED (scoped numeric/reporting contracts) — [thirteen baseline failures and corrected execution](chapter-18-estimation-review/README.md). Binomial/sequential/dependent-sample methods, nominal coverage/platform/model and independent acceptance remain open. |
| F181 | Summary rounding erased absolute error, finite requested SE could overflow via intermediate SD, outputs/inputs lacked consistent numeric guards, and theoretical SE converted large counts to float. | RESOLVED (scoped numeric contracts/count support) — [twelve baseline failures and corrected execution](chapter-18-mc-convergence-review/README.md). Large theoretical counts are arithmetic only, not executed simulations; dependence/coverage/platform/model and independent acceptance remain open. |
| F182 | Mean intervals lost integer identity/emitted nonfinite bounds, Wilson roots cancelled or overflowed, planning lost positive/exact counts, and Exercise13 mixed rounded/unrounded SE arithmetic. | RESOLVED (scoped numeric/alignment contracts plus labeled endpoint policy) — [19 baseline failures, observer transitions and corrected evidence](chapter-18-error-review/README.md). Coverage/dependence/sequential/Student-t/platform/model and independent acceptance remain open. |
| F183 | Perfectly offset analytical variance overflowed; simulation/terminal increments lost precision, invalid inputs leaked exceptions and nonzero variance/terminal outputs underflowed. Near-unit weight normalization was unstated. | RESOLVED (scoped arithmetic/input contracts plus explicit normalization policy) — [fifteen baseline failures and corrected execution](chapter-18-portfolio-review/README.md). Normal-model negative values retained; row/weight/horizon consistency, tail calibration and independent acceptance remain external/open. |
| F184 | Empirical ES overflowed finite averages/lost integer identity and invalid inputs leaked exceptions; decimal rank and nonzero reportability policies were limited/unstated. | RESOLVED (scoped arithmetic/input contracts plus labeled policies) — [fourteen baseline failures/corrected run](chapter-18-risk-review/README.md). Risk uncertainty/calibration/acceptance remain open. |
| F185 | Section18.11 retains negative normal-model terminals while Section18.12 reference loss conversion originally required nonnegative terminals. | SCOPED INTERFACE RESOLVED — [explicit signed-model opt-in](f185-signed-terminal-integration-2026-11-28/README.md); default rejection retained. Economic model, position/currency/horizon/cash-flow reconciliation and broader F32/independent acceptance remain open. |
| F186 | Streaming update rejection mutated accumulator state, and oversized integer observations leaked OverflowError. | RESOLVED (scoped) — [three baseline failed predicates/39 corrected passes](chapter-18-performance-review/README.md); compute candidate state before commit and normalize oversized observation rejection. Welford magnitude/resource and externally mutated-state limitations remain. |
| F187 | Project risk copy overflowed ES/lost integer identity and leaked invalid-input exceptions; decimal rank/report policies diverged from Section18.12. | RESOLVED (scoped) — [project evidence](chapter-18-project-review/README.md);11 baseline predicates/corrected56 pass, observer corrections separate. F185 integration and statistical acceptance remain open. |
| F188 | Premature Decimal quotient rounding loses near-unity returns; precision/rounding policy ambient. | RESOLVED (scoped) — [source/format evidence](chapter-19-sources-review/README.md);complete rational return and explicit private34digit HALF_EVEN report;4baseline failures/41corrected predicates. Arbitrary exponent/coefficient resources and financial-source acceptance remain open. |
| F189 | Header CSV syntax errors escaped row-only error boundary;CSV return copy retained near-unity cancellation/ambient reporting. | RESOLVED (scoped) — [CSV evidence](chapter-19-csv-review/README.md);4baseline failures/41corrected predicates,ten existing methods. F28/F32 and broader source/model/platform acceptance remain open. |
| F190 | Standalone JSON return retained near-unity quotient cancellation and ambient precision after adjacent sections corrected. | RESOLVED (scoped) — [JSON evidence](chapter-19-json-review/README.md);2baseline failures/39corrected predicates,10existing methods. No resource/security/source/financial acceptance implied. |
| F191 | Excel return copy retained premature near-unity quotient rounding andambient Decimal precision. | RESOLVED (scoped) — [Excel evidence](chapter-19-excel-review/README.md);2baseline failures/36corrected predicates,10existing methods. Native Excel/cache freshness/trust/resource/source andindependent acceptance remain open. |
| F192 | Mock-API return copy retained premature near-unity quotient rounding andambient Decimal precision. | RESOLVED (scoped) — [API evidence](chapter-19-api-review/README.md);2baseline failures/45corrected predicates,10existing methods. Live API/retry/provider/point-in-time/resource andindependent acceptance remain open. |
| F193 | Validation return copy retained near-unity quotient cancellation andambient precision after adjacent examples corrected. | RESOLVED (scoped) — [validation evidence](chapter-19-validation-review/README.md);2baseline failures/33corrected predicates,12existing methods. Batch completeness remains a narrow policy,not source/financial/publication/platform acceptance. |
| F194 | Standalone schema return copy retained near-unity cancellation/ambient precision;record-price schema has narrower width/scale. | RESOLVED (scoped) — [schema evidence](chapter-19-schema-review/README.md);2baseline failures/40corrected predicates,12existing methods. No widening ofrecord rules orsource/financial/platform acceptance. |
| F195 | Missing-value standalone return retained cancellation/caller precision; caller-disabled Decimal trap changed malformed category. | RESOLVED (scoped) — [missing-value evidence](chapter-19-missing-review/README.md); three baseline mismatches/44 corrected predicates, 12 existing methods. Close-only/source/resource/platform limits remain open. |
| F196 | Restricted timestamp parser accepted invalid offset minutes and leaked UTC calendar overflow. | RESOLVED (scoped) — [timestamp evidence](chapter-19-date-review/README.md);five baseline failures/38 corrected source-call predicates,12 existing methods;four supplemental DST checks remain separate. |
| F197 | Currency/unit arithmetic copied caller rounding,exponent bounds and traps despite its fixed-context report contract. | RESOLVED (scoped) — [unit evidence](chapter-19-units-review/README.md);three baseline failures/42 corrected predicates,12 existing methods. Financial/source/settlement/resource/platform limits remain open. |
| F198 | Reproducible pipeline rounded end/start before subtracting,losing representable returns under controlled active contexts. | RESOLVED (scoped) — [pipeline evidence](chapter-19-pipeline-review/README.md);four baseline failures/37 corrected predicates,12 existing methods. Active-context/provenance/sink/resource/platform limits remain open. |
| F199 | As-of timestamp copy normalized invalid offset minutes and leaked UTC calendar overflow. | RESOLVED (scoped) — [as-of evidence](chapter-19-leakage-review/README.md);five baseline failures/39 corrected predicates,12 existing methods. Historical source/calendar/train-test/platform acceptance remains open. |
| F200 | Integrated project return/context/timestamp copies. | RESOLVED (scoped) — [project runtime](chapter-19-project-review/README.md);eight expanded initial failures/39 corrected predicates and12 existing methods. Source/provenance/resource/platform/independent limits remain open. |
| F201 | Section20.1 finite-input and complete-return contract. | RESOLVED (scoped) — oversized finite-input exceptions and complete-return cancellation/overflow corrected; five baseline failures/replay retained,31 corrected predicates pass. Broader NPV extreme-range/underflow/resource policy remains open. [Evidence](chapter-20-testing-review/README.md). |
| F202 | Section20.2 finite-input/complete Decimal-return and context contract;future-payment answer. | RESOLVED (scoped) — nine baseline failures/replay retained,34 corrected predicates pass;unbounded Decimal conversion resources and broader NPV extremes remain open. [Evidence](chapter-20-assertions-review/README.md). |
| F203 | Section20.3 finite-input and exact PV-identity contract. | RESOLVED (scoped) — five baseline failures/replay retained;29 corrected predicates pass. Broader nonzero PV range,underflow/resource/platform/independent acceptance open. [Evidence](chapter-20-unit-review/README.md). |
| F204 | Section20.4 finite/identity/return/mean boundary contracts. | RESOLVED (scoped) —13 initial failures/replay retained;50 corrected source predicates pass. Broader nonzero PV,underflow/collection resources/platform/independent acceptance open. [Evidence](chapter-20-boundary-review/README.md). |
| F205 | Section20.5 complete represented-input comparison and finite gate. | RESOLVED (scoped) —seven initial failures/replay retained;64 corrected source predicates pass. Broader NPV/resources and financial/platform/independent acceptance open. [Evidence](chapter-20-float-review/README.md). |
| F206 | Section20.6 complete Decimal return,private contexts and parser/range contract. | RESOLVED (scoped) —nine initial failures/replay retained;43 corrected source predicates pass. Lexical/exponent resources,all magnitudes/platform/independent acceptance open. [Evidence](chapter-20-decimal-review/README.md). |
| F207 | Section20.7 complete return/dot,represented weight-budget and finite-input contracts. | RESOLVED (scoped) —11 initial failures/replay retained;39 corrected source predicates pass,without tolerance widening or renormalization. Broader NPV/resources/platform/independent acceptance open. [Evidence](chapter-20-invariants-review/README.md). |
| F208 | Section20.8 finite-input/complete-return and iterator-stage error contracts. | RESOLVED (scoped) —eight initial failures/replay retained;45 corrected source predicates pass. NPV/resources/platform/independent acceptance open. [Evidence](chapter-20-input-review/README.md). |
| F209 | Section20.8 collection shape/order/resource integration. | OPEN ORDER/RESOURCE INTEGRATION —direct mapping/set/text/buffer ingestion now rejected before iteration;35 corrected policy/finance checks/two runs and45 retained source predicates/five commands pass. Original design observations and21 baseline policy failures retained. [Follow-up](collection-f209-review/README.md) · [Historical evidence](chapter-20-input-review/README.md). Upstream iterator origin/financial order/provenance and resource cap remain unestablished. |
| F210 | Section20.9 oversized input categories and iterator-stage classification. | RESOLVED (scoped) —two oversized-input OverflowError leaks and one late TypeError mistranslation fixed;three baseline failures/replay and39 corrected source predicates/five commands retained. Broader NPV/resources/traceback policy open. [Evidence](chapter-20-exceptions-review/README.md). |
| F211 | Section20.10 oversized-input exception and emitted category contract. | RESOLVED (scoped) —two oversized-input cases raised OverflowError/logged numerical;four baseline predicate failures/replay and50 corrected source/event predicates retained. Broader logging/privacy/audit/NPV acceptance open. [Evidence](chapter-20-logging-review/README.md). |
| F212 | Section20.11 complete Decimal return and private context contract. | RESOLVED (scoped) —five source baseline failures/replay and46 corrected source predicates retained;five annotation controls separate. Static checker/configuration,Decimal resources,NPV/platform/independent acceptance remain open. [Evidence](chapter-20-types-review/README.md). |
| F213 | Section20.12 documented noniterable ValueError/cause and iterator-stage contract. | RESOLVED (scoped) —two inputs/four baseline predicate failures/replay and32 corrected source predicates retained. Doc/help visibility observations separate;broader documentation/provenance/NPV/resource/platform acceptance open. [Evidence](chapter-20-docs-review/README.md). |
| F214 | Section21.13 unsupported UTC conversion range leaked OverflowError. | RESOLVED (scoped source) —two initial boundary failures/identical replay,46 corrected source predicates and122 existing methods. Formal review/artifact and F28/broad F32 remain open. [Evidence](chapter-21-validation-contract-review/README.md). |
| F215 | Section21.14 aware datetime UTC conversion extremes leaked OverflowError. | RESOLVED (scoped source) —two initial failures/identical replay,41 corrected plot+3 dependency predicates and134 reference methods. Formal review/wheel and F28/broad F32 open. [Evidence](chapter-21-visualization-contract-review/README.md). |
| F216 | Section18.4 terminal fee rounding could change strict loss classification at model cost100. | RESOLVED (scoped boundary policy) —three baseline failures/replay,31 corrected predicates/two runs and75 retained regression predicates pass. Ambiguous terminal reports now raise ValueError;arbitrary thresholds/nonstrict comparison/latent-fee recovery and independent model acceptance remain open. [Evidence](v10-outcome-thresholds/README.md). |
| F217 | Section15.9 Exercise22 conflated nominal test level with attained false-rejection probability when stating expected false count1. | RESOLVED (scoped assumption wording) — actual marginal.05 gives equality1; valid upper levels give at most1. Exact n6 counterexample5/8, original/corrected prose and unchanged code identity retained. [Evidence](v10-sign-null-multiplicity/README.md). |
| F218 | Section15.9 Section11 retained nominal-alpha equals actual-size wording after the scoped Exercise22 correction. | RESOLVED (scoped paragraph wording) — equality needs actual marginal.05; upper levels imply at most1. Original/corrected text, prior n6 counterexample and unchanged executable fence retained. [Evidence](v10-power-selection/README.md). |
| F219 | Section15.13 Section4/Exercise13 equated nominal.05 levels with exact expected false count1. | RESOLVED (scoped assumption wording) — equality needs actual marginal.05; valid upper levels imply at most1. Native n6 counterexample5/8, original/corrected prose and unchanged fence retained. [Evidence](v10-selection-ledger/README.md). |
| F220 | Section 9.13 rounded the balance ratio before logarithmic inference, distorting tiny nonzero rates by about 11% on adjacent represented balances near 10^16. | RESOLVED (scoped numerical contract) — sixteen baseline failures and corrected rerun across four conventions and same-sign signed balances; stable nearby relative-change/log1p, existing F48 range rejections retained, no new historical method names. [Evidence](ch09-claim-review-2026-12-21/README.md). |
| F221 | Section 9.14 inverse-time wording omitted the both-zero indeterminate case and did not qualify signed negative balance feasibility by magnitude. | RESOLVED (scoped wording) — corrected algebraic interpretation; existing exact source rejects zero/zero and opposed magnitude; [evidence](ch09-claim-review-2026-12-21/README.md). |
| F222 | Section 8.1 positive prices could produce a false exact −100% simple return or zero indexed value when ratios round outside the supported domain. | RESOLVED (scoped numerical contract) — reject those outputs; distinguish NaN gaps and F39 percentage overflow, rerun original native methods and independent ratio cases. [Evidence](ch08-claim-review-2026-12-21/README.md). |
| F223 | Sections 8.2 and 8.11 accepted positive tiny principals but could report a zero balance at negative rates. | RESOLVED (scoped numerical contract) — reject computed nonfinite or nonpositive balances, with min-subnormal regressions and independent Decimal paths/grids. [Evidence](ch08-claim-review-2026-12-21/README.md). |
| F224 | Section 8.8 nullable pandas currency equality reduction could accept missing currency labels. | RESOLVED (scoped input contract) — exact USD membership, one/all missing rejections and valid nullable control. [Evidence](ch08-claim-review-2026-12-21/README.md). |
| F225 | Section 8.14 worked answers 1, 11, 15, 16 omitted explicit requested indexed paths, density heights, payoff arrays, or numeric comparison. | RESOLVED (scoped answer completeness) — supplied numeric results, six supplemental display checks passed, all twenty native companion methods retained. [Evidence](ch08-claim-review-2026-12-21/README.md). |

Add new findings with an ID, affected revision, severity, owner, reproduction, evidence, status, decision and rerun result. Do not delete historical failures when corrected.

## Execution order and update rule

1. Continue with **V06: systematic lab-step and worked-answer review**. Chapter 1 core Exercises 1–48 and the 23-item project checklist have scoped evidence; its 40 short section exercises now have [scoped answers and 76 passing checks](chapter-01-short-exercises/README.md); the [three integrated challenges](chapter-01-integrated-challenges/README.md) now have 67 passing checks; [Chapter 1 environment steps](chapter-01-environment-review/README.md) now have 14 passing checks with notebook/platform gaps explicitly retained; [Chapter 2 Exercises 1–13](chapter-02-conditions-review/README.md) now have a scoped review and 60 passing predicates; [Exercises 14–32](chapter-02-iteration-review/README.md) now have 106 passing predicates; [Exercises 33–60](chapter-02-applied-review/README.md) now have 133 passing predicates; [Project/checklist review](chapter-02-project-review/README.md) now records 33 passing cases plus one open limitation; [Chapter 3 chapter-wide exercises](chapter-03-exercise-review/README.md) now have 20 scoped answer records and 49 passing predicates; [Ten lab-step records](chapter-03-lab-review/README.md) now have 34 passing verification records; [25 earlier section exercises](chapter-03-early-section-review/README.md) now have 33 passing predicates; [27 further section exercises](chapter-03-middle-section-review/README.md) have 34 passing predicates; [Final36 section exercises](chapter-03-later-section-review/README.md) now have43 passing predicates; [Project/checklists](chapter-03-project-review/README.md) now have scoped records;[Six extension tasks](chapter-03-extensions/README.md) now have scoped records and24 passing predicates; [Chapter4 chapter-wide exercises](chapter-04-exercise-review/README.md) now have20 scoped records and48 passing predicates; [Six lab-step records](chapter-04-lab-review/README.md) now have12 passing command/import records; [Sections4.7–4.12](chapter-04-workflow-review/README.md) now have40 passing predicates;[First27 section exercises](chapter-04-early-section-review/README.md) now have22 passing runtime predicates;[Next27 section exercises](chapter-04-middle-section-review/README.md) now have40 passing predicates;[Further27 section exercises](chapter-04-view-section-review/README.md) now have33 passing predicates;[Final27 section exercises](chapter-04-final-section-review/README.md) now have48 passing predicates and21 existing methods rerun;all108 section exercises have scoped records;[Project/checklists/extensions](chapter-04-project-review/README.md) now have45 scoped records,45 passing predicates and3 command records. See the [V06 chapter tracker](LAB-ANSWER-TRACKER.md). Source-fence selection/disposition mapping is complete; actual branch/input-domain and supported-platform/library runtime coverage remains V05/V12 work. Comprehensive validation is still incomplete.
2. Perform the remaining cross-book checks V05–V14, using risk and dependency order to prioritize mathematical, data, numerical, lab and integration reviews.
3. Record each scoped run or review in a durable evidence directory, link it from this tracker, and update the chapter row and checklist only to the scope actually verified.
4. Track corrections in the findings register; preserve original failure evidence and record the corrected revision and rerun.
5. Complete V15–V16 only after agreed criteria, independent reviews and acceptance decisions are documented.

**Next action:** V06 — continue Chapter20 Section20.9 formal workflow/local-answer review;F209 and broader acceptance gaps remain open.


## Section 18.13 execution checkpoint (formal review unfinished)

[Performance checkpoint](chapter-18-performance-checkpoint/README.md): three exact-source command records passed (reference run/compile and optional NumPy fence), twelve existing unique methods and seven supplemental predicates passed; five illustrative repeat timings and two acknowledged range/state observations retained. No formal workflow/answer/step completion counts added. Next: finish Section18.13 forty-answer/twelve-step matrix and classify numerical/state contracts; peak-memory and platform/independent acceptance remain open. F28/F32/F165/F185 retained.


## Section 18.13 formal review checkpoint — scoped records complete

[Performance review](chapter-18-performance-review/README.md): one workflow,40 local answers and12 lab steps now have scoped records. Four exact-source commands,39 supplemental predicates and12 existing unique methods passed; three baseline failed predicates and identical predicate replay retained. F186 fixes oversized-observation rejection and transactional accumulator updates; finite-range rejection remains explicit. Repeated timing and Python-traced memory measurements are actual supplemental observations, not general speedup/native-memory/platform certification. Chapter18 now has13 scoped workflows and520 local-answer records. F28/F32/F165/F185 retained. Next: Section18.14 chapter project; broader/independent acceptance remains open.


## Section18.14 project review — scoped records

[Project evidence](chapter-18-project-review/README.md): one project workflow,40 local answers,12 lab steps,7 requirement and7 separate acceptance records reviewed. Three source commands,56 supplemental predicates and12 existing unique methods passed;11 baseline failed predicates and identical replay retained, with initial observer corrections saved separately. F187 aligns project risk/input contracts with Section18.12; six extensions are design review only. Chapter18 now14 scoped workflows/560 local answers. F28/F32/F165/F185 remain open. Next: Section18.15 chapter-wide exercises/applied problems; no comprehensive/independent acceptance.


## Section18.15 assessment review — listed Chapter18 scope recorded

[Assessment evidence](chapter-18-applied-review/README.md): one assessment workflow,50 chapter-wide answer records and12 lab steps reviewed. Three source commands and46 supplemental predicates passed;12 linked existing unique methods rerun (zero new historical methods). Source unchanged; no failures observed in this batch. Chapter18 listed scope now14 core/project workflows plus1assessment,560 local answers and50 separate chapter-wide answers; conceptual/design reviews are not executed implementations or independent acceptance. F28/F32/F165/F185 remain open. Next: Chapter19 Section19.1 formal workflow/local-answer review; broader Book1 validation remains in progress.


## Section19.1 scoped source/format review

[Source/format evidence](chapter-19-sources-review/README.md):one workflow,40 local answers and12lab-step records reviewed. Three exact-source commands,41 supplemental predicates and10 existing unique methods passed;4baseline failed predicates and identical replay retained. F188 corrects premature near-unity Decimal return cancellation and documents a private34digit HALF_EVEN report policy. Synthetic CSV/JSON retained; live APIs,Excel/Parquet,licensing,point-in-time and source authenticity are conceptual/unexecuted. F28/F32/F165/F185 remain open. Next: Section19.2 CSV and Text Data; broader/independent acceptance open.


## Section19.2 scoped CSV/text review

[CSV evidence](chapter-19-csv-review/README.md):one workflow,40 local answers and12lab-step records reviewed. Five exact-source commands,41 supplemental predicates and10 existing unique methods passed;4baseline failures and identical replay retained. F189 normalizes strict header syntax errors and aligns the return copy with Section19.1 complete-ratio/private34digit reporting. Raw LF/BOM/CRLF and actual writer outputs retained;syntactic/byte checks are not source accuracy,point-in-time,streaming or spreadsheet-safety acceptance. Chapter19 now2 scoped workflows/80local answers. F28/F32/F165/F185 remain open. Next: Section19.3 JSON Data;broader/independent acceptance open.


## Section19.3 scoped JSON review

[JSON evidence](chapter-19-json-review/README.md):one workflow,40local answers and12lab-step records reviewed. Three exact-source commands,39supplemental predicates and10existing unique methods passed;2baseline failures andidentical replay retained. F190 aligns standalone return with Sections19.1–19.2 complete-ratio/private34digit reporting. Compact/pretty/reordered raw fixtures retained;parser schema/byte acceptance does not establish live API,resource/security,source quality or point-in-time correctness. Chapter19 now3scoped workflows/120local answers. F28/F32/F165/F185 remain open. Next: Section19.4 Excel Data;broader/independent acceptance open.


## Section19.4 scoped Excel review

[Excel evidence](chapter-19-excel-review/README.md):one workflow,40local answers and12lab-step records reviewed. Four exact-source commands,36supplemental predicates and10existing unique methods passed;2baseline failures andidentical predicate replay retained. F191 aligns Excel return copy with adjacent complete-ratio/private34digit policy. Exact openpyxl examples andserialized date/formula/cache/visibility/schema fixtures executed;manually seeded cache is not native Excel recalculation or freshness proof. Chapter19 now4scoped workflows/160local answers. F28/F32/F165/F185 andnative-platform/resource/independent acceptance remain open. Next: Section19.5 APIs and Financial Data.


## Section19.5 scoped injected-API review

[API evidence](chapter-19-api-review/README.md):one workflow,40local answers and12lab records reviewed. Three source commands,45supplemental predicates and10existing unique methods passed;2baseline failures andidentical replay retained. F192 aligns standalone return with adjacent complete-ratio/private34digit policy. Actual mock fetch traces retain completion,limits,cycles,duplicates andfailure propagation;retry/timeout policy is design-only andno live service was contacted. Chapter19 now5scoped workflows/200local answers. F28/F32/F165/F185 andprovider/platform/independent acceptance remain open. Next:Section19.6 Parsing and Validation.


## Section19.6 scoped parsing/validation review

[Validation evidence](chapter-19-validation-review/README.md):one workflow,40local answers/12lab records reviewed. Three source commands,33supplemental predicates and12existing unique methods passed;2baseline failures andidentical replay retained. F193 aligns standalone return with adjacent complete-ratio/private34digit policy. Actual canonical-date/schema/quarantine/index/order/empty-batch/caller-immutability checks retained;completeTrue is not source completeness orpublication approval. Chapter19 now6scoped workflows/240local answers. F28/F32/F165/F185 andsource/platform/independent acceptance remain open. Next:Section19.7 Schema andData Types.


## Section19.7 scoped schema/type review

[Schema evidence](chapter-19-schema-review/README.md):one workflow,40local answers/12lab records reviewed. Three source commands,40supplemental predicates and12existing unique methods passed;2baseline failures andidentical replay retained. F194 aligns standalone return policy;record-price width/scale/ASCII/plain notation andcanonical-date/key contracts remain narrow. Near-unity helpercase is outside record-price schema,not an accepted-record claim. Chapter19 now7scoped workflows/280local answers. F28/F32/F165/F185 andsource/platform/independent acceptance remain open. Next:Section19.8 Missing andInvalid Values.


## Section 19.8 scoped missing/invalid-value review

[Missing-value evidence](chapter-19-missing-review/README.md): one workflow, 40 local answers and 12 lab-step records reviewed; three exact-source commands, 44 supplemental predicates and 12 existing unique methods passed. Three baseline mismatches and identical replay retained. F195 corrects standalone return cancellation/caller precision and malformed classification under caller-disabled Decimal traps. Decimal lexical scope, positive-close versus zero-terminal return domains, quarantine counts/indexes/empty/caller-immutability contracts remain explicit. Chapter 19 now has eight scoped workflows/320 local answers. F28/F32/F165/F185, broader source/resource/platform and independent acceptance remain open. Next: Section 19.9 Date and Timestamp Normalization.


## Section 19.9 scoped date/timestamp review

[Timestamp evidence](chapter-19-date-review/README.md):one workflow,40 local answers/12 lab-step records reviewed. Three exact-source commands,38 source-call predicates and12 existing methods passed;four separate supplemental zoneinfo DST predicates passed with zone-file hashes. Five initial offset-minute/UTC-boundary failures and identical replay retained. F196 adds explicit offset component bounds and consistent ValueError for unrepresentable UTC conversion. Named-zone execution is supplemental; market-calendar/source/revision/platform acceptance is not inferred. Chapter19 now9 scoped workflows/360 local answers. F28/F32/F165/F185 and broader independent acceptance remain open. Next:Section19.10 Currency and Unit Normalization.


## Section 19.10 scoped currency/unit review

[Unit evidence](chapter-19-units-review/README.md):one workflow,40 local answers/12 lab-step records reviewed. Three exact-source commands,42 predicates and12 existing methods passed;one separate supplemental half-up comparison retained. Three initial caller-rounding/exponent/trap failures and identical replay retained. F197 uses fresh28-digit HALF_EVEN contexts for arithmetic helpers;quote direction/currency/timestamp/source/settlement/resource policies remain explicit caller or external obligations. Chapter19 now10 scoped workflows/400 local answers. F28/F32/F165/F185 and broader platform/independent acceptance remain open. Next:Section19.11 Data Quality Checks.


## Section 19.11 scoped data-quality review

[Quality evidence](chapter-19-quality-review/README.md):one workflow,40 local answers/12 lab-step records reviewed. Three source commands,36 predicates and12 existing methods passed,with actual initial execution/replay retained. No source change or defect claimed. Demo1/2 and worked1/4 denominators,primary-reason priority,normalized accepted-key uniqueness,empty/sparse batch and caller-immutability contracts checked. Chapter19 now11 scoped workflows/440 local answers. CompleteTrue is not expected coverage,freshness,source reconciliation or publication acceptance. F28/F32/F165/F185 and broader platform/independent gaps remain open. Next:Section19.12 Reproducible Data Pipelines.


## Section 19.12 scoped reproducible-pipeline review

[Pipeline evidence](chapter-19-pipeline-review/README.md):one workflow,40 local answers/12 lab-step records reviewed. Three source commands,37 predicates and12 existing methods passed;four initial cancellation failures and identical replay retained. F198 forms a complete return before active-context reporting,preserving the source's explicit caller-context contract. Exact raw/output fixtures and source manifest retained;whitespace versus logical identity,strict reject policy and controlled replay checked. Source/context/code/provenance metadata and idempotent sink gaps remain explicit. Chapter19 now12 scoped workflows/480 local answers. F28/F32/F165/F185 and broader platform/independent acceptance remain open. Next:Section19.13 Avoiding Look-Ahead and Data Leakage.


## Section19.13 scoped leakage/as-of review

[Leakage evidence](chapter-19-leakage-review/README.md):one workflow,40 local answers/12 lab-step records reviewed. Three exact-source commands,39 predicates and12 existing methods passed;five initial timestamp-copy failures and identical replay retained. F199 aligns offset-minute bounds/UTC calendar errors with Section19.9. Publication-and-ingestion equality/delay,latest eligible ties,irrelevant invalid rows,order/generator and generic-value contracts checked. Train/test/rolling-window labs remain concrete conceptual sketches,not executed model acceptance. Chapter19 now13 scoped workflows/520 local answers. F28/F32/F165/F185 and broader source/history/platform/independent gaps remain open. Next:Section19.14 project and final chapter-wide answers.


## Section19.14 static project checkpoint — runtime unavailable

[Project checkpoint](chapter-19-project-checkpoint/README.md) records40 provisional static answer reviews,12 step contracts and five executed supplemental JavaScript arithmetic/availability observations. Zero Python commands,compilations or tests ran;the execution environment became unavailable. F200 remains OPEN for project return/context/timestamp copies pending direct baseline confirmation. Baseline source and an uncompiled/unexecuted resume runner are saved. Formal Chapter19 totals remain13 workflows/520 local answers;this checkpoint does not complete workflow14. F28/F32/F165/F185 and source/provenance/sink/resource/platform/independent acceptance remain open. Next:restore runtime,run the preserved project baseline,retain actual failures/fixes/reruns,finish the formal project matrix and Section19.15 final answers. Other source/design reviews remain authorized.


## Chapter19 project and final-answer runtime completion (scoped)

Runtime restored. [Project](chapter-19-project-review/README.md):40 local answers/12 lab steps,39 corrected predicates/three source commands/12 existing methods;earlier saved six-failure baseline,expanded eight-failure baseline and identical replay retained. F200 is resolved only for complete-return/private-context/timestamp policy. [Final50](chapter-19-final-answers/README.md):50 chapter-wide records/12 final-lab steps,26 exact-source and3 supplemental predicates,four commands/eight compiled fences;the same12 project methods rerun,not new historical methods. Chapter19 now14 core workflows/560 local answers,plus50 separate final answers. F28/F32/F165/F185 and source/provenance/revision/sink/resource/platform/independent acceptance remain open. Next:Chapter20 Section20.1 formal workflow/local-answer review.


## Section20.1 scoped testing workflow and local answers

[Testing evidence](chapter-20-testing-review/README.md):one workflow,40 local answers/12 lab records;31 corrected source-call predicates and four source commands passed. Five initial failures and identical replay retained;F201 fixes finite oversized-input exceptions and complete-return reporting only. Twelve existing unique methods ran26 invocations including two separate supplemental faulty/control invocations;zero new historical methods. Broader NPV extremes, F28/F32/F165/F185 and platform/independent acceptance remain open. Chapter20 now1 scoped workflow/40 local answers. Next:Section20.2 Assertions and Known-Value Tests.


## Section20.2 scoped assertion/known-value review

[Assertion evidence](chapter-20-assertions-review/README.md):one workflow,40 local answers/12 lab steps;34 corrected predicates,five exact-source commands/two compiled fences passed. Nine source baseline failures and identical replay retained;F202 fixes finite oversized-input and complete Decimal-return/private-context reporting,plus future-payment qualification. Initial undetected timing-shift mutation and detected omitted-investment variant remain separate supplemental observations. Twelve existing methods ran26 invocations,zero new historical methods. Chapter20 now2 workflows/80 local answers. F28/F32/F165/F185 and broader NPV/Decimal resource/platform/independent acceptance remain open. Next:Section20.3 Unit Testing.


## Section20.3 scoped unit-test workflow and answers

[Unit evidence](chapter-20-unit-review/README.md):one workflow,40 local answers/12 steps;29 corrected predicates and five source commands passed. Five baseline failures and identical replay retained;F203 fixes finite oversized-input exceptions and validated n0/r0/C0 identities only. Twelve existing methods ran38 invocations across direct/module/optimized suites and separate faulty/control probes;zero new historical methods. Chapter20 now3 scoped workflows/120 local answers. Broader nonzero PV range/underflow/resource,F28/F32/F165/F185 and platform/independent acceptance remain open. Next:Section20.4 Boundary and Edge Cases.


## Section20.4 scoped boundary workflow and answers

[Boundary evidence](chapter-20-boundary-review/README.md):one workflow,40 local answers/12 lab steps;50 corrected source-call predicates and five source commands passed,plus two separate comparison-semantics controls. Thirteen initial source-call failures and identical replay retained. F204 fixes finite oversized-input exceptions,validated PV zero identities,complete return and complete mean reporting only. Fourteen existing methods ran42 invocations;zero new historical methods. Chapter20 now4 workflows/160 local answers. Broader nonzero PV/underflow/collection resources,F28/F32/F165/F185 and platform/independent acceptance remain open. Next:Section20.5 Testing Floating-Point Results.


## Section20.5 scoped floating-point workflow and answers

[Float evidence](chapter-20-float-review/README.md):one workflow,40 local answers/12 lab steps;64 corrected source predicates/five commands plus6 separate supplemental primitive/unit controls pass. Seven initial failures and identical replay retained;F205 fixes finite represented-input sum-gate false acceptance and oversized input exceptions,without tolerance widening. Fourteen existing methods ran42 invocations;zero new historical methods. Chapter20 now5 workflows/200 local answers. Broader NPV/underflow/resources,F28/F32/F165/F185 and platform/independent acceptance open. Next:Section20.6 Testing Decimal Calculations.


## Section20.6 scoped Decimal workflow and answers

[Decimal evidence](chapter-20-decimal-review/README.md):one workflow,40 local answers/12 lab steps;43 corrected source predicates,six source commands/two compiled fences pass,plus3 separate Decimal demonstrations. Nine initial failures and identical replay retained;F206 fixes complete-return precision/private contexts,range exceptions and parser flag isolation. Fourteen existing methods ran42 invocations;zero new historical methods. Chapter20 now6 workflows/240 local answers. Lexical/coefficient/exponent resources,all magnitudes,F28/F32/F165/F185 and platform/independent acceptance remain open. Next:Section20.7 Financial Invariants.


## Section20.7 scoped invariant workflow and answers

[Invariant evidence](chapter-20-invariants-review/README.md):one workflow,40 local answers/12 steps;39 corrected source predicates/five commands pass,plus2 separate arithmetic controls. Eleven initial failures and identical replay retained;F207 fixes complete return/dot reporting,exact unchanged weight budget and finite oversized-input exceptions. Fourteen existing methods ran45 invocations:42 source-suite plus3 separate synthetic/control calls,zero new historical methods. Always-zero NPV passes scaling but fails known nonzero test. Chapter20 now7 workflows/280 local answers. NPV/resources/covariance/FX,F28/F32/F165/F185 and platform/independent acceptance open. Next:Section20.8 Input Validation.


## Section20.8 scoped input-validation workflow and answers

[Input evidence](chapter-20-input-review/README.md):one workflow,40 local answers/12 steps;45 corrected source predicates/five commands plus one separate unit control pass. Eight initial failures and identical replay retained;F208 fixes finite oversized-input exceptions,complete return reporting and late-iterator TypeError classification. Fourteen existing methods ran42 invocations;zero new historical methods. Three collection acceptances remain separate OPEN DESIGN observations(F209),not failed/accepted financial cases. Chapter20 now8 workflows/320 local answers. NPV/resources,F28/F32,F165 limits,F185 integration and platform/independent acceptance remain open. Next:Section20.9 Exception Handling.


## Section20.9 scoped exception workflow and answers

[Exception evidence](chapter-20-exceptions-review/README.md):one workflow,40 local answers/12 steps;39 corrected source predicates/five commands pass. Three initial failures and identical replay retained;F210 fixes finite oversized-input category leaks and late iterator TypeError classification. Fourteen existing methods ran42 invocations;zero new historical methods. Categories/causes/materialization order checked;retry/quarantine/security policy reviewed conceptually only. Chapter20 now9 workflows/360 local answers. NPV/resources,F28/F32/F209,F165 limits,F185 integration and independent/platform acceptance remain open. Next:Section20.10 Logging.


### Section20.10 resume checkpoint — OPEN

[Two exact-source logging category observations](chapter-20-logging-resume/README.md) retained for next formal workflow/answer review. Oversized flow/rate are logged as numerical rather than invalid_input;no correction or complete logging/security review claimed. Separate from Section20.9's39 passing predicates and formal workflow totals.


## Section20.10 scoped logging workflow and answers

[Logging evidence](chapter-20-logging-review/README.md):one workflow,40 local answers/12 steps;50 corrected source/event predicates/five commands pass. Four initial predicate failures/two cases and identical replay retained(F211). Twelve existing methods ran36 invocations;zero new historical methods. Synthetic event order/category/content and root import state checked;platform/audit/privacy/retention/alerting conceptual only. Saved logging observations have later scoped disposition;historical initial records unchanged. Chapter20 now10 workflows/400 local answers. F28/F32/F209,F165 limits,F185 integration and broader NPV/platform/independent acceptance open. Next:Section20.11 Type Hints.


## Section20.11 scoped type-hint/runtime workflow and answers

[Type evidence](chapter-20-types-review/README.md):one scoped workflow,40 local answers/12 lab-step reviews;46 corrected source predicates/five commands and five separate annotation/NewType controls pass. Five initial failures/replay retained(F212);complete Decimal return/private context corrected. Twelve existing methods ran36 invocations;two fences compiled,zero new historical methods. No mypy/pyright installed or checker configuration available;static portions of steps1/11 remain open,not static acceptance. Chapter20 now11 scoped workflows/440 local answers. F28/F32/F209,F165 limits,F185 integration and broader NPV/Decimal resources/platform/independent acceptance open. Next:Section20.12 Documentation.


## Section20.12 scoped documentation workflow and answers

[Documentation evidence](chapter-20-docs-review/README.md):one workflow,40 local answers/12 steps;32 corrected source predicates/six commands and four separate doc/help visibility observations pass. Four initial predicate failures/two inputs and identical replay retained(F213);noniterable ValueError/cause aligned while late iterator errors/consumption preserved. Twelve existing methods ran36 invocations;zero new historical methods. Chapter20 now12 scoped workflows/480 local answers. Provenance/model/editorial concepts not independently accepted;20.11 static checker,F28/F32/F209,F165 limits,F185 integration and broader NPV/resources/platform acceptance open. Next:Section20.13 Reproducibility.


## Section20.13 scoped reproducibility workflow and answers

[Reproducibility evidence](chapter-20-repro-review/README.md):one workflow,40 local answers/12 steps;44 source predicates/seven source commands pass. Four separate literal-byte/hash oracle commands and two manifest/representation design observations retained. Baseline and actual replay already pass;executable fence unchanged,no defect invented. Twelve existing methods ran36 invocations;two fresh process outputs match within one candidate runtime,zero new historical methods. Chapter20 now13 scoped workflows/520 local answers. Supplied revision label/provenance/full environment and cross-platform replay not verified;20.11 static checker,F28/F32/F209,F165 limits,F185 integration and broader NPV/resources/independent acceptance open. Next:Section20.14 Model Validation vs.Software Validation.


## Section20.14 scoped model/software distinction and answers

[Evidence](chapter-20-model-review/README.md):one scoped workflow,40 local answers/12 lab reviews;28 source predicates/five source commands and two separate hypothetical/unit scenarios pass. Baseline and actual replay already pass;executable fence unchanged,no defect invented. Twelve existing methods ran36 invocations,zero new historical methods. Cited primary letter currency rechecked;applicability/legal/model/outcome/independent decisions unaccepted. Chapter20 now14 scoped workflows/560 local answers. 20.11 static checker,F28/F32/F209,F165 limits,F185 integration and broader numerical/provenance/platform/release acceptance open. Next:Section20.15 Chapter Project—Production-Quality Financial Library.


## Section20.15 scoped finlib project and answers

[Project evidence](chapter-20-project-review/README.md):one project workflow,40 local answers/12 lab reviews;42 source predicates/six commands/four compiled executable fences pass. Initial QA break-even relative-only tolerance failure/replay retained;published absolute-tolerance correction and reruns pass,source fences unchanged. Twelve existing methods ran36 invocations,zero new historical methods. Documented Horner intermediate rejection is a separate retained range limit. Source-root imports/example are not installed artifact or production acceptance;draft release assessment remains unapproved. Chapter20 now14 core workflows/560 answers plus one project/40 local answers (15 scoped workflows/600). 20.11 static checker,F28/F32/F209,F165 limits,F185 integration and broader source/model/provenance/platform/release acceptance open. Next:20.16 exercises/applied problems and embedded solutions.


## Section20.16 scoped exercises and embedded solutions

[Exercise evidence](chapter-20-exercises-review/README.md):40 prompt/answer records and12lab steps reviewed;28source predicates,eightcommands/fivecompiled fences and three separate supplemental arithmetic demonstrations pass. Baseline and actual replay already pass;executable fences unchanged,no defect invented. Twelve exercise-reference plus12project-reference existing methods ran36invocations each (24methods/72invocations,zero new historical methods). Chapter20 has14core workflows/560answers,oneproject/40answers,and oneexercise workflow/40answers (16scoped workflows/640reviewed answers),not comprehensive chapter acceptance. 20.11 static checker,F28/F32/F209,F165limits/F185integration,installed artifact/model/platform/release and independent acceptance remain open. Next:21.1 Capstone Architecture formal workflow/answer review.


### Section21.1 resume checkpoint — OPEN

[Architecture observations](chapter-21-architecture-resume/README.md):two exact-source observations and actual identical replay retain documented label-only and subnormal-underflow behavior. Not new failed predicates or formal workflow completion. Resume21.1 full contract/reference suite,40answers and12lab-step review next.

Section21.1 partial runtime checkpoint:[three documented commands/two compiled fences](chapter-21-architecture-resume/suite-results.json) passed;12existing methods/12invocations,zero new historical methods. Forty answers/twelve lab-step and broader architecture review remain pending;reuse exact source/fence hashes to avoid duplicate runtime work. Not an additional completed formal workflow.


## Section21.1 scoped architecture workflow and answers

[Architecture evidence](chapter-21-architecture-review/README.md):one scopedworkflow/40answer records/12lab reviews;36source predicates pass. Three priorcommands reused by matching both exactfence digests;twofreshcommands pass. Evidencechain12existingmethods/24invocations,fivecommands/twocompiledfences,zero newhistoricalmethods. Baseline/replay pass;fencesunchanged,no defectinvented. Futuremodule integration/reviewer proposal remainsconceptual with UNASSIGNEDowner;installedartifact/model/platform/release/independent acceptance pending. F28/F32/F209,20.11static,F165/F185 and othergaps retained. Chapter21 nowone scopedworkflow/40localanswers;next21.2 Requirements and Assumptions.


### Section21.2 partial runtime resume — OPEN

[Requirements checkpoint](chapter-21-requirements-resume/README.md):three documented commands/twocompiledfences/12existingmethods pass;one separate fourth structural-only observation accepts a synthetic evidence string as documented,not authentic acceptance. No newhistoricalmethods or completedformalworkflow. Next formal21.2 register/traceability/40answers/12labsteps;owner/independent acceptance and othergaps remainopen. Reuse pin/digests to avoid duplicate runtime.


## Section21.2 scoped requirements workflow and answers

[Requirements evidence](chapter-21-requirements-review/README.md):oneworkflow/40answer records/12lab reviews;32structural source predicates pass,two designobservations and one supplemental monthly-rate derivation separate. Three prior documented commands reused byexactfence hashes;twofreshcommands pass. Checker evidencechain12existingmethods/24invocations,fivecorecommands/twocompiledfences,zero newhistoricalmethods;prior fourth structuralprobe separate. Ten-row mapping reuses unchanged21.1valuation evidence;R01-07scoped cases only,R08-10operationalstore/UNASSIGNEDowner/independent/futureintegration open. Stale Notexecuted matrixlabels reconciled;codefences unchanged,no defectinvented. Chapter21 now2scopedworkflows/80answers;next21.3Project Structure. F28/F32/F209,20.11static,F165/F185 and broader installed/platform/model/release acceptance retained.


### Section21.3 partial source runtime resume — OPEN

[Structure checkpoint](chapter-21-structure-resume/README.md):six named fences staged,three source commands/fourcompiledPythonfences/12existingmethods passed,zero newhistoricalmethods. PYTHONPATHsource injection explicit;no editable/wheel/installedartifact acceptance. Next21.3 formal contracts,40answers/12labsteps and feasible isolated packaging checks;reuse source hashes where unchanged.


## Section21.3 scoped structure,packaging and answers

[Structure evidence](chapter-21-structure-review/README.md):oneworkflow/40answers/12labreviews;11freshcommands pass (offlineeditable/build,cleanwheelinstall,outsidehidden-sourceexample/suite/importprovenance). Twelvewheelcontractpredicatespass. Buildvenvexposespreprovisionedsystemtools;cleanconsumerdoesnot;no-index/no-build-isolation/no-depsadaptationexplicit. Actualwheelhash/memberlistretained;binarynotcommitted. Threepriorsourcecommandsreusedbysixfencedigests. Evidencechain14commands,12existingmethods/36invocations,zero newhistoricalmethods. Fencesunchanged;unexecuteddraftwordingreconciled. Chapter21now3scopedworkflows/120answers;next21.4Numerical/DecimalPolicies. This scaffold'slocalartifactchecksdo not closeotherprojects'installgaps,F28/F32/F209,20.11static,F165/F185,R08-10/owner,platform/model/release/independentacceptance.


### Section21.4 partial runtime resume — OPEN

[Policy checkpoint](chapter-21-policy-resume/README.md):two sourcecommands/twocompiledfences/12existingmethods and3targetedpolicy observationspass;zero newhistoricalmethods. Conflictingambientcontext restored;largecoefficientlimitdocumented,notnewdefect. Formal40answers/12lab/context/conversion/range contractsremainnext;noadditionalcompletedworkflow.


## Section21.4 scoped numerical/Decimal policy and answers

[Policy evidence](chapter-21-policy-review/README.md):oneworkflow/40answers/12labreviews;45sourcepredicates pass viaindependentintegercoefficient/divmod/parityoracle andcontext/inputchecks. Fourseparatearithmeticcontrols;notfinancialmoduleintegration. Baseline/replay pass,codefencesunchanged,no defectinvented. Twoearliercommandsreusedbyexactfencehashes;twofreshcommands pass. Evidencechain4commands/twocompiledfences,12existingmethods/24invocations,zero newhistoricalmethods. Chapter21now4scopedworkflows/160answers;next21.5TVMModule. F28/F32/F209,20.11static,F165/F185,R08-10/owner andcurrency/settlement/model/platform/release/independentacceptance retained.


### Section21.5 partial TVM integration resume — OPEN

[TVMcheckpoint](chapter-21-tvm-resume/README.md):updatedTVM/reexports/newtests+retained21.3tests pass3sourcecommands/24existingmethods,zero newhistoricalmethods. PYTHONPATHsourceexecution only;updatededitable/wheelartifact nottested. Formal21.5range/oracles/40answers/12labreviewnext;earlier21.3artifactevidencehasolderscope.


## Section21.5 scoped TVM workflow,artifact and answers

[TVMevidence](chapter-21-tvm-review/README.md):oneworkflow/40answers/12labreviews;11freshofflineeditable/build/cleanwheelcommands pass. Newartifacthashdiffersfrom21.3;outsidehiddensourceprovenanceverified. Thirty-eightwheelpredicatespasswithindependentclosedpowerreferences andinput/count/overflowcases. Threeearliersourcecommandsreusedbyfivefencedigests;24existingmethods/72invocationsacrosssource/editable/wheel,14commandsevidencechain,zero newhistoricalmethods. Publishedrounded-base/sequentiallimitretainedasobservation,notnewdefect;codefencesunchanged. Chapter21now5scopedworkflows/200answers;next21.6CashFlowModule. F28/F32/F209,20.11static,F165/F185,R08-10/owner andbroaderresources/platform/model/release/independentacceptanceopen.


### Section21.6 partial cash-flow integration resume — OPEN

[Cashflowcheckpoint](chapter-21-cashflow-resume/README.md):3sourcecommands/36existingmethods acrossnewcashflow+TVM+retainedscaffoldsuites pass,zero newhistoricalmethods. Sourceinjectiononly;21.5artifactdoesnotcontainnewcashflowmodule. Formal21.6oracles/range/40answers/12lab/updatedartifactreviewnext;noadditionalcompletedworkflow.


## Section 21.6 — Scoped cash-flow workflow, artifact and answers

[Cash-flow evidence](chapter-21-cashflow-review/README.md): one workflow, 40 answer records and 12 lab-step reviews. All 11 new packaging commands and 62 wheel predicates pass; three additional source properties are recorded separately. The new wheel differs from Section 21.5's artifact, with clean-consumer provenance checked outside the hidden source. Three earlier source commands are reused by seven Python fence hashes. The evidence chain has 36 existing methods and 108 invocations across source/editable/wheel runs; no historical unique methods were added. Documented rounded-base, discounted-leg and `fsum` intermediate limits remain observations, not new defects. Code fences are unchanged. Chapter 21 now has six scoped workflows and 240 reviewed local answers. Next: Section 21.7, Loan Module. Local integration does not close F32. F28/F32/F209, static checking, F165/F185, R08–10, ownership, resources, platforms, model/release and independent acceptance remain open.

### Section 21.7 partial loan integration resume — OPEN

[Loan checkpoint](chapter-21-loan-resume/README.md): three source commands and 48 existing methods across loan/cash-flow/TVM/scaffold suites pass; no new historical methods. This uses source injection. The Section 21.6 artifact does not contain the loan module. Formal oracles, range review, 40 answers, 12 lab steps and an updated artifact remain next; this is not another completed workflow.


### Section 21.7 — Loan numerical contract checkpoint (formal review OPEN)

[Loan contract evidence](chapter-21-loan-contract-review/README.md): all 64 source predicates pass with identical replay, using exact rational discounted-payment sums, type/domain/range and selected scaling/order checks. Two completed oracle commands are separate from the earlier 48-method source checkpoint; no new historical methods, formal workflows or answer records. A costly broad rational attempt was interrupted before results and narrowed explicitly. No executable source changed and no defect was invented. Chapter 21 remains six scoped workflows / 240 reviewed local answers. Next: 21.7's 40 answers, 12 lab steps and updated clean-consumer wheel; 21.6's artifact excludes loans. F28/F32 and all broader model/platform/ownership/release/independent gaps remain open.


## Section 21.7 — Scoped loan workflow, answers and updated wheel

[Loan evidence](chapter-21-loan-review/README.md): 40 worked-answer records and 12 lab-step reviews; all 11 new offline packaging commands pass, including updated clean-consumer wheel, hidden-source provenance, example and suites. 129 wheel predicates comprise 62 retained contracts, 64 loan contracts and three separate integration properties; no new historical methods. Three earlier source commands reused by nine exact Python fence hashes; 48 existing methods / 144 source-editable-wheel invocations, 14-command chain. Supplemental monthly-rate/interest calculations separate. New artifact hash differs from cash-flow wheel at the same illustrative version, not release approval. No executable manuscript change/new defect; documented numerical limits retained. Chapter 21 now seven scoped workflows / 280 local answers. Next: 21.8 Bond Module. F28/F32/F209, static-check, F165/F185, R08–10/ownership and broad resource/model/platform/release/independent acceptance remain open.


### Section 21.8 — Partial bond source checkpoint (OPEN)

[Bond checkpoint](chapter-21-bond-resume/README.md): three source commands / 60 existing methods pass across bond, loan, cashflow, TVM and retained scaffold suites. Explicit source injection; no new historical methods or completed formal workflow. Loan wheel excludes bonds. Next: 21.8 independent pricing/range contracts, 40 answers /12 lab steps and updated installed artifact; Chapter 21 remains seven scoped workflows /280 reviewed answers. F28/F32 and broad acceptance remain open.


## Section 21.8 — Scoped bond workflow, answers and updated wheel

[Bond evidence](chapter-21-bond-review/README.md): 40 answer records /12 lab-step reviews; all11 new offline packaging commands and162 installed-wheel predicates pass. Includes14 independent rational bond-price references,15 rejection checks and4 separate bond properties plus129 retained predicates. Three earlier source commands reused by exact fence hashes;60 existing methods /180 source-editable-wheel invocations, zero new historical methods. New wheel hash differs from loan artifact; same illustrative version is not release approval. No executable source change/new defect; numerical/model limits retained. Chapter21 now8 scoped workflows /320 reviewed local answers. Next:21.9 Return and Performance Module. F28/F32/F209, static-check, F165/F185, R08–10/ownership and broader resources/model/platform/release/independent gaps remain open.


### Section21.9 — Partial return-module source checkpoint (OPEN)

[Return checkpoint](chapter-21-return-resume/README.md):3 source commands /72 existing methods pass across return, bond, loan, cashflow, TVM and scaffold suites. Explicit source injection; no new historical methods or completed formal workflow. Bond wheel excludes returns. Next:21.9 independent numerical/range contracts,40 answers /12 labs and updated installed artifact. Chapter21 remains8 scoped workflows /320 local answers; F28/F32 and broader acceptance remain open.


## Section21.9 — Scoped return workflow, answers and updated wheel

[Return evidence](chapter-21-return-review/README.md):40 answers /12 lab-step reviews;11 new offline packagingcommands and204 installed-wheel predicates pass.162 retained plus18 independent return references,20 rejection cases and4 separate properties. Three return numerical-limit observations separate from predicates and3 retainedTVM/NPV observations; no invented code defect. Exercise39 execution-status answer corrected with original retained. Three prior source commands reused by exact fences;72 existing methods /216 source-editable-wheel invocations, zero new historical methods. New wheel hash differs from bond artifact at same illustrative version; not release approval. Chapter21 now9 scoped workflows /360 local answers. Next21.10 Portfolio Module. F28/F32/F209,static-check,F165/F185,R08–10/ownership and broader resources/data/model/platform/release/independent acceptance remain open.


### Section21.10 — Partial portfolio source checkpoint (OPEN)

[Portfolio checkpoint](chapter-21-portfolio-resume/README.md):3 source commands /84 existing methods pass. Explicit source injection; no new historical methods or completed formal workflow. Return wheel excludes portfolio. Next21.10 independent weighting/domain/range/alignment contracts,40 answers /12 labs and updated installed artifact. Chapter21 remains9 scoped workflows /360 local answers;F28/F32 and broad acceptance remain open.


## Section21.10 — Scoped portfolio workflow, answers and updated wheel

[Portfolio evidence](chapter-21-portfolio-review/README.md):40 answers /12 lab reviews;11 newofflinepackagecommands and243 installed-wheel predicates pass.204 retained plus11 rationaldot references,6 exact-derived weightgates,18 rejections and4 separate properties. Two portfolio numerical-limit observations separate from6 retained observations;no invented code defect. Exercise39executionstatus corrected,original retained. Threepriorsourcecommands reused by exactfences;84 existingmethods /252 source-editable-wheel invocations,zero newhistoricalmethods. Newartifacthash differs at sameillustrativeversion,notreleaseapproval. Chapter21now10 scopedworkflows /400 localanswers. Next21.11 Statistical Module. F28/F32/F209,static-check,F165/F185,R08–10/ownership andbroader data/resource/model/platform/release/independentgaps remainopen.


### Section 21.11 — Partial statistical source checkpoint (OPEN)

[Statistical checkpoint](chapter-21-statistical-resume/README.md): three source commands /96 existing methods pass. Explicit source injection; no new historical methods or completed formal workflow. Portfolio wheel excludes statistics. Next: 21.11 independent statistics/range/immutability contracts, 40 answers /12 labs and updated installed artifact. Chapter 21 remains ten scoped workflows /400 local answers; F28/F32 and broad acceptance remain open.


## Section 21.11 — Scoped statistics workflow, answers and updated wheel

[Statistics evidence](chapter-21-statistical-review/README.md):40 answers /12 lab reviews;11 new offline packaging commands and299 installed-wheel predicates pass.243 retained plus36 independent statistics fields,14 rejections and6 separate properties. Rational pairwise-gap variance oracle differs from source two-pass formula;3 documented statistical limitations separate from8 retained observations. Count type table andexercise39 execution status corrected; no executable source change/new defect. Three prior source commands reused by exact fences;96 existing methods /288 source-editable-wheel invocations,zero new historical methods. New artifact hash differs at sameillustrativeversion,not release approval. Chapter21now11 scopedworkflows /440 localanswers. Next21.12 Simulation Module. F28/F32/F209,static-check,F165/F185,R08–10/ownership and broad data/resource/model/platform/release/independent acceptance remainopen.


### Section 21.12 — Partial simulation source checkpoint (OPEN)

[Simulation checkpoint](chapter-21-simulation-resume/README.md): three source commands /108 existing methods pass. Explicit source injection; no new historical methods or completed formal workflow. Statistics wheel excludes simulation. Next21.12 independent scenario/probability/seed/range/model contracts,40 answers /12 labs and updated installed artifact. Chapter21 remains eleven scoped workflows /440 local answers;F28/F32 and broad acceptance remain open.


## Section 21.12 — Scoped simulation workflow, answers and updated wheel

[Simulation evidence](chapter-21-simulation-review/README.md):40 answers /12 lab reviews;11 new offline commands and355 installed-wheel predicates pass. Controlled RNG-source branch mapping, native same-seed replay and count-derived sample statistics remain separate from distribution/model acceptance. Seed42 n1000 gives480/520 counts and mean99.60000000000001,not an exact100 target. Selected/unselected overflow and underflow limits retained,not new code defects. Exercise39 status/frozen-record wording corrected,code fences unchanged. Three prior sourcecommands reused by exact hashes;108 existing methods /324 invocations,zero new historical methods. New artifact hash differs at sameillustrativeversion,notreleaseapproval. Chapter21 now12 scopedworkflows /480 localanswers. Next21.13 Data Validation Layer. F28/F32/F209,static-check,F165/F185,R08–10/ownership and broader resource/data/model/platform/release/independent acceptance remainopen.


### Section 21.13 — Partial data-validation source checkpoint (OPEN)

[Validation checkpoint](chapter-21-validation-resume/README.md):three source commands /122 existing methods pass (14 validation including two prior DST regressions,plus108 retained). Explicit source injection; no new historical methods or completed formal workflow. Simulation wheel excludes validation. Next21.13 schema/identity/currency/availability/return contracts,40 answers /12 labs and updated installed artifact. Chapter21 remains12 scoped workflows /480 local answers. F28/F32 and broader acceptance remain open.


### Section 21.13 — Partial source contracts and F214 correction (formal review OPEN)

[Contract evidence](chapter-21-validation-contract-review/README.md):46 corrected source predicates/four fresh commands pass;122 existing methods/122 invocations,zero new historical methods. Initial44 passes/two UTC-range exception failures and actual identical replay retained. F214 normalizes unsupported UTC conversion range to ValueError;only the implementation fence changed. Two design observations are separate from predicates. No new wheel or40-answer/12-lab review claimed;Chapter21 remains12 scoped workflows/480 local answers. Next:21.13 formal alignment/steps and updated installed artifact using corrected fence hashes. F28/broad F32,F209/static,F165/F185,R08–10 and broader provenance/data/resource/model/platform/release/independent acceptance remain OPEN.


## Section21.13 — Scoped validation workflow, answers and updated wheel

[Validation evidence](chapter-21-validation-review/README.md):40 answers/12 lab steps reviewed;12 fresh offline packaging commands pass;401 installed predicates (355 retained+46 validation) separate from122 existing methods/366 source-editable-wheel invocations,zero new historical methods. Three prior core source commands reused by21 exact hashes;corrected F214 initialfailures/replay retained,sourcefences unchanged this batch. New validation wheel/16exports differs fromsimulation artifact at sameillustrativeversion,not releaseapproval. Revision/freshness/authentication/adjustment/localtime policies and designobservations separate fromexecution. Chapter21 now13 scopedworkflows/520 localanswers. Next21.14 Visualization Layer. F28/broad F32,F209/static,F165/F185,R08–10 and broader data/resource/model/platform/release/independent acceptance remain OPEN.


### Section21.14 — Partial visualization contracts and F215 (formal review OPEN)

[Plot contract evidence](chapter-21-visualization-contract-review/README.md):41 corrected plot predicates plus3 separate dependency-boundary predicates/five source commands pass;134 existing reference methods/134 invocations,no newly authored unittest methods or historical-unique increment asserted. Initial39 passes/two UTC-range exception failures and actual identical replay retained. F215 normalizes UTC conversion failure to ValueError;only implementation fence changed. Synthetic exact-example PNG retained as base64/hash and visually inspected separately. Formal40 answers/12 labs and updated installed plotting artifact remain OPEN;Chapter21 remains13 scoped workflows/520 local answers. Next continue21.14 formal alignment/dependency/clean-consumer work. F28/broad F32,F209/static,F165/F185,R08–10 and broader source/data/resource/model/platform/release/independent acceptance remain OPEN.


## Section21.14 — Scoped formal visualization workflow and installed artifact

[Visualization review](chapter-21-visualization-review/README.md):40 answers/12 lab steps;18 fresh offline commands and445 installed predicates pass. Clean consumer receives11 repacked provided-runtime dependency snapshots/2745 payload files,verified RECORD hashes/default closure and pip compatibility;not vendor artifacts or approved dependency provenance.134 existing reference methods/402 source-editable-wheel invocations,no newly authored unittest methods/historical-unique increment asserted. Three core source commands reused by23 exact hashes;prior visual PNG inspection separate fromnewinstalledstructurechecks. Harness API/dependency-assumption failures retained with corrected reruns;not numerical defects. Exercises37/39 status answers corrected,Python fences unchanged. Chapter21 now14 scoped workflows/560 local answers. Next21.15 Testing and Verification. F28/broad F32,F209/static,F165/F185,R08–10 and broader dependency/data/resource/model/platform/release/independent acceptance remain OPEN.


## Section21.15 — Scoped testing/verification workflow and installed evidence

[Verification review](chapter-21-verification-review/README.md):40answers/12labsteps/12traceabilityrows;22freshcommands pass.146existing currentreference methods/438source-editable-wheel invocations,no newlyauthored unittestmethods/historical-unique increment asserted.459installedpredicates=445retained+14new benchmark/contract predicates;sharedreturnintegration anddeterministicp0boundary distinctfrom10independentnumeric fields andtwoinvalidcontracts. Toolkitpayload/17exportsunchanged,new12-checkfence executed;statusanswer3corrected. Provideddependency snapshots/pipcompatibility/cleanprefixprovenance retained,notvendorapproval. Priorvisualrecord andfailurehistory separate. Chapter21now15scopedworkflows/600localanswers. Next21.16DocumentationandReproducibility. F28/broadF32,F209/static,F165/F185,R08–10 andbroader dependency/data/resource/model/platform/release/independent acceptance remainOPEN.


## Section21.16 — Scoped documentation and reproducibility workflow

[Documentation review](chapter-21-documentation-review/README.md):40answers/12labsteps;34predicates pass ineachoftwoformalruns,eightPythoncommands/twelveexternalSHA-256subcommands.12currentreference methods/24invocations,no newlyauthored unittestmethods/historical-unique increment asserted. Exactmanualbytes/restrictedfingerprints andseparatePVsourceoutputrepeat;actual99.99999999999999matchesindependent100within1e-10amount. Fingerprintcoversfourstringsonly,notauthenticity/security/fullsourceorfinancialrecord. Standalonehelpernotintegratedintoearliertoolkit;prior146-method/wheelevidenceseparate. Statusanswer39corrected,codefencesunchanged. Chapter21now16scopedworkflows/640localanswers. Next21.17FinalIntegratedCaseStudy. F28/broadF32,F209/static,F165/F185,R08–10 andbroadersecurity/provenance/data/resource/model/platform/release/independentacceptance remainOPEN.


## Section21.17 — Scoped final integrated-case workflow

[Case review](chapter-21-integrated-case-review/README.md):40answers/12labs;23freshcommands and491installedpredicates pass,including32casecontrols.158currentreference methods/474source-editable-wheelinvocations,no newlyauthored unittestmethods/historical-unique increment asserted. Exactexternalcase/testpathworkswithinstalledtoolkit;caseisnotwheelmember. Independentreturns/weighting/crossstats/separatevaluations,actualpair/timing/ordertrace,controlledfutureavailability/misalignment/RNGchecks distinctfrommodelapproval. Native20drawsseed42produce11up/9down,mean101.00000000000001,count-derivedreferenceagrees;nominalmodelmean100notnativesampleconstraint. Harnesssyntaxfailure/correctionretained;codefencesunchanged,statusanswer38reconciled. Chapter21now17scopedworkflows/680answers;next21.18. F28/broadF32,F209/static,F165/F185,R08–10andbroaderdependency/data/resource/model/platform/release/independentacceptanceopen.


## Section 21.18 — Scoped further-study and transition workflow

[Transition review](chapter-21-transition-review/README.md): 40 answers/12 lab-step contracts, six successful commands, 12 existing reference methods/24 script-suite plus24 observer-driven invocations (48 total), and 12 independent observed-expression predicates repeated in first/replay. Exact rational/decimal references distinguish amount, return, squared-return and sensitivity units. Standalone script does not import/validate toolkit; prior wheel/model/visual evidence remains separate. Deferred status paragraph and Exercise39 reconciled; Python fence unchanged. Chapter21 now18 scoped workflows/720 local answers. Reaching final numbered draft is not completion of comprehensive Book1 validation. Next: F32 Section2.12 shared monetary-input representation/conversion integration follow-up using prior33 supported cases and AttributeError record. F28/F32/F209/F165/F185,V10/V13/V14,R08–10 and broader owner/data/model/platform/release/independent/canonical acceptance remain OPEN.


## F32 — Shared-input representation follow-up

[Evidence](shared-input-f32-review/README.md):16baseline passes/22failures reproduced identically;three explicit Decimal guards now yield38/38 corrected predicates in both runs and34/34 regression cases with256 predicates. The33 prior supported cases retain independent rational first-crossing/balance references;the formerly crashing string fixture is now a validation diagnostic. Historical failure evidence retained;no new exercise/workflow or historical-method counts added. Representation crash addressed,F32 broader parsing/context/currency/resource integration remains OPEN,as doF28/F209/F165/F185 andV10/V13/V14/independent/model/platform/release/canonical acceptance. Next:F209 Section20.8 iterable shape/order boundary review.


## F209 — Scoped collection/order boundary follow-up

[Evidence](collection-f209-review/README.md):14baseline passes/21 new policy failures reproduced;35/35 corrected predicates pass twice,with45 retained source predicates,one supplemental units check andfive commands. Reject Mapping/Set/text/buffer before iteration;retain list/tuple/generator/range/reversed/explicit-values-view behavior,late iterator exception identity,ownership and selected rational NPVs. Historical three design observations stay separate. F209 remains OPEN for hidden upstream order/provenance and ingestion resources;F28/F32/F165/F185 andbroader model/platform/release/independent/canonical acceptance remainOPEN. No new answer/workflow/historical-method counts. Next:V10 simulation/statistical evidence crosswalk,starting18.1.


## V10 — Scoped Section18.1 estimator assumptions

[Evidence](v10-simulation-foundations/README.md):105predicates pass twice with16exhaustiveIIDfour-drawpaths;80direct summary fields,16callerinterval decisions,sixIIDdistribution aggregates,two dependent-sampleSE fields andone dependent-joint variance kept distinct. ExactP(estimatedSE0)=1/8;callermean±1.96SEcoverage7/8onlyforthestatedN4two-pointIIDmodel. DependencecomparisonhasVar(mean)100withsourceSE0;no seed/IID/generatorquality ornominalcoveragecertification. Fourcommands/20invocationsof10existingmethods;source-identicalprior55predicate/F173evidenceretained. No newanswers/workflows/historicalmethods counted. V10INPROGRESS,next18.2generator/seed/finite-resolutioncrosswalk. F28/F32/F209/F165/F185 andbroaderplatform/model/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.2 generator/resolution assumptions

[Evidence](v10-generator-resolution/README.md):47predicates pass twice across11thresholdcases;22actualsource map/callbackchecks,22conditional-gridalgebra checks,onenative-supportobservation andtwo supplementalinterpretations. Underexplicituniform-mass53bitgridassumption,q=ceil(2^53P)/2^53,0<=q−P<2^-53;subgridpositivePacceptsonecell. Controlledsourcecalls are notPRNGuniformity/independence/rare-eventcertification. Allsixpriorlistinghashesmatch;F174/78predicateandNumPy/state/spawn evidence retainedatoriginalscope. Fourcommands/20invocationsof10existingmethods;no newanswers/workflows/historicalmethods. Next18.3reproducibility/configuration/draw-ordercrosswalk. V10INPROGRESS;F28/F32/F209/F165/F185 andbroaderplatform/model/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.3 reproducibility/partition assumptions

[Evidence](v10-reproducibility-partitions/README.md):66predicates pass twice,fivepartitions. Actualfresh-seedsourcecallsrestartprefixes;4+4callermean105versusfull100,while2+6/6+2matchmean100despitedifferentdrawmapping. Externaltrustedstatecontinuationmatchesfulltrace/count;notanativecheckpoint/parallelAPI. Independent90+20k/Nreportarithmeticseparatefromsame-librarydrawobservation. Fourformalcommands/20invocationsof10existingmethods;allfourpriorlistinghashesmatch,F175/63predicate/encoding/NumPyevidencepreservedatoriginalscope. No newanswers/workflows/historicalmethods. Next18.4outcome/model/measureandestimatorcrosswalk;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderplatform/model/release/independent/canonicalacceptanceopen.


## V10 / F216 — Section18.4 fee and threshold integration

[Evidence](v10-outcome-thresholds/README.md):28pass/3failbaseline andidenticalreplay retained;31correctedpredicates pass twice,plus75retainedregressionpredicates/threecommands. Source rejects reported netvalues if rounding changes strictlatentnet<100classification;exacttiesvalid. This narrowmodelcost100policy doesnot recoverlatentfees orvalidatearbitrarythresholds/nonstrictloss/modelmeasure. Sixassumptionrecords keepactualsource,controlledmapping andexactdistributionreferences separate. No newanswers/workflows/historicalmethods. Next18.5return-model/estimatorcrosswalk;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderplatform/model/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.5 return-distribution assumptions

[Evidence](v10-return-distribution/README.md):56predicates pass twice acrossfour(m,s)cases. Controlledtwo-pointstandarddraws andnative transformations/summary fields distinct fromnormalexpected_terminal formula;exp(m)cosh(s) differsfromexp(m+s²/2)despitematchinglogmean/variance. Geometriccenter iscallerwork,notuniquetwo-pointmedian. Fixedpairedquadrature isnotIID;sourceSEfield arithmetic doesnotvalidateitsuncertainty. Fourformalcommands/20invocationsof10existingmethods,priorF177/78predicate listingidentityverified. No sourcechange/defect ornewanswers/workflows/historicalmethods. Next18.6path/horizon/discretization/dependencecrosswalk;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderplatform/model/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.6 path-grid/dependence assumptions

[Evidence](v10-path-monitoring/README.md):51 supplemental predicates pass twice. Three caller-coupled coarse/fine pairs share terminal100/SE0 but native lower95 monitor seesone finehit/zero coarsehits. T4/8steps vsT1/2steps verifies equal dt and distinctgridlengths withoutchangingpathcount. Fixed antitheticdraws are notIID/model/continuous-monitoringvalidation. Fourformalcommands/20invocationsof10existingmethods;priorF178/76predicate listingidentityverified,originalfailurespreserved. No sourcechange/defect ornewanswers/workflows/historicalmethods. Next18.7scenario-analysisassumptions;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderplatform/model/release/independent/canonicalacceptanceopen.


## V10 — Section18.7 partial dependence checkpoint (runtime unavailable)

[Partial evidence](v10-scenario-dependence/README.md):18 supplemental exact BigInt algebra checks pass twice for three explicitly weighted joint laws with identical±10% asset marginals,E(terminal)100/P(loss)1/2 but populationP&Lvariance100/52/4 andconditionalmeanloss10/6/2. No Python/source/demo/unittest/compile executed:executionenvironment unavailable. PriorF179/69predicate/21failure evidence retained at originalscope. Preparedsource runner explicitlyunexecuted;no newanswers/workflows/historicalmethods orsourceimplementationchange. Nextremains18.7nativefixture replay/completion,then18.8. V10INPROGRESS;F28/F32/F209/F165/F185 andbroaderintegration/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Section18.7 fee/dependence partial checkpoint

[New evidence](v10-scenario-dependence/fee-checkpoint-r37.md):36 supplemental exact BigInt checks pass twice across12fee/joint-law fixtures. Fee10 givesexpectedP&L−10foreachlaw butstrictlossprobabilities1/2,3/4,1;ties/fee-once/monotonicity distinguished. Preparednative runner extendspriorcases butremainsunexecuted;Python/source/demo/unittest/compile blockedbyunavailableexecutor. No sourcechange/defect ornewanswers/workflows/historicalmethods. Nextremains18.7nativefixture replay/completion,then18.8. V10INPROGRESS;F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Section18.7 aggregation/overlap partial checkpoint

[New evidence](v10-scenario-dependence/aggregation-checkpoint-r38.md):15supplemental checks pass twice. Overlappingconditional-meanrows normalizebutchangeatomiclaw/mean0→5;disjointgroupspreservemean0butcollapsingtozeromeans erasesstrictlossprobability1/2→0. Theseareexternalmodel-contractcounterexamples,not sourcebugs. Nativeaggregationrunner preparedbutunexecuted;Python/source/demo/unittest/compile stillblockedbyunavailableexecutor. No sourcechange/newanswers/workflows/historicalmethods. Nextremains18.7nativeaggregation/fee/dependencereplay/completion,then18.8. V10INPROGRESS;F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Section18.7 native runtime complete at scoped level

[Evidence](v10-scenario-runtime-2026-11-21/README.md):executorrestored;preparednativechecks pass twice.15dependence/feegroups(40valuation/15weighted-summarycalls),threeaggregationrecords and69retainedregressionpredicates agree;fiveformalcommandrecordsperrun passthroughactualdemo/tests/import/compile.40invocationsof10existingmethodsover tworuns,not40uniquehistoricalmethods. Current468fcff1sourceidenticaltoolderpreparedpins. Initialoutputguardwrapperfailure/sourceandrerunretained;nofinancialsourcechange/defect. Earlier18/36/15algebra andF179/21failure evidencepreserved,notrecounted. Next18.8MonteCarlo-estimationassumptions. V10INPROGRESS;F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.8 paired-estimator/covariance assumptions

[Evidence](v10-paired-estimation/README.md):545predicatespass twice over27weightedorderedN3pairedpaths.486nativeestimatefields,27caller covariance comparisons,27nativeinterval/exactdecisions,fiveexactmodelaggregates distinct. TrueVar(meanDifference)=50/3;ignoringwithinpaircovariance gives250/3. Exactfixture-normalintervalcoverage25/32,notsource95%certification. Fourformalcommands/24invocationsof12existingmethods;priorF180/104predicate listingidentityverified,13originalfailurespreserved. InitialobserverJSONFractionfailure/sourceandcorrectedreruns retained;nofinancialsourcechange/defect/newanswers/workflows/historicalmethods. Next18.9convergenceassumptions;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.9 nested-prefix convergence assumptions

[Evidence](v10-nested-convergence/README.md):738predicatespass twice across81weightedfour-observationpaths.648nativeprefixsummaryfields,81error-worseningdecisions,nineexactmodelaggregates separate. Cov(mean2,mean4)=50;Var(mean4−mean2)=50versusnaiveindependentsum150. P(largerprefixerrorworsens)=17/64forthisstatedIIDmodel,notasymptoticcertification. Fourformalcommands/24invocationsof12existingmethods;priorF181/88predicate listingidentityverified,12originalfailurespreserved. No sourcechange/defect/newanswers/workflows/historicalmethods. Next18.10confidence/simulation-errorassumptions;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.10 Wilson finite-coverage assumptions

[Evidence](v10-wilson-coverage/README.md):378checks pass twice:64nativeendpoints/288nativeintervalvsexactscoredecisions/18exactbinomialmass/eightsymmetryaggregates.32nativeWilsoncallscachedfor18N/pcoveragecases. Coveragevaries(e.g.N10,p.01→.9043820750),notanexactnominal95%guarantee/defect. Fourformalcommands/24invocationsof12existingmethods;priorF182/88predicate listingidentityverified,19originalfailures/observertransitionspreserved. No sourcechange/newanswers/workflows/historicalmethods. Next18.11portfolio-simulationassumptions;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.11 moments/correlation/joint-tail assumptions

[Evidence](v10-portfolio-moments-tails/README.md):32checks pass twicefortwo64-rowfinitecallerjointlaws. Equalassetmarginals/covariance0/portfolio variance.02butseverelossprobabilities1/64versus1/16;sourceanalytical/summaryfields andexactmomentschecked. Thesearedeterministicnon-Gaussianenumerations,notnativeGaussian-samplerorIID-SEacceptance. Fourformalcommands/24invocationsof12existingmethods;priorF183/90predicate listingidentityverified,15originalfailurespreserved. No sourcechange/defect/newanswers/workflows/historicalmethods. Next18.12risksimulation;V10INPROGRESS,F28/F32/F209/F165/F185 andbroaderintegration/resource/model/platform/release/independent/canonicalacceptanceopen.


## V10 — Scoped Section18.12 VaR/ES aggregation assumptions

[Evidence](v10-risk-aggregation/README.md): 62 checks pass twice for an explicit 625-state equal-weight joint law. Three conversion lists, 27 numeric fields, 24 permutation results and eight caller aggregation decisions remain separate. At alpha .95, component VaRs sum to 0 while combined VaR is 100; component ES sums to 160 versus combined ES 103.2. Exact enumeration is not IID simulation or confidence/backtest acceptance. Four formal commands invoke the twelve existing methods 24 times. Prior F184/58-predicate listing identity and fourteen initial failures are preserved. F185 negative-terminal and F32 shared-model integration remain OPEN. No source change or new answer/workflow/historical-method totals. Next: 18.13 computational-performance assumptions. V10 remains IN PROGRESS; F28/F32/F209/F165/F185 and broader acceptance remain open.


## V10 — Scoped Section18.13 streaming/batch-order assumptions

[Evidence](v10-performance-order/README.md): 1,465 predicates pass twice with identical rows: 1,215 exact-moment fields across 243 deterministic five-observation paths, 30 streaming fields, 180 batch fields, 36 exact state comparisons and four storage/partition checks. Selected same-generator serial order is explicit; no parallel/NumPy independence, speedup or peak-memory acceptance. Four formal commands invoke twelve existing methods 24 times. F186 whole-source identity matches; three original failures and 39 earlier corrected predicates retain their scope. No source change or new answer/workflow/historical-method totals. Next: 18.14 chapter-project assumptions/integration. V10 remains IN PROGRESS; F28/F32/F209/F165/F185 and broader acceptance remain open.


## V10 — Scoped Section18.14 project/risk/stream integration

[Evidence](v10-project-integration/README.md): 2,520 predicates pass twice: 1,944 report fields against exact moments/atom-tail oracles over 81 deterministic four-value paths and three alpha levels, 81 conversion lists, 486 sibling risk comparisons and nine project/stream fields. Sibling agreement is distinct from independent expectations and IID/model acceptance. Four command records invoke twelve existing project methods24 times; sibling listings import/compile only. Prior F187 source identity, eleven baseline failures,56 corrected predicates and observer records retain scope. No source change/new workflow/answer/step/historical-method totals. Next:18.15 chapter-wide exercise/applied-problem assumptions. V10 remains IN PROGRESS; F28/F32/F209/F165/F185 and broader acceptance stay open.


## V10 — Partial Section18.15 Exercise45 information-loss checkpoint

[Evidence](v10-exercise45-information/README.md): corrected21 predicates pass twice. Two eight-value terminal samples have exact mean100/M2=8/sample variance8/7 but different VaR at.75 and.90; selected ES also differs at.90. Native stream/project fields match independent exact expectations within stated tolerances. Complete18.15 snippet executes, sibling listings import/compile; no new unittest methods. Initial observer's bit-identical Welford-state assertion failed twice and is retained/corrected to arithmetic tolerance, not a source defect. Section18.15 remains partial: next paired-difference uncertainty (46), boundary-frequency/model-review decisions (49–50), then remaining chapter-wide obligations. No new answer/workflow/step/historical-method totals; V10 and F28/F32/F209/F165/F185 remain open.


## V10 — Partial Section18.15 paired uncertainty/boundary review

[Evidence](v10-paired-boundary/README.md):980 predicates pass twice across80 exact finite IID-pair paths:960 native summary fields,15 joint-law/weighted checks andfive zero-event checks. Paired-mean variance0/400÷3/200÷3 contrasts with naive independent200÷3, so pairing may reduce/increase uncertainty. Zero-event Wilson upper remains positive; selected nonzero binomial probabilities can generate zero observations. Exercise50 is conceptual model-review disposition, not a fabricated acceptance test. Six command records/48 invocations of24 existing methods; no source change/new workflow/answer/step/historical totals. Section18.15 remains partial: next remaining chapter-wide exercise/lab assumption matrix (31–44/47–48 and prior scoped evidence), then progression decision. F28/F32/F209/F165/F185 and broader acceptance remain open.


## V10 — Chapter18 exercise/lab assumption matrix recorded at scoped level

[Evidence](v10-ch18-assumption-matrix/README.md):29 predicates pass twice for remaining31–44/47–48 exercise contracts. Four native demos/suites and compilation per run:ten commands/92 invocations of46 existing methods; path suite has ten, other suites twelve each. Fifty existing exercise and twelve lab contracts reconciled with prior V10 evidence, not recounted as new records. Assessment/project source identities unchanged; no source defect/change. Chapter18 selected V10 crosswalk recorded, while V10/book remain IN PROGRESS. Next: V10 sampler/uncertainty interfaces outside Chapter18, beginning installed21.12 simulation/21.11 statistics contracts; preserve prior wheel evidence. F28/F32/F209/F165/F185 and broader generator/tail/dependence/model/platform/release/independent/canonical acceptance remain open.


## V10 — Installed21.12/21.11 finite-model integration

[Evidence](v10-installed-simulation/README.md):153 predicates pass in two isolated installed-wheel probes with identical rows. Sixteen exact weighted Bernoulli paths verify native mapping/metadata/draw counts and statistics; caller mean-SE sampling variance is117.1875. Native seeded outputs are descriptive, not required model frequencies or RNG-distribution approval. Seven offline build/install/probe commands pass; installed hashes and prior selected fence identities match. Initial Fraction-serialization harness trace retained/corrected; no financial source change. Earlier355 predicates/108 methods and answer/workflow totals not rerun/recounted. Next:21.12 threshold/grid probability and small-value terminal/statistics limits under declared policies. V10/Book1 and F28/F32/F209/F165/F185/broader acceptance remain open.


## V10 — Installed21.12 probability-grid/small-value limits

[Evidence](v10-installed-boundaries/README.md):40 contract predicates pass twice; twelve separate conditional-grid/numerical observations agree. Seven offline build/install/probe commands; exact installed/source hashes verified. Conditional53-bit-grid probabilities differ from arbitrary float p, without certifying actual PRNG law. Small represented-value data can have positive representable reference SD while native variance/SD/caller-SE underflow0; minimum-subnormal terminals can collapse before summary. Declared limitations retained, not new defects or accuracy acceptance. No financial source change/new methods/workflow/answer totals. Next: V10 capstone21.13 price-validation→21.12 caller-parameter boundary (no native calibration adapter), provenance/measure/uncertainty presentation. F28/F32/F209/F165/F185 and broader acceptance remain open.


## V10 — Installed21.13 price-validation/caller-model boundary

[Evidence](v10-validation-model-boundary/README.md):22 predicates pass in two isolated clean-wheel probes; seven offline commands pass and installed/source/prior corrected fence hashes match. Eligible one-day100→125 data can coexist with explicit hypothetical p=.25/.75 one-period models having different model means87.5/112.5; observed native summaries checked independently. Native point-in-time/label/ownership guards distinct from caller horizon/measure/probability provenance. No native calibration adapter, durable model record or independent acceptance invented. No source failure/change; earlier401 predicates/122 methods/answer/workflow totals not rerun/recounted. Next:21.13 revision-history/adjustment/source-basis/freshness boundaries. V10/Book1, F28/F32/F209/F165/F185 and broader acceptance remain open.


## V10 — Installed21.13 revision/basis/freshness boundaries

[Evidence](v10-revision-basis-boundary/README.md):16 predicates pass in two isolated installed-wheel probes; five policy/design observations separate. Seven offline commands pass; source/member/installed/prior corrected hashes match. Native version availability guards are distinct from an explicit caller latest-available fixture policy. Multiple versions, supplied backdated metadata, mixed adjustment basis and old eligible observations illustrate declared boundaries, not authenticity/model acceptance. No financial source failure/change/new method/workflow/answer counts. Next: V10 Section15.8 finite-model mean/bootstrap coverage/dependence crosswalk, preserving prior43 arithmetic predicates/2000-replay/F134 evidence. V10/Book1, F28/F32/F209/F165/F185 and broader acceptance stay open.


## V10 — Section15.8 exact finite-law CI membership/coverage

[Evidence](v10-confidence-coverage/README.md):149 predicates pass twice across eight n3 {0,2} paths and three p values. Normal/supplied-t coverage.27/.75/.27; deterministic exhaustive27/type7 bootstrap.243/.75/.243. This controlled bootstrap design is not ordinary random B27/B2000 coverage. Same-marginal perfectly dependent samples give coverage0; assumptions/counterexamples, not source defects. Four command records/24 invocations of twelve existing methods; F134 whole/listing identity and prior failures/observer/43-predicate/2000-replay records retained. No source change/new workflow/answer/historical totals. Next:15.8 actual stochastic-bootstrap finite-replicate variability versus exhaustive control, percentile/prediction/selection limits. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance stay open.


## V10 — Section15.8 finite-replicate bootstrap variability

[Evidence](v10-bootstrap-variability/README.md):2311 predicates pass twice over384 native calls/B27/54/216 and32 deterministic seeds. Independent histogram/rank replay checks source endpoints; exact conditional multinomial B27 law gives coverage.2499056/.7479342/.2499056, distinct from selected-seed averages and prior controlled exhaustive27. Exact-law calculations do not certify native PRNG/IID/nominal coverage. Original n remains3; quantile Monte Carlo variability, prediction/selection/dependence limits explicit. Four command records/24 invocations of twelve existing methods; F134 source/listing identity and historical failures/observer/43-predicate/2000-replay retained. No source change/new workflow/answer/historical totals. Next15.9 finite-null rejection/multiplicity/post-selection assumptions. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance remain open.


## V10 / F217 — Section15.9 finite-null decisions/multiplicity

[Evidence](v10-sign-null-multiplicity/README.md):2888 predicates pass twice over960 fair-IID sign paths n6–9. Native exact p/decisions and caller.0025 threshold regions independently enumerated. Attained null sizes1/32,1/64,1/128,5/128 differ from nominal.05; family independence changes any-false probability, not20q expectation. F217 qualifies Exercise22: expected count1 needs actual marginal false-rejection probability.05; upper levels imply at most1. Original/corrected prose/counterexample retained; executable fence unchanged. Four commands/24 invocations of twelve existing methods; priorF135 failures/observer/35 predicates preserved, no new workflow/answer/historical totals. Next15.9 alternative-sign power, cost/effect hurdle and post-selection/reference assumptions. V10/Book1 and F28/F32/F209/F165/F185/broader acceptance remain open.


## V10 / F218 — Section15.9 power/effect/selection assumptions

[Evidence](v10-power-selection/README.md):1,267 predicates pass twice:960 native path decisions,36 exact law/weighted checks,four magnitude/effect checks,259 caller selection checks and eight hurdle/reference checks. Selected n8 post-selected directional size9/128 exceeds.05; alternative power and null size remain distinct. Supplemental df2 p-values.07418/.12169 differ from native normal tails; no native t CDF or measured-cost claim. F218 qualifies remaining Section11 false-count paragraph; original/corrected text and unchanged listing retained. Four commands/24 invocations of twelve existing methods; priorF135/F217 failures/observer/evidence retain scope. No new workflow/answer/historical totals. Next15.10 regression residual/design/selection assumptions. V10/Book1,F28/F32/F209/F165/F185/broader acceptance remain open.


## V10 — Section15.10 fixed-design regression/selection assumptions

[Evidence](v10-regression-assumptions/README.md):703 predicates pass twice over34 exact finite error paths plus14 conditional selection paths and a holdout counterexample. True versus mean estimated slope variance1/20=1/20 (IID),31/80 versus13/80 (heteroskedastic),1 versus0 (dependent slope shock). Same-sample selected meanR²4/7 versus predefined1/3; perfect training line can lose to baseline out of sample. Source classical arithmetic is correct; no t/HAC/model acceptance. Four commands/24 invocations of twelve existing methods; F136 whole/fence identity and twelve original failures/61-predicate evidence retain scope. No source change/new workflow/answer/historical totals. Next15.10 exogeneity/influence and upstream alignment/raw-excess/project boundaries; section/V10/Book1 remain partial. F28/F32/F209/F165/F185/broader acceptance remain open.


## V10 — Section15.10 exogeneity/influence/upstream boundaries

[Evidence](v10-regression-boundaries/README.md):501 predicates pass twice across27 selected fits plus caller training replay. Exact16-path omitted-variable law gives expected slope5 versus specified structural2 despite residual orthogonality. Leverage/deletion, positional mispairing, constant/varying benchmark transforms and prescribed project split/hash checked; no causal/timestamp/CAPM/native provenance adapter claimed. Four commands/24 invocations of twelve existing methods; F136 source/fence identity and earlier failures/61-predicate/703-V10 evidence retain scope. No source change/new workflow/answer/historical totals. Selected15.10 assumption crosswalk recorded; next15.11 return-statistic annualization/moments/dependence/selection boundaries. V10/Book1,F28/F32/F209/F165/F185/broader acceptance remain open.


## V10 — Section15.11 return-moment/time-scaling assumptions

[Evidence](v10-return-scaling/README.md):168 predicates pass twice over20 exact four-period paths from IID/common/alternating-sign laws. Marginals match but true sum variances.04/.16/0 differ from expected native scaled sample variance.04/0/4÷75; formula arithmetic is distinct from process calibration. Native compound/geometric fields match independent products/nested roots; caller linear mean.08 differs from expected compounding. Four commands/24 invocations of twelve existing methods; F137 source/fence identity and twelve original failures/46-predicate evidence retain scope. No source change/new workflow/answer/historical totals. Next15.11 tail stability/selection and upstream return-basis/alignment/project boundaries; section/V10/Book1 partial. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.11 historical-tail stability/selection

[Evidence](v10-historical-tail-selection/README.md):267 predicates pass twice:256 native metrics across64 six-return paths/two alphas pluseleven exact weighted/selection-law checks. Under the declared binary IID law, no-bad training probability.531441 becomes.780452463519 after caller lower-VaR selection from two independent identical candidates; future strict-exceedance probabilities.0531441/.0780452463519 preserve atom conventions. No real-data calibration or source defect. Four commands/24 invocations of twelve existing methods; F137 source/fence identity, prior failures/46 arithmetic/168 scaling predicates retain scope. No new workflow/answer/historical totals. Next15.11 return-basis/corporate-action/alignment/project-provenance boundaries; section/V10/Book1 partial. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.11 return-basis/alignment/project boundaries

[Evidence](v10-return-basis/README.md):58 predicates pass twice over13 supplied price paths plus caller transformations/provenance. Split/dividend/FX basis changes, different observation intervals/order/revisions and stale-path dispersion illustrate source numeric boundaries; actual corporate-action/calendar/availability/FX adapters remain unimplemented/unaccepted. Prescribed project hash/separate risk fixture/excess/Sharpe context verified. Four commands/24 invocations of twelve existing methods; F137 identity and prior failures/46 arithmetic/168 scaling/267 tail predicates retain scope. No source change/new workflow/answer/historical totals. Selected15.11 assumption crosswalk recorded; next15.12 rolling-window/order/dependence assumptions. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Partial Section15.12 rolling-mean overlap/timing

[Evidence](v10-rolling-overlap/README.md):89 predicates pass twice:80 native mean fields across16 exact IID-sign paths,five weighted variance/covariance checks and four trailing perturbation/map/lag checks. Adjacent three-window covariance2/9 versus variance1/3; disjoint two-window covariance0 under declared IID law. Native positional lag is distinct from timestamp/venue execution acceptance. Four commands/24 invocations of twelve existing methods; F138 identity, initial observer crash/twelve baseline failures/54 arithmetic predicates retain scope. No source change/new workflow/answer/historical totals. Next15.12 rolling SD/correlation/compounded-window distribution/selection/project-timing boundaries; section/V10/Book1 partial. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Partial Section15.12 rolling distributions/selection

[Evidence](v10-rolling-distributions/README.md):585 predicates pass twice:64 native SD/compound fields,512 correlation fields and nine exact-law aggregates. Adjacent sample-variance covariance1/9 and compounded covariance201/10000; undefined correlation probability7/16 under declared IID signs. Caller lower-window variance expectation5/6 versus1 is selection, not lower process risk. Four commands/24 invocations of twelve existing methods; F138 identity/observer crash/twelve baseline failures/54 arithmetic/89 mean predicates retain scope. No source change/new workflow/answer/historical totals. Next15.12 local-window bankruptcy/global-account and window-policy/EWMA/project/data-timing assumptions; section/V10/Book1 partial. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.12 local-window/account and project policies

[Evidence](v10-rolling-account-policy/README.md):420 predicates pass twice:405 source compounded-window fields over81 deterministic paths and15 account/window/project checks. Local fresh-capital return.21 after loss exits differs from globally zero account wealth; no account revival/API claimed. Fixed versus caller expanding means, positional lag, prescribed project hash and cutoff20 invariance checked; EWMA remains conceptual/no native implementation. Four commands/24 invocations of twelve existing methods; F138 identity/initial crash/twelve baseline failures/54 arithmetic/89 mean/585 distribution evidence retains scope. No source change/new workflow/answer/historical totals. Selected15.12 crosswalk recorded; next15.13 statistical-pitfall/bias/leakage/selection assumptions. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10/F219 — Partial Section15.13 retention/ledger assumptions

[Evidence](v10-selection-ledger/README.md):170 predicates pass twice. Outcome retention changes conditional estimand(.1 selected versus1/150 full conditional;unconditional full0). Native exact n6 null size1/32 implies expected false count5/8 for20 tests; F219 qualifies Section4/Exercise13 nominal-versus-actual wording, unchanged executable fence. Complete20 versus supplied10 trial counts change source thresholds and caller diagnostic decisions; no hidden-ledger audit or real p calibration. Six commands/48 invocations of24 existing methods; F139/F135/F217/F218 evidence scopes preserved. No new workflow/answer/historical totals. Next15.13 timing/revision and ACF/volatility/data/cost/project assumptions; section/V10/Book1 partial. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Partial Section15.13 availability/clock/revision boundaries

[Evidence](v10-asof-boundaries/README.md):68 predicates pass twice:50 numeric/aware known-clock cases and18 latency/revision/unit/domain checks. Native False/equal timestamps do not prove readiness/authenticity; caller latest-eligible selection and processing-delay policies remain supplemental. Fixed offsets only,no new ZoneInfo/platform claim. Four commands/24 invocations of twelve existing methods; F219 whole-source and F139 fence identity verified; earlier failures/42 predicates retain scope. No source change/new workflow/answer/historical totals. Next15.13 ACF/volatility/nonstationarity/data/outlier/cost/project assumptions; section/V10/Book1 partial. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.13 dependence/data/cost/project assumptions

[Evidence](v10-dependence-diagnostics/README.md):175 predicates pass twice over32 exact mixture paths plus caller data/cost/project checks. Raw population covariance0 with squared covariance9/40000; conditional native sample ACF mean−1/4 and constant squared-path rejections do not prove independence. Imputation conventions alter diagnostics; hypothetical.001 cost produces net mean−.001. Conceptual nonstationarity/outlier/causality/project disposition recorded separately. Four commands/24 invocations of twelve existing methods; F219/F139 identities and historical failures/evidence scopes preserved. No source change/new workflow/answer/historical totals. Selected15.13 crosswalk recorded; next15.14 toolkit integration/model-report assumptions. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Partial Section 15.14 shared-fixture integration

[Evidence](v10-toolkit-integration/README.md):108 predicates pass twice across four exact source listings sharing the toolkit CSV. Rational/pairwise report and all selected windows/tail cross-checks pass; three positive price scalings preserve reports. Same-length mispairing accepted; timestamps absent; rolling None versus toolkit ValueError undefined contracts require adapters. Initial observer 107/1 date-expectation failure retained; source unchanged, F140 identities/prior failures/62 predicates retained. Twelve commands across two runs /96 invocations of48 existing methods; no new historical/workflow/answer/step totals. Next15.14 data/inference/tail/model-report/readiness assumptions; section/V10/Book1 partial. F28/F32/F209/F165/F185 and broader acceptance OPEN.


## V10 — Section15.14 toolkit model/report assumptions

[Evidence](v10-toolkit-models/README.md):870 predicates pass twice; exact CI coverage7/8 under16 IID-sign paths versus0 under two shared-sign paths; same marginals do not establish interval coverage. All256 four-point histories give native count/rank/ES checks and exact next strict exceedance49/512, not requested.05. OLS observed fit does not identify intervention means; structural examples external. Prior24-answer/32-step/seven-deliverable/twelve-readiness obligations reconciled without new historical/workflow/answer/step totals. Four commands/24 invocations of twelve existing methods; F140 identities/prior failures/62 predicates and108 shared-fixture scope retained. Selected15.14 crosswalk recorded; next15.15 assessment/model assumptions. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.15 assessment/model assumptions

[Evidence](v10-assessment-assumptions/README.md):826 predicates pass twice;800 external valid-null p-grid decisions plus exact IID/shared-p familywise laws use native Bonferroni threshold. Posterior event examples remain supplemental, not observed-p conversion. Exact linked toolkit covariance is assembled externally into capstone report; native helper report has no covariance field.48 headings/nine gates/rubric100 checked statically; prior F141/F140 failures/49/62 predicates and answer/workflow totals retained. Final eight commands/48 invocations of24 existing methods; earlier passing serialization pair archived separately. No source change/new historical/workflow/answer/step totals. Selected15.15 crosswalk recorded; next remaining V10 descriptive/sampling assumptions15.1–15.7. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.1 descriptive measurement/sampling assumptions

[Evidence](v10-descriptive-design/README.md):171 predicates pass twice. All summary fields over eight fixtures, unit/shift/missing/trim choices and six temporal orderings checked; equal summaries/full products can hide external drawdowns.1–.19. Four exact n2 IID-sign paths give E[s²]=.01 but E[s]=sqrt(.02)/2, not populationSD.1. Singleton rational-type observer crash and170/1 drawdown-oracle first/replay retained, corrected without manuscript change. Final four commands/24 invocations of12 existing methods; F127 identities/prior five failures/32 predicates/24 answers/six tasks retain scope. No new historical/workflow/answer/step totals. Next15.2 location/quantile/selection assumptions then15.3–15.7. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.2 quantile/selection/exposure assumptions

[Evidence](v10-quantile-design/README.md):975 predicates pass twice;64 exact n3 four-point histories/five quantiles verify native type7/nearest ranks/loss reflection. External next strict-breach laws39/128 versus9/64 illustrate small-sample estimator limits,not calibrated.05 risk. Nearest-rank negative-reflection counterexample and beginning/ending exposure/trim/stress policies explicit. Final four commands/24 invocations of twelve existing methods;F128 identities/prior nine failures/49 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next15.3 variance/denominator/dependence then15.4–15.7. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.3 variance/denominator/dependence assumptions

[Evidence](v10-variance-models/README.md):303 predicates pass twice across20 temporal paths and three cross-asset laws. Identical daily marginal variance.01 permits four-period sum SD.2/.4/0 under IID/shared/alternating laws;native square-root scaling does not validate dependence. Expected ddof1 variance.01/0/1⁄75 and all-n downside denominators checked independently. Four commands/24 invocations of twelve existing methods;F129 identities/prior observer error/twelve source failures/47 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next15.4 shape/moment assumptions,then15.5–15.7. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.4 shape/moment-identification assumptions

[Evidence](v10-shape-models/README.md):65 predicates pass twice. Two deterministic72-observation finite laws share first four raw moments/full native reports(skew0,kurtosis3,excess0) but strict R<−.02 frequency differs0 versus1/72. Raw-power central-moment oracles,adjusted-estimator labels,stress/selection and affine transforms checked;no Gaussian/tail identification or forecast accepted. Final four commands/24 invocations of twelve existing methods;F130 identities/prior ten failures/49 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next15.5 covariance/pairing,then15.6–15.7. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.5 covariance/joint-law/pairing assumptions

[Evidence](v10-covariance-models/README.md):283 predicates pass twice across30 pairings with fixed marginal samples,ddof/correlation/portfolio/matrix oracles. Zero covariance under Y=100X² coexists with joint event.2 versus independence product.08. External pairwise-subset matrix has quadratic−6,distinct from selected common-row native matrix quadratic2;no PSD/alignment/independence approval claimed. Four commands/24 invocations of twelve existing methods;F131 identities/prior eight failures/44 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next15.6 correlation/selection,then15.7. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.6 correlation/selection/aggregation assumptions

[Evidence](v10-correlation-models/README.md):123 predicates pass twice. Caller selection changes independent fair-sign pair correlation0 to±1;within-group−1 coexists with pooled Pearson5/7 and Spearman19/35. Twelve tied pairings verify ranks/Pearson/Spearman/rolling/matrix fields against independent counted-rank/raw-sum oracles. Strict monotone versus tie-creating transforms distinguished. Four commands/24 invocations of twelve existing methods;F132 identities/prior seven failures/50 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next15.7 sampling/estimation,then remaining V10 reconciliation. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section15.7 finite sampling-design assumptions

[Evidence](v10-sampling-design/README.md):416 predicates pass twice. Exact six WOR and sixteen WR size-two designs give mean variance5/12 versus5/8; mismatched FPC gives5/16. Census/local selected-frame bias, duplicate unit/value identity and256 empirical resamples distinguished; conditional bootstrap variance5/16 differs from original n−1 estimate5/12. Native B128/seed11 replay and pairwise SE checked. Four commands/24 invocations of twelve existing methods; F133 identities/nine baseline failures/34 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Nextremaining V10 scope/evidence reconciliation;selected15.1–15.15 crosswalks do not close V10/Book1. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Scope reconciliation and14.1 probability-model assumptions

[Evidence](v10-scope-probability-models/README.md):59 predicates pass twice. Pinned322 locked sections/eight companions and47 prior V10 README hashes indexed;50 heuristic-marker documents remain manual candidates,not completion evidence. Two observer inventory errors (188 omitted early chapters;325 included three companions) retained with failed first/replays. Native14.1 finite joint-law/measure models show same marginal law but mean variance1/4 versus1;physical expectation110 versus teaching pricing expectation100 distinguished. Final four commands/24 invocations of twelve existing methods; F110 source/listing,six baseline failures/30 predicates/22 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next14.2 event/sample-space assumptions,then14.3–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.2 event/sample-space assumptions

[Evidence](v10-event-space-models/README.md):1093 predicates pass twice. All16 events/256 event pairs checked against independent atom/membership laws;same Cartesian labels permit joint probabilities.25/.5/0 with identical marginals. Zero-mass/nonempty events,coarsening/severity,relative complements and caller selection distinguished. Four commands/24 invocations of twelve existing methods;F111 source/listing/five baseline failures/34 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next14.3 probability-rule assumptions,then14.4–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.3 probability-rule assumptions

[Evidence](v10-probability-rule-models/README.md):1632 predicates pass twice. Three finite laws/all256 event pairs check native conditionals and exact independence;zero denominators,tolerance gap.024,directed1/4 versus5/13,partition omissions/overlap and Bayes/total-probability assembly distinguished. Four commands/24 invocations of twelve existing methods;F112 source/listing/nine baseline failures/40 predicates/24 answers/ten steps retained. No source change/new historical/workflow/answer/step totals. Next14.4 conditional-probability assumptions,then14.5–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.4 conditioning/base-rate/regime assumptions

[Evidence](v10-conditioning-models/README.md):721 predicates pass twice. Two finite laws/all256 conditional pairs,96 Bayes/joint-table cases and tiny positive evidence checked against exact rational laws. Conditioning on a union changes independence;unchanged conditional rates with new regime mix change aggregate risk;case-mix reversal is external algebra,not causality. Four commands/24 invocations of twelve existing methods;F113 source/listing/six failures/33 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next14.5 independence assumptions,then14.6–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.5 independence/joint-law assumptions

[Evidence](v10-independence-models/README.md):281 predicates pass twice. Bernoulli constructors impose product laws;XOR is pairwise but not mutually independent. Fixed loan marginals admit varying joint default/union risk;zero covariance and conditional regime independence do not establish unconditional independence. Four commands/24 invocations of twelve existing methods;F114 source/listing/six failures/41 predicates/24 answers/eight tasks retained. No source change/new historical/workflow/answer/step totals. Next14.6 random-variable assumptions,then14.7–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.6 random-variable mapping assumptions

[Evidence](v10-random-variable-models/README.md):679 predicates pass twice. All81 four-state payoff mappings check pushforward/event/mean/pairwise variance/affine contracts;coarsening loses source-state information and equal marginals permit portfolio variances.5/1/0 under different joint mappings. Units and actual128-draw replay/transform distinguished. Four commands/24 invocations of twelve existing methods;F115 source/listing/six failures/30 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next14.7 discrete-variable assumptions,then14.8–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.7 discrete-variable/binomial assumptions

[Evidence](v10-discrete-variable-models/README.md):1283 predicates pass twice.35 small binomial parameter cases use exhaustive binary paths;385 thresholds distinguish inclusive CDF/strict tail. Same mean3 permits count variances1.5/.5/9 under IID/heterogeneous/shared laws;regime mixture and fixed-loss unit scaling separated. Four commands/24 invocations of twelve existing methods;F116 source/listing/seven failures/48 predicates/24 answers/ten tasks retained. No source change/new historical/workflow/answer/step totals. Next14.8 continuous-variable assumptions,then14.9–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.8 continuous-variable assumptions

[Evidence](v10-continuous-variable-models/README.md):303 predicates pass twice. Independent100-digit density/CDF/survival/interval/quantile references;model memorylessness and unit conversions distinguished from empirical claims. External censoring creates an atom;an exponential mixture with mean1 has variance2 and loses memorylessness. Four commands/24 invocations of twelve existing methods;F117 source/listing/six failures/31 predicates/24 answers/ten requirements retained. No source change/new historical/workflow/answer/step totals. Next14.9 expected-value assumptions,then14.10–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.9 expected-value/factorization assumptions

[Evidence](v10-expectation-models/README.md):52 predicates pass twice. Fixed-exposure losses depend on conditional LGD;random exposure/LGD products require joint assumptions even within default. Matching-measure linearity,periodic discount/pricing-measure distinctions,utility and regime composition checked on finite models. Preparatory observer SyntaxError retained,with no financial-source execution before correction. Final four commands/24 invocations of twelve existing methods;F118 source/listing/nine failures/37 predicates/24 answers/ten requirements retained. No source change/new historical/workflow/answer/step totals. Next14.10 variance/SD assumptions,then14.11–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.10 variance/SD model assumptions

[Evidence](v10-probability-variance-models/README.md):53 predicates pass twice. Exact finite laws distinguish covariance,zero-covariance dependence,IID sampling denominators,correlated default counts and additive-horizon scaling. Four commands/24 invocations of twelve existing methods;F119 source/listing/nine failures/34 predicates/24 answers/ten steps retained. No financial-source change/new historical/workflow/answer/step totals. Next14.11 covariance/correlation assumptions,then14.12–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.11 covariance/correlation assumptions

[Evidence](v10-covariance-assumptions/README.md):119 predicates pass twice. Six fixed-marginal pairings,signed affine scales,exhaustive IID paired estimators,tail-event contrasts and signed-weight/multi-asset PSD limits checked. Four commands/24 invocations of twelve existing methods;F120 source/listing/eight failures/29 predicates/24 answers/ten steps retained. No source change/new historical/workflow/answer/step totals. Next14.12 common-distribution assumptions,then14.13–14.17 and other marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.12 distribution-selection assumptions

[Evidence](v10-distribution-selection/README.md):142 predicates pass twice. Twenty small binomial parameter fixtures,ordinary Poisson/rate-mixture contrast,waiting/uniform unit contracts and actual256-count replay checked;external model laws distinguished. Four commands/24 invocations of twelve existing methods;F121 source/listing/five failures/39 predicates/24 answers/ten steps retained. No source change/new historical/workflow/answer/step totals. Poisson extremes/rare simulated tails remain open. Next14.13 normal assumptions,then14.14–14.17/marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.13 normal-model assumptions

[Evidence](v10-normal-assumptions/README.md):54 final predicates pass twice. Independent201-term normal density integrals/inversion check central probabilities,quantiles,units and unfloored loss conventions;mixture/joint-normal caveats and actual256-draw replay separated. Initial unsupported-Fraction observer error retained;declared int/float input contract respected in final runs. Four final commands/24 invocations of twelve existing methods;F122 source/listing/seven failures/36 predicates/24 answers/ten steps retained. No source change/new historical/workflow/answer/step totals. Narrow/extreme-tail/market-fit gaps remain. Next14.14 sampling,then14.15–14.17/marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.14 sampling-design assumptions

[Evidence](v10-sampling-assumptions/README.md):58 predicates pass twice. Exhaustive small-sample interval coverage,IID SE,conditional bootstrap,shared-shock and replacement-design laws distinguished from actual256 weighted draws/128 bootstrap means and quantile replay. Six commands/24 invocations of twelve existing methods/two separate illustrations;F123 source/listing/four failures/33 predicates/24 answers/ten steps retained. No source change/new historical/workflow/answer/step totals. Tiny-weight/runtime/dependence-aware bootstrap gaps remain. Next14.15 RNG/reproducibility,then14.16–14.17/marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.15 RNG/reproducibility assumptions

[Evidence](v10-rng-assumptions/README.md):34 predicates pass twice. Actual state/call-order and uniform/normal/scenario replay,exact paired shifts,finite CRN/antithetic covariance laws and narrow-manifest limits distinguished. Six commands/24 invocations of twelve existing methods/two illustrations;F124 source/listing/five failures/32 predicates/24 answers/ten requirements retained. No source change/new historical/workflow/answer/step totals. Parallel independence/security/rare-weight/cross-runtime gaps remain. Next14.16 probability simulator,then14.17/marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.16 integrated simulator assumptions

[Evidence](v10-simulator-assumptions/README.md):26 predicates pass twice. Actual256-draw summaries/default trials and128-bootstrap replay separated from finite model/uncertainty/provenance laws;rounded sub-ULP payoff stress limit recorded. Six commands/24 invocations of twelve methods/two exact20,000-draw drivers;F125 source/listing/seven failures/48 predicates/24 answers/five phases retained. No source change/new historical/workflow/answer/step totals. Correlated-default/calibration/bootstrap/tiny-weight/runtime gaps remain. Next14.17 applied exercises,then marked interfaces. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section14.17 applied-assessment assumptions

[Evidence](v10-capstone-assumptions/README.md):40 predicates pass twice. Native binomial/scenario/summary/bootstrap/CDF checks separated from external screening,correlated-count,normal-loss and audit laws;actual1000/20000 draws and500 bootstrap means replayed. Four commands/24 invocations of twelve existing methods;F126 source/listing/eleven failures/49 predicates/24 answers/twelve rubric items retained. No source change/new historical/workflow/answer/step totals. Selected14.1–14.17 crosswalk recorded,not V10/Book1 closure. Next refresh/reconcile remaining marked sections/companions against v10-scope-probability-models/scope-index.json and manually disposition candidates. F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Remaining-source queue refresh after Chapter14

[Evidence](v10-remaining-scope-2026-11-28/README.md):336 inventory/hash predicates pass twice;322 locked sections/eight companions and all330 retained source identities verified.64 scoped V10 README references catalogued,not rerun/independently accepted.50 marker documents and26 outside selected14/15/18 groups remain heuristic candidates,not a completion percentage or26 proven unfinished sections. Next concrete item6.13 RNG,then6.17 companion and queued13/16/17/21 interfaces with fresh prior-evidence disposition. No new native execution/source change/answer/workflow/historical totals. V10/Book1,F28/F32/F209/F165/F185/broader acceptance open.


## V10 — Section 6.13 RNG assumptions

[Evidence](v10-ch06-rng-2026-11-28/README.md):21 predicates pass twice; six commands/16 invocations of eight existing methods; source replay/chunk/scale checks separated from finite dependence laws. No source change or historical totals. Next6.17 companion. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section6.17 companion assumptions

[Evidence](v10-ch06-companion-2026-11-28/README.md):13 supplemental predicates pass twice; four commands/40 invocations of20 existing methods. Prompt/answer and source identities retained; RNG replay and exact scenario/label assumptions separated. No source/new historical totals. Next13.8 return aggregation, then remaining queue. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section13.8 average-return assumptions

[Evidence](v10-ch13-mean-assumptions-2026-11-28/README.md):66 supplemental predicates pass twice; 12 existing native methods pass each run, six illustration executions per run. Independent rational factor/variance checks and scenario versus serial/rebalanced portfolio distinctions retained. No source change or new historical/workflow/answer/step totals. Next13.11 volatility, then remaining queue. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section13.11 volatility assumptions

[Evidence](v10-ch13-volatility-assumptions-2026-11-28/README.md):59 supplemental predicates pass twice; exact data/formal listing compiles and 12 existing methods pass each run. Finite covariance/compounding/return-convention laws separated from source rolling/downside/stress/signed-exposure checks. F105 original failures and answer/project evidence retained. No source change/new historical/workflow/answer/step totals. Next13.13 then remaining queue. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section13.13 risk-adjusted performance assumptions

[Evidence](v10-ch13-risk-adjusted-assumptions-2026-11-28/README.md):51 supplemental predicates pass twice; 12 existing native methods pass per run. Exact pairwise variance, downside, rate alignment, benchmark date association and path-dependent drawdown laws distinguished from source calls. No source change or new historical/workflow/answer/step totals. Next13.14 then remaining queue. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section13.14 analyzer assumptions

[Evidence](v10-ch13-analyzer-assumptions-2026-11-28/README.md):24 initial observer predicates retained; tightened residual gate gives28 pass twice. Exact formal listing compiles and12 existing methods pass each run. Rational return/risk report, flow neutrality versus IRR, multiple-root brackets and loss/undefined-ratio boundaries checked. No source change/new historical/workflow/answer/step totals. Next13.15 then remaining queue. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section13.15 chapter assessment assumptions

[Evidence](v10-ch13-applied-assumptions-2026-11-28/README.md):38 supplemental predicates pass twice; exact listing compiles and12 existing methods pass each run. Dividend cash/reinvested paths, two strategy ledgers, benchmark association and IRR/TWR scale checks separated from supplemental scorecard design. F109 original failures and30 answers/five applied problems retained. No source change/new historical/workflow/answer/step totals. Next queued16/17/21 interfaces after fresh prior-evidence disposition. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.4 expected-return assumptions

[Evidence](v10-ch16-expectation-assumptions-2026-11-28/README.md):73 supplemental predicates pass twice;12 existing methods pass each run. Three joint scenario laws, signed exposures, finite dependent compounding/sample-mean uncertainty and forecast-error units checked. Prior F145 failures/answers retained. No source change/new historical/workflow/answer/step totals. Next16.5 covariance matrices. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.5 covariance assumptions

[Evidence](v10-ch16-covariance-assumptions-2026-11-28/README.md):49 supplemental predicates pass twice;12 existing methods pass each run. Multi-asset rank bound, signed null directions, inconsistent pairwise sample assembly, complete-row selection and calendar association checked. Prior F146 and14.11 evidence retained separately. No source change/new historical/workflow/answer/step totals. Next16.6. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.6 variance assumptions

[Evidence](v10-ch16-variance-assumptions-2026-11-28/README.md):72 supplemental predicates pass twice;12 existing methods pass each run. Exact finite-state variance/contribution oracles across signed weights and three joint laws, temporal dependence scaling separated from one-period native risk. Prior numerical/answer evidence retained. No source change/new historical/workflow/answer/step totals. Next16.7. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.7 volatility and risk-budget assumptions

[Evidence](v10-ch16-volatility-assumptions-2026-11-28/README.md):127 supplemental predicates pass twice;12 existing methods pass each run. Signed risk budgets under covariance scaling, zero-volatility and independence gates, nonlinear finite payoff versus linear model separated. Prior F148 evidence retained. No source change/new historical/workflow/answer/step totals. Next16.8 diversification. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.8 diversification assumptions

[Evidence](v10-ch16-diversification-assumptions-2026-11-28/README.md):51 supplemental predicates pass twice;12 existing methods pass each run. Finite common-factor/independent residual laws, concentration and drift, FX caller identities separated from native risk methods. F149 original/transition failures and historical answers retained. No source change/new historical/workflow/answer/step totals. Next16.9. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.9 two-asset model assumptions

[Evidence](v10-ch16-two-asset-assumptions-2026-11-28/README.md):263 supplemental predicates pass twice;12 existing methods pass each run. Four finite factor laws,21-point actual frontiers, minimum-risk grid comparison, conditional dominance and target return reconstruction. Prior F150 evidence retained. No source change/new historical/workflow/answer/step totals. Next16.10. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.10 multi-asset model assumptions

[Evidence](v10-ch16-multi-asset-assumptions-2026-11-28/README.md):114 supplemental predicates pass twice;12 existing methods pass each run. Nonuniform finite scenario and covariance reconciliation, signed/cash exposures, all six aligned permutations and buy-and-hold/rebalanced NAV distinction checked. Prior F151 evidence retained. No source change/new historical/workflow/answer/step totals. Next16.11. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.11 correlation assumptions

[Evidence](v10-ch16-correlation-assumptions-2026-11-28/README.md):27 supplemental predicates pass twice;12 existing methods pass each run. Actual regime versus pooled correlations/covariance and risk, deterministic nonlinear dependence, paired outlier sensitivity checked. Prior F152 evidence retained. No source change/new historical/workflow/answer/step totals. Next16.12. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.12 efficient portfolio assumptions

[Evidence](v10-ch16-efficiency-assumptions-2026-11-28/README.md):281 supplemental predicates pass twice;12 existing methods pass each run. Independent rational Pareto scans, two covariance regimes/resolutions, target constraints and discrete-versus-continuous minimum checked. Prior F153 evidence retained. No source change/new historical/workflow/answer/step totals. Next16.15. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.15 portfolio engine assumptions

[Evidence](v10-ch16-engine-assumptions-2026-11-28/README.md):114 supplemental predicates pass twice;12 existing methods pass each run. Two-period drift/rebalance/cap ledger, six aligned historical covariance permutations and three stress scales checked; hypothetical costs supplemental. Prior F156 evidence retained. No source change/new historical/workflow/answer/step totals. Next16.16. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section16.16 applied model assumptions

[Evidence](v10-ch16-applied-assumptions-2026-11-28/README.md):initial observer field mismatch retained;54 corrected supplemental predicates pass twice;12 existing methods pass each run. Target-constrained variance, globally infeasible combined mandate and three drift/threshold cases checked. Prior F157/50 answer records retained. No source change/new historical/workflow/answer/step totals. Next17.6 constrained optimization after prior-evidence disposition. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section17.6 constrained optimization assumptions

[Evidence](v10-ch17-constrained-assumptions-2026-11-28/README.md):138 supplemental predicates pass twice;12 existing methods and exact SciPy snippet pass each run. Five finite KKT directional cases, actual analytic/grid comparisons and penalty-versus-hard-cap counterexample checked. Prior F163 evidence retained. No source change/new historical/workflow/answer/step totals. Next17.7. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section17.7 portfolio optimization assumptions

[Evidence](v10-ch17-portfolio-assumptions-2026-11-28/README.md):63 supplemental predicates pass twice;12 existing methods and exact SciPy snippet pass each run. Signed Sharpe ranking across three models/resolutions, zero-risk skip and both target slope directions checked. Prior F164 evidence retained. No source change/new historical/workflow/answer/step totals. Next17.8. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section17.8 integration assumptions

[Evidence](v10-ch17-integration-assumptions-2026-11-28/README.md):31 supplemental predicates pass twice;12 existing methods and exact SciPy snippet pass each run. Truncated versus conditional expectation, missed narrow payoff and selected CDF absolute/relative error recorded. F165 remains open; prior failure evidence retained. No source change/new historical/workflow/answer/step totals. Next21.11 statistical module/prior installed interface disposition. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — 21.11–13 prior disposition and 21.14 chart assumptions

[Evidence](v10-ch21-visualization-assumptions-2026-11-28/README.md):three earlier executable fence sets match prior V10 installed evidence;12 supplemental predicates pass twice,12 existing chart methods and exact PNG example execute per run in temporary minimal package. Chart basis/authenticity and UTC/ownership boundaries checked; no new visual or full-wheel acceptance. No source change/new historical/workflow/answer/step totals. Next21.18 then remaining V10 scope refresh. V10/Book1,F28/F32/F209/F165/F185 and broader acceptance open.


## V10 — Section21.18 transition assumptions and queue disposition

[Evidence](v10-ch21-transition-assumptions-2026-11-28/README.md):36 supplemental predicates pass twice;12 existing standalone methods pass each run. Finite longitudinal/cross-sectional, IID/shared mean uncertainty and conditional PV sensitivity distinguished. [Queue disposition](v10-queue-disposition-2026-11-28/README.md):330 source identities/current path sets and26 selected candidate evidence dispositions verified twice; static only, prior results not recounted. All selected marker candidates dispositioned, broader V10 remains open. No source change/new historical/workflow/answer/step totals. Next F185 negative-terminal simulation/loss-conversion integration. F28/F32/F209/F165/F185 and broader acceptance open.


## F185 — Explicit signed terminal loss-conversion interface

[Evidence](f185-signed-terminal-integration-2026-11-28/README.md):5 pass/7 missing-opt-in baseline probes retained;30 corrected supplemental predicates pass twice; both exact listings compile and24 existing methods pass each run. Explicit Boolean signed model-loss opt-in preserves all paths/default negative-terminal rejection; finite and actual128 seeded high-volatility paths, exact tail/frequency/mean oracles. Scoped F185 compatibility resolved; economic/model/provenance F32 and broader gates remain open. No new historical/workflow/answer/step totals. Next F165 CDF tail bounds, then F32/F209 remaining scope. V10/Book1,F28/F32/F209/F165 and broader acceptance open.


## F165 — Analytic quadrature and observed tail-error split

[Evidence](f165-tail-error-bound-2026-11-28/README.md):29 supplemental predicates pass twice;12 existing methods pass each run. Analytic Simpson truncation bound for ideal normal density distinguished from observed float error at12 grids, separate specialized tail comparison and omitted mass. Actual relative-tail error certification remains OPEN. No source change/new historical/workflow/answer/step totals. Next F32 shared-input representation/context/provenance scope. V10/Book1,F28/F32/F209/F165 and broader acceptance open.


## F32 — Decimal caller-context isolation

[Evidence](f32-decimal-context-2026-11-28/README.md):1/5 initial,1/6 expanded baseline retained;7 corrected predicates pass twice. Local explicit28-digit half-even policy isolates ambient precision/traps/flags and prevents premature target attainment; prior34-case/256-predicate regression passes against new exact source. Context sub-scope resolved, F32 parsing/currency/provenance/magnitude/resource/integration remains OPEN. No new historical/workflow/answer/step totals. Next F32 external parsing/context adapter boundary, then F209. V10/Book1,F28/F32/F209/F165 and broader acceptance open.

## F32 — Bounded external-input fixture adapter

[Evidence](f32-external-input-2026-11-29/README.md):37 supplemental checks pass twice; seven exact-source fixture scenario rows,21 rejected variants,nine missing fields. Explicit bounded text/units/date/source-label policy composes with unchanged 2.12 source; no claim of authenticated provenance, FX or actual external integration. F32 remains open beyond the fixture boundary. No new historical/workflow/answer/step totals. Next F209 upstream order/resource boundary. F28/F165/V10 and broader acceptance remain open.

## F209 — Explicit period-index and bounded materialization fixture

[Evidence](f209-indexed-input-2026-11-29/README.md):initial runner fence-index failure retained;34 corrected supplemental cases pass twice, including six order permutations at three rates against independent rational NPV and bounded limit+1 consumption, malformed/gapped labels and propagation checks. Exact 20.8 source unchanged. F209 remains open for actual upstream period provenance, blocking/resource policies and production integration; no new historical/workflow/answer/step totals. Next review remaining F32/F209 native resource/provenance and V10 model-boundary tracker; F28/F165 and broader acceptance remain open.

## F32 — Native teaching resource envelope

[Evidence](f32-native-resource-2026-11-29/README.md):4 pass/9 baseline failures retained;13 corrected predicates pass twice; explicit Decimal coefficient/exponent bounds and list/tuple scenario count guard, bounded finite-rate rejection diagnostic. Prior34-case/256-predicate regression and37 external adapter checks pass. F32 broader provenance/FX/resource governance remains open. No new historical/workflow/answer/step totals. Next F209 native bounded collection contract and V10 model boundary; F28/F165 and external acceptance remain open.

## F209 — Native bounded cash-flow materialization

[Evidence](f209-native-resource-2026-11-29/README.md):7 pass/2 baseline failures retained;9 corrected predicates pass twice. Native count bound1000, at most1001 items consumed; added source test, retained45 source predicates,one supplemental predicate,five command passes and34 prior adapter cases; three design observations remain open. Upstream order/provenance/blocking and broader resource governance remain open. No new historical/workflow/answer totals. Next V10 model boundary; F28/F32/F165 and broader acceptance open.

## V10 — Exact rare-loss empirical tail sampling law

[Evidence](v10-empirical-tail-sampling-2026-11-29/README.md):1692 supplemental predicates pass twice against exact Section18.12 for all possible counts under a hypothetical IID two-atom law, four sample sizes and three confidence levels; independent exact binomial sampling distributions quantify selected empirical VaR/ES uncertainty, not general coverage or calibration. No source change/new historical/workflow/answer/step totals. Next model assumption gaps including dependent-draw tail uncertainty. F28/F32/F209/F165 and broader acceptance remain open.

## V10 — Dependent-draw empirical tail uncertainty

[Evidence](v10-dependent-tail-sampling-2026-11-29/README.md):2196 supplemental predicates pass twice; exact Section18.12 with independently enumerated block-shock sampling law, two nominal counts, five block sizes and three confidence levels; identical marginals do not imply identical empirical tail uncertainty. No source changes/new historical/workflow/answer/step totals. Next V10 model uncertainty/integration scope. F28/F32/F209/F165 and broader acceptance remain open.

## V10 — Mixture model versus average conditional tail risk

[Evidence](v10-model-mixture-tail-2026-11-29/README.md):799 supplemental predicates pass twice; actual Section18.12 tail functionals against exact conditional/mixture atom laws, independent versus shared regime choice and total variance. No calibration or general confidence claim; no source changes/new historical/workflow/answer/step totals. Next V10 remaining integration/model assumptions. F28/F32/F209/F165 and broader acceptance remain open.

## V10/F32 — Empirical risk observation collection contract

[Evidence](v10-risk-collection-contract-2026-11-29/README.md):5 pass/20 baseline failures retained;25 corrected predicates pass twice, four risk APIs share count/shape guard and late exception propagation;13 source methods pass (one added, separate), prior1692/2196/799 sampling checks pass. Broader F32/F209 provenance/resource and V10 model input integration remain open; F28/F165 and external acceptance retained. Next risk-estimator resource/model integration semantics.

## V10/F32 — Project observation and simulation count compatibility

[Evidence](v10-project-collection-contract-2026-11-29/README.md):5 pass/31 baseline failures retained;36 corrected predicates pass twice. Section18.14 shares18.12 native count/shape policy;13 source methods pass (one added separately),2520 prior integration predicates pass against current sources. Broader model/provenance/resource governance remains open. Next21.12 reporting resource/statistical assumptions. F28/F32/F209/F165 and broader acceptance retained.

## V10/F32 — Section21.12 positive-probability terminal support

[Evidence](v10-toolkit-terminal-support-2026-11-29/README.md):5 pass/4 baseline policy failures retained;9 corrected predicates pass twice. Exact represented-float terminal arithmetic, prevalidation of positive-probability support, zero-probability endpoints preserved;13 source methods pass (one added separately), answers33–35 clarified. Prior355 installed predicates historical; new installed integration pending. No new workflow/answer/step totals. Next installed integration and statistical/resource assumptions. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Installed toolkit terminal-support integration

[Evidence](v10-toolkit-installed-support-2026-11-29/README.md):11 offline packaging commands pass,123 source-defined methods in each editable/clean wheel suite (246 invocations; one added method separately), exact wheel source-member bytes verified,12 installed predicates pass including seed42 count-derived mean/variance. Prior aggregate installed predicate counts remain historical. Next V10 statistical/reportability and shared-input integration. F28/F32/F209/F165 and broader acceptance remain open.

## V10/F32 — Section21.11 mean and variance reportability

[Evidence](v10-toolkit-statistical-reportability-2026-11-29/README.md):3 pass/5 baseline failures retained;8 corrected predicates pass twice. Exact represented-input centered moments and nonzero-to-zero guards; SD derived from reported variance.26 exact-source statistics/simulation methods pass; one new method separately counted. Prior installed suite historical after source change; next fresh installed integration. F28/F32/F209/F165 and broader acceptance remain open.

## V10/F32 — Installed exact mean/variance integration

[Evidence](v10-toolkit-installed-statistics-2026-11-29/README.md):11 offline commands pass,124 methods in each editable/clean wheel suite (248 invocations),24 installed predicates pass; exact wheel source-member bytes verified. No new historical/workflow/answer totals. Next V10 shared-input integration/statistical assumptions; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Section21.10 portfolio return reportability and budget gate

[Evidence](v10-toolkit-portfolio-reportability-2026-11-29/README.md):3 pass/4 baseline failures retained,7 corrected predicates pass twice. Exact represented-input budget gate and weighted return, final reportability guard; one new source method separately. Next fresh installed integration; broader F32 alignment/provenance/model, F28/F209/F165/V10 and external acceptance open.

## V10/F32 — Installed portfolio return/budget integration

[Evidence](v10-toolkit-installed-portfolio-2026-11-29/README.md):11 offline commands pass;125 methods in each editable/clean wheel suite (250 invocations);30 installed predicates pass, exact source-member bytes verified. No new historical/workflow/answer totals. Next shared-input cash-flow valuation/reportability. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Section21.6 cash-flow valuation reportability

[Evidence](v10-toolkit-npv-reportability-2026-11-29/README.md):3 pass/5 baseline failures retained;8 corrected predicates pass twice. Exact represented-input backward recurrence, final guard and1001-entry boundary; sibling PV comparison tolerance clarified, one added source method separately. Next fresh installed integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Installed cash-flow valuation integration

[Evidence](v10-toolkit-installed-npv-2026-11-29/README.md):11 offline commands pass,126 methods in each editable/clean wheel suite (252 invocations),35 installed predicates pass; wheel source bytes verified. No new historical/workflow/answer totals. Next shared-input time-value/reportability. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Section21.5 time-value reportability

[Evidence](v10-toolkit-tvm-reportability-2026-11-29/README.md):4 pass/7 baseline failures retained;11 corrected predicates pass twice. Exact represented-input power/product, tiny-rate accumulation and final reportability guard; one added source method separately. Prior installed evidence historical; next fresh installed integration. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Installed time-value integration

[Evidence](v10-toolkit-installed-tvm-2026-11-29/README.md):11 offline commands pass;127 methods each editable/clean wheel suite (254 invocations),42 installed predicates pass; exact wheel source bytes verified. No new historical/workflow/answer totals. Next shared-input loan/bond valuation/reportability. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Section21.7/21.8 loan and bond reportability

[Evidence](v10-toolkit-fixed-income-reportability-2026-11-29/README.md):9 pass/4 baseline failures retained;13 corrected predicates pass twice. Exact represented-input annuity and bond price formulas, final guards; two ordinary loan rounding-policy differences and two substantive bond range cases. Two source methods added separately; no new historical/workflow/answer totals. Next fresh installed integration; F28/F32/F209/F165 and broader acceptance remain open.

## V10/F32 — Installed loan/bond reportability integration

[Evidence](v10-toolkit-installed-fixed-income-2026-11-29/README.md):11 offline commands pass,129 methods each editable/clean wheel suite (258 invocations),51 installed predicates pass; exact wheel member source bytes verified. No new historical/workflow/answer totals. Next return/linked performance reportability and shared-input integration. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Section21.9 price and linked-return reportability

[Evidence](v10-toolkit-returns-reportability-2026-11-29/README.md):3 pass/9 baseline failures retained;12 corrected predicates pass twice. Exact represented-input price/linked-return arithmetic, true total loss versus unreportable positive wealth, nonzero-to-zero and overflow guards. One added source method separately. Next fresh installed integration; F28/F32/F209/F165 and broader acceptance remain open.

## V10/F32 — Installed price and linked-return integration

[Evidence](v10-toolkit-installed-returns-2026-11-29/README.md):11 offline commands pass,130 methods each editable/clean wheel suite (260 invocations),61 installed predicates pass, exact wheel source bytes verified. No new historical/workflow/answer totals. Next shared-input validation reconciliation/resource compatibility. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Supplemental labeled price-to-portfolio fixture

[Evidence](v10-labeled-price-portfolio-integration-2026-11-29/README.md):47 initial passes, expanded fixture schema failure retained,50 corrected predicates pass twice. Exact21.9/21.10/21.13 source with bounded supplemental named/temporal/currency/basis/source fixture policy;36 order pairs and rational staged expectation. Real feed/weights/adjustment/provenance remain open; no native source change/new historical/workflow/answer totals. Next multi-period point-in-time linking and resource scope. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Multi-period point-in-time weight and return fixture

[Evidence](v10-multiperiod-weight-linking-2026-11-29/README.md):initial aliased-fixture failure retained;24 corrected predicates pass twice,16 independent order quadruples and eight temporal/flow/label guards; exact native source and staged rational return/link oracle. Supplemental caller policy only; real weight/price provenance, costs, rebalancing and model assumptions remain open. Next shared-input provenance/resource and empirical risk reporting reconciliation. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Empirical project mean/SD/SE reportability

[Evidence](v10-risk-report-moments-2026-11-29/README.md):3 pass/4 baseline failures retained;7 corrected predicates pass twice. Exact represented-input moments, separately evaluated SD/SE and nonzero-to-zero guards;14 native methods pass (one added separately),2520 integration predicates pass. No all-root rounding, model independence or provenance guarantee. Next resource/precision/shared model-report reconciliation. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Streaming demonstration count compatibility

[Evidence](v10-streaming-count-contract-2026-11-29/README.md):4 pass/3 baseline failures retained;7 corrected predicates pass twice. Native stream/batch/accumulator count bound100000, before-RNG and atomic update guards. Prior1465 streaming and2520 project predicates pass;13 native stream methods executed (one added separately). Existing Welford precision/resource/model limitations remain open. Next streaming precision/common report conventions. F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Streaming report precision

[Evidence](v10-streaming-report-precision-2026-11-29/README.md): 1/4 baseline pass, 3 discrepancies; corrected 4/4 twice. Separate variance and SE reportability on represented M2; native 13 methods, 1465 order and 2520 integration predicates pass. Welford accumulated precision not certified. Next accumulated precision/shared report reconciliation; F28/F32/F209/F165 and broader acceptance remain open.

## V10/F32 — Streaming accumulation and common report crosswalk

[Evidence](v10-streaming-accumulation-2026-11-29/README.md): 15 selected count/seed fixtures pass exact source stream/batch and project comparisons twice; 4 adversarial precision exposures retained as explicit Welford limitations. Manuscript clarifies numerical limitations, different project policy and prior native runtime. Source code unchanged. Next shared report/model conventions and F32 integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Toolkit statistics and project report crosswalk

[Evidence](v10-statistics-project-crosswalk-2026-11-29/README.md): initial supplemental negative-terminal fixture error retained; 360 ordered payoff fixtures and 3 contract distinctions pass twice. 36 last-bit SD differences follow documented rounding policies; variance reportability and collection caps differ. Manuscript clarified; source unchanged. Next remaining F32 context/provenance/shared report boundaries; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Streaming standard-error context isolation

[Evidence](v10-streaming-context-2026-11-29/README.md): 3/6 baseline pass, 3 caller-context failures retained; 6/6 corrected twice. Explicit local Decimal policy with caller context preserved; 13 native methods, 1465 order and 2520 integration predicates pass. Welford limitations unchanged. Next additional context/provenance/shared report boundaries; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Statistical project context isolation

[Evidence](v10-statistical-project-context-2026-11-29/README.md): 2/5 baseline pass, 3 caller-context failures; 5/5 corrected twice, 12 native methods pass. Explicit 80-digit root and CI contexts preserve caller state. Next remaining statistical context contracts and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Confidence interval context isolation

[Evidence](v10-confidence-context-2026-11-29/README.md): 2/5 baseline pass, 3 caller-context failures; 5/5 corrected twice,12 native methods pass. Explicit context for SE, mean intervals and Wilson reports; caller state retained. Next statistical context/shared integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Sampling and hypothesis test context isolation

[Evidence](v10-sampling-test-context-2026-11-29/README.md): 5/10 baseline pass, five caller-context failures; 10/10 corrected twice,24 native methods pass. Explicit root context for SE/FPC and t statistic, caller state preserved. Next remaining statistical context and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Descriptive, shape and correlation context isolation

[Evidence](v10-descriptive-correlation-context-2026-11-29/README.md):12/20 baseline pass,8 inherited trap failures;20/20 corrected twice,48 native methods pass. Explicit context preserves calculation precision and caller state. Next regression/rolling and shared-input context review; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Regression, return and rolling context isolation

[Evidence](v10-regression-return-rolling-context-2026-11-29/README.md):7/15 baseline pass,8 caller-context failures;15/15 corrected twice,36 native methods pass. Explicit 80-digit root/log/geometric contexts preserve caller state. Next Chapter13/14 context and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Probability moment context isolation

[Evidence](v10-probability-context-2026-11-29/README.md):5/10 baseline pass,5 caller-context failures;10/10 corrected twice,24 native methods pass. Explicit local 50-digit context and caller preservation. Next Chapter13 context and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Investment performance context isolation

[Evidence](v10-performance-context-2026-11-29/README.md):initial supplemental fence-selection error retained;8/20 baseline pass,12 caller-context failures;20/20 corrected twice,48 native methods pass. Explicit local root/power context and caller preservation. Next Chapter5 context and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Portfolio moment and diversification context isolation

[Evidence](v10-portfolio-context-2026-11-29/README.md):10/20 baseline pass,10 context/threshold failures;20/20 corrected twice,48 native methods pass. Explicit contexts and exact correlation threshold, caller preserved. Next remaining Chapter16/18 context and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Simulation root and exponential context isolation

[Evidence](v10-simulation-context-2026-11-29/README.md):9/15 baseline pass,6 inherited trap failures;15/15 corrected twice,30 native methods pass. Explicit contexts preserve input-dependent precision and caller state. Next remaining Chapter16/18/11 numerical contracts and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Loan interest, balloon and balance context isolation

[Evidence](v10-loan-context-2026-11-29/README.md):12/24 baseline pass,12 caller-trap failures;24/24 corrected twice,48 native methods pass. Explicit 750-digit context retains cancellation guard and caller state. Next remaining Chapter16/18/17 numerical contexts and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Portfolio volatility and multi-asset sibling context isolation

[Evidence](v10-portfolio-sibling-context-2026-11-29/README.md):10/20 baseline pass,10 caller-context failures;20/20 corrected twice,48 native methods pass. Explicit context and caller state retained. Next Chapter16 efficient portfolio/project context and remaining shared-input contracts; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Efficient portfolio/project/assessment context isolation

[Evidence](v10-portfolio-project-context-2026-11-29/README.md):9/15 baseline pass,6 caller-trap failures;15/15 corrected twice,36 native methods pass. Explicit context and caller preserved. Next remaining Chapter18 numerical contexts and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Simulation estimation and convergence context isolation

[Evidence](v10-simulation-estimation-context-2026-11-29/README.md):12/20 baseline pass,8 caller-trap failures;20/20 corrected twice,44 native methods pass. Explicit context and caller preserved. Next18.10/18.11 and remaining Chapter17/shared integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Simulation confidence and portfolio context isolation

[Evidence](v10-simulation-confidence-context-2026-11-29/README.md):6/15 baseline pass,9 trap/ambient Wilson failures;15/15 corrected twice,24 native methods pass. Explicit contexts and rational Wilson complement preserve caller state. Next Chapter17 and remaining shared-input numerical contracts; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Algebra, dated yield and optimization context isolation

[Evidence](v10-method-yield-portfolio-context-2026-11-29/README.md):9/15 baseline pass,6 caller-trap failures;15/15 corrected twice,36 native methods pass. Explicit context; caller preserved. Next Chapter17 integration/interpolation and shared-input contracts; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Integration, interpolation and curve context isolation

[Evidence](v10-integration-interpolation-context-2026-11-29/README.md):9/15 baseline pass,6 caller-trap failures;15/15 corrected twice,36 native methods pass. Explicit contexts and caller preserved. Next17.11/17.12 and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Stability and convergence context isolation

[Evidence](v10-stability-convergence-context-2026-11-29/README.md):6/10 baseline pass,4 caller-trap failures;10/10 corrected twice,20 native methods pass. Explicit contexts and caller preservation. Next remaining Chapter10/15/19/21 numerical contexts and shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Remaining descriptive/applied statistics context isolation

[Evidence](v10-remaining-statistics-context-2026-11-29/README.md):5/10 baseline pass,5 context failures;10/10 corrected twice,24 native methods pass. Explicit context and caller preserved. Next shared-input and process DefaultContext contracts; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Research/package inflow DefaultContext isolation

[Evidence](v10-inflow-default-context-2026-11-29/README.md):6/10 initial,4/10 expanded baseline pass;6 template failures;10/10 corrected twice,9 research and7 source-package methods pass (installed metadata excluded). Explicit context and caller/template preservation. Next broader DefaultContext/shared-input integration; F28/F32/F209/F165 and broader acceptance open.

## V10/F32 — Data-return context isolation

[Evidence](v10-data-return-default-context-2026-11-29/README.md): Chapters 19.02/03/06/14 exact listings: 4/16 baseline, 12 failures under mutated Decimal DefaultContext; 16/16 corrected twice and 44 native tests per run. Next remaining partial contexts and shared-input integration; F28/F32/F209/F165 and external acceptance remain open.

## V10/F32 — Data-return context follow-up

[Evidence](v10-data-return-context-followup-2026-11-29/README.md): 5/20 baseline, 20/20 corrected twice, 54 native methods per run across five additional Chapter 19 listings. Next 19.10 currency normalization and Chapter 20 partial contexts, then shared-input integration. F28/F32/F209/F165 remain open.

## V10/F32 — Normalization and test-listing context isolation

[Evidence](v10-normalization-context-2026-11-30/README.md): 4/16 baseline, 16/16 corrected twice, 50 native methods per run across 19.10/20.02/20.06/20.11. Next remaining partial contexts and shared-input integration. F28/F32/F209/F165 remain open.

## V10/F32 — Missing-value classification template isolation

[Evidence](v10-missing-value-template-2026-11-30/README.md): 9/12 baseline, 12/12 corrected twice, 12 native methods. Next audit partial test-oracle contexts and shared-input integration. F28/F32/F209/F165 remain open.

## V10/F32 — Borrowing-cost solver context isolation

[Evidence](v10-loan-context-2026-11-30/README.md): 4/8 baseline, 8/8 twice corrected; 24 native methods per run. Next remaining Chapter12/13 partial contexts and shared-input integration. F28/F32/F209/F165 open.

## V10/F32 — Bond pricing and yield context isolation

[Evidence](v10-bond-context-2026-12-01/README.md): expanded 9/20 baseline, 20/20 corrected twice, 60 native methods per run. Next 12.16/17 and Chapter13 partial contexts, then shared-input integration. F28/F32/F209/F165 open.

## V11/F32 — Remaining bond and return decimal contexts

[Evidence](v11-context-2026-12-01/README.md): 11/28 expanded baseline, 28/28 corrected twice; 84 native methods each run. Seven sections 12.16/17 and 13.03/04/05/06/08. Next shared-input integration; F28/F32/F209/F165 open.

## F32 — Shared scenario, TVM and cash-flow fixture integration

[Evidence](f32-shared-tvm-integration-2026-12-01/README.md): 88 supplemental predicates twice, 32 existing native methods per run; exact Sections 2.12/9.06/10.04/10.10 with declared fixture substitutions and explicit bounded float bridge. Source unchanged; no native adapter or external acceptance claimed. Next loan/bond convention and unit integration; F28/F32/F209/F165 remain open.

## F32 — Shared loan and bond rate conventions

[Evidence](f32-loan-bond-integration-2026-12-01/README.md): 456 supplemental predicates twice, 36 native methods per run. Exact 11.02/11.05/12.06, rational payment, amortization, PV and nominal/effective convention bridges. Source unchanged. Next fee/payment-timing and date/metadata integration; F28/F32/F209/F165 open.

## F32 — Prepaid and maturity fee timing

[Evidence](f32-prepaid-fee-timing/README.md): 12 supplemental predicates twice; native method results in logs. Next dated payment metadata. F28/F32/F209/F165 open.

## F32 — Dated payment metadata bridge

[Evidence](f32-dated-payment-metadata-2026-12-02/README.md): exact Sections 7.09/10.10; 12 supplemental predicates twice and 20 native tests per run. Explicit-offset timestamps normalize to UTC; only exact 365-day multiples enter the selected integer-year valuation. No native adapter or general day-count convention claimed. Next currency/unit metadata integration; F28/F32/F209/F165 remain open.

## F32 — Currency and unit metadata bridge

[Evidence](f32-currency-unit-metadata-2026-12-02/README.md): exact Sections 7.01/10.10; 12 supplemental predicates twice and 20 native tests per run. Independently derived 4.5% return maps a declared USD 1000 opening balance to 1045 terminal currency and zero NPV; mismatched currency/unit metadata rejects. No FX or native shared schema claimed. Next transaction/portfolio identity metadata; F28/F32/F209/F165 remain open.

## F32 — Transaction and portfolio identity bridge

[Evidence](f32-transaction-identity-2026-12-02/README.md): exact Sections 7.01/10.10; 14 supplemental predicates twice and 20 native tests per run. Six unique PORT-1/USD transactions preserve three asset identities and reconcile -1000/1045 to zero NPV at 4.5%. No native ledger claimed. Next scenario lineage/version metadata; F28/F32/F209/F165 remain open.

## F32 — Scenario lineage and version metadata bridge

[Evidence](f32-scenario-lineage-2026-12-02/README.md): exact Sections 7.01/10.10; 15 supplemental predicates twice and 20 native tests per run. Scenario identity/version/full revision and canonical input fingerprint preserve order-independent flows and zero-NPV reconciliation. No native version store claimed. Next evidence/status separation; F28/F32/F209/F165 remain open.

## F32 — Evidence and status separation bridge

[Evidence](f32-evidence-status-2026-12-02/README.md): exact Sections 7.01/10.10; 15 supplemental predicates twice and 20 native tests per run. Scoped execution evidence retains independent review, platform validation, release acceptance and canonical approval as distinct pending fields. Next command/environment metadata; F28/F32/F209/F165 remain open.

## F32 — Command and environment evidence metadata

[Evidence](f32-command-environment-2026-12-02/README.md): exact Sections 7.01/10.10; 16 supplemental predicates twice and 20 native tests per run. Receipt records command, Python/platform/dependency versions, full revision, source hashes and unchanged selected paths while keeping acceptance pending. Next failure/rerun linkage; F28/F32/F209/F165 remain open.

## F32 — Initial-failure and corrected-rerun linkage

[Evidence](f32-rerun-linkage-2026-12-02/README.md): retained baseline 13/15 plus 20 native tests; corrected 15/15 twice plus 20 native tests per run. Stable run IDs, correction link and disposition preserve the unchanged source result and pending acceptance. Next artifact-manifest linkage; F28/F32/F209/F165 remain open.

## F32 — Evidence artifact-manifest linkage

[Evidence](f32-artifact-manifest-2026-12-02/README.md): retained 13/15 baseline and corrected 15/15 twice, each with 20 native tests; manifest verification 10/10 twice. Four role-labeled artifacts have byte sizes/SHA-256 hashes and stable correction linkage. Next evidence path/role schema; F28/F32/F209/F165 remain open.

## F32 — Shared evidence path and role schema

[Evidence](f32-evidence-path-role-schema-2026-12-02/README.md): pre-schema manifest 7/14; corrected repository-relative path/role contract 14/14 twice, with referenced bytes, sizes and SHA-256 digests verified. Exact Sections 7.01/10.10 also pass 15 supplemental predicates and 20 native tests twice. Next second-producer integration and cross-batch discovery; F28/F32/F209/F165 remain open.

## F32 — Multi-producer evidence discovery

[Evidence](f32-evidence-discovery-2026-12-02/README.md): one-producer baseline 13/15; corrected discovery index 15/15 twice across two manifests and eight role-labeled artifacts. The second producer reruns seven exact-source sections with 28/28 context cases and 84 native tests twice. Next append-only update/conflict behavior and duplicate-revision rejection; F28/F32/F209/F165 remain open.

## F32 — Append-only evidence-index conflicts

[Evidence](f32-evidence-index-conflicts-2026-12-02/README.md): permissive updater 9/12; corrected append-only contract 12/12 twice. Exact duplicates are idempotent, while producer-ID conflicts and duplicate source revisions reject without mutating the index. Third-producer exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next atomic write and stale-base detection; F28/F32/F209/F165 remain open.

## F32 — Atomic evidence-index write and stale-base detection

[Evidence](f32-evidence-index-atomic-write-2026-12-03/README.md): direct writer 10/12, exposing stale-base acceptance and interrupted-write corruption; corrected expected-digest/temp-file/atomic-replace contract 12/12 twice. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next multi-writer lock ownership and crash recovery; F28/F32/F209/F165 remain open.

## F32 — Multi-writer index lock ownership and crash recovery

[Evidence](f32-evidence-index-locking-2026-12-03/README.md): metadata-only lock 10/12, exposing concurrent entry and mutation; corrected candidate-Linux advisory lock 12/12 twice. A live contender times out without mutation and a crashed holder's kernel lock is recoverable. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next fencing metadata and abandoned-temp recovery; F28/F32/F209/F165 remain open.

## F32 — Evidence-index fencing metadata and abandoned-temp recovery

[Evidence](f32-evidence-index-fencing-2026-12-03/README.md): retained advisory wrapper 9/15, exposing missing fencing/schema metadata, retained abandoned temp bytes and stale-failure `held` metadata; corrected wrapper 15/15 twice. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next tamper-evident metadata and bounded recovery audit history; F28/F32/F209/F165 remain open.

## F32 — Tamper-evident lock metadata and bounded recovery audit

[Evidence](f32-evidence-index-integrity-2026-12-03/README.md): retained fenced wrapper 11/18, exposing absent metadata seal/audit history and accepting altered ownership metadata; corrected wrapper 18/18 twice. Four retained hash-chained events include stale failure and a truncation anchor. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next keyed/signature ownership or external append-only audit policy; F28/F32/F209/F165 remain open.

## F32 — Keyed ownership authentication and bounded audit

[Evidence](f32-evidence-index-authentication-2026-12-03/README.md): retained unkeyed wrapper 9/18, exposing absent owner-key authentication; corrected HMAC-SHA256 wrapper 18/18 twice. Wrong keys, mismatched key IDs and altered ownership reject before index mutation; no key bytes enter artifacts. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next key-rotation/revocation semantics or external audit sink; F28/F32/F209/F165 remain open.

## F32 — Evidence-index key rotation and revocation semantics

[Evidence](f32-evidence-index-key-rotation-2026-12-03/README.md): retained single-key wrapper 7/16; corrected keyring wrapper 16/16 twice. Rotation preserves index bytes, advances fencing and authenticates a mixed-key audit; revoked active/current keys and unknown historical keys reject before mutation. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next rotation authorization/compromise recovery or external audit sink; F28/F32/F209/F165 remain open.

## F32 — Rotation authorization and compromise recovery

[Evidence](f32-evidence-index-rotation-authorization-2026-12-03/README.md): retained rotation wrapper 8/16; corrected authorization wrapper 16/16 twice. Normal rotation requires old/new key signatures; revoked-current recovery requires new-key plus distinct recovery-authority signatures. Missing/one-sided records reject before mutation. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next authorization replay/expiry controls or external audit sink; F28/F32/F209/F165 remain open.

## F32 — Authorization replay and validity controls

[Evidence](f32-evidence-index-authorization-validity-2026-12-03/README.md): retained authorization wrapper 6/13; corrected validity/replay wrapper 13/13 twice. Signed issue/expiry bounds reject future, expired, overlong and altered authorizations; previously audited authorization IDs reject before index mutation after a separately authorized reverse rotation. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next external append-only anchoring or cross-host identity policy; F28/F32/F209/F165 remain open.

## F32 — External audit-head anchor boundary

[Evidence](f32-evidence-index-external-audit-anchor-2026-12-03/README.md): retained replay/validity wrapper 5/13; corrected independently keyed anchor wrapper 13/13 twice. Sequential checkpoints bind an explicit index identity and local audit head; rolled-back audit bytes, altered anchor data and wrong anchor keys reject before index mutation. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. The sink is a local test boundary, not a deployed service. Next remote receipt/idempotency or multi-writer publication; F28/F32/F209/F165 remain open.

## F32 — Remote receipt and idempotency boundary

[Evidence](f32-evidence-index-remote-receipt-2026-12-03/README.md): retained anchor wrapper 3/14; corrected authenticated receipt wrapper 14/14 twice. Receipts bind the exact checkpoint digest and idempotency key; exact retries do not duplicate, while conflicting reuse, altered receipts and publication failure reject explicitly. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. The remote sink is a test double and failed publication leaves a local checkpoint for later reconciliation. Next durable outbox/retry or multi-writer ordering; F28/F32/F209/F165 remain open.

## F32 — Durable receipt outbox and retry reconciliation

[Evidence](f32-evidence-index-receipt-outbox-2026-12-03/README.md): retained receipt wrapper 3/14; corrected authenticated outbox/reconciler 14/14 twice. Remote failure retains a pending checkpoint, idempotency key and attempt count; later reconciliation verifies and records one accepted receipt, while accepted retries remain idempotent and altered outbox bytes reject. Exact Sections 7.01/10.10 pass 15 supplemental predicates and 20 native tests twice. Next multi-writer claiming/order or bounded dead-letter policy; F28/F32/F209/F165 remain open.

F32: five reconciliation calls to an offline fixture now make three publication attempts and retain one authenticated dead-letter record; formerly five attempts remained pending. Single writer only; next explicit operator redrive. F28/F32/F165/F209 open. [Evidence](receipt-retry-limit/README.md)

F32 [redrive check](receipt-redrive/review.py) at base 0efc2d0: single-writer supplemental fixture retains three failed attempts, rejects duplicate pending redrive, returns to dead-letter on fourth failure. Next concurrent claiming. Existing gaps remain.

F32 [concurrent claim](receipt-claim/review.py), base 8221aaf: two overlapping offline deliveries previously lost an attempt. POSIX advisory locking now preserves both attempts; supplemental local process fixture only. Next: crash after sink acceptance before local journal replacement. F28/F32/F165/F209 open.

F32 [crash/replay evidence](receipt-crash/review.py), base f69e000: local POSIX child terminated after sink acceptance before journal replacement. Replay preserved one receipt across two sink calls. One attempt was journaled; actual delivery count is not durable. Next: distinguish in-flight attempts at this boundary. Supplemental fixture, not power-loss/network evidence; F28/F32/F165/F209 remain open.

F32 [interrupted delivery intent](receipt-intent/review.py), base eac1df1246299fee2900069016d52d440c0e3cd9: the sealed journal now distinguishes a fresh pending record from an interrupted reservation. Replay retained one receipt, two reservations, one committed outcome. Reservations do not prove network calls. POSIX process fixture only; F28/F32/F165/F209 remain open. Next: bound repeated interrupted reservations without silently declaring acceptance.

F32 [repeated interruption budget](receipt-interruption-budget/review.py), parent published 61900ed0961c5887641266dc59eeba923020a9d0: three interrupted reservations now dead-letter without a fourth automatic delivery; explicit redrive permits one additional reservation. Zero committed outcomes, no invented receipt. Local process exits only. Next: recovery when the sink already holds an accepted receipt at budget exhaustion. Existing findings unchanged.

F32 [exhausted receipt recovery](receipt-exhausted-recovery/review.py), base 85feb9b9ee3a74373326f0374e7e0f2f41cf3a75: three POSIX child exits after fixture acceptance exhausted the reservation budget. Applying the authenticated receipt twice recovered acceptance without a fourth delivery or an invented completed attempt. Unverified receipts left journal bytes unchanged. Next: competing redrive and recovery claims. F28/F32/F165/F209 remain open; local fixture only.

F32 [redrive/recovery contention](receipt-competing-claims/review.py), base 4e9638463061762e053e0203a08caffe42f01d27: both lock acquisition orders tested twice with a seeded authenticated exhausted record. First claimant commits; second rejects; reservation and outcome counts unchanged. No fix needed for these local POSIX cases. Next: verify contention on distinct identities preserves both updates. F28/F32/F165/F209 remain open.

F32 [distinct concurrent claims](receipt-distinct-claims/review.py), base 048dd1e421ce4804ed01dc84c4f0337105f6989b: two local POSIX processes recovering one exhausted identity and authorizing retry on another retained both authenticated updates in either lock order, twice. No delivery or counter change. Next: verify reconciliation progress for healthy identities behind an unavailable sink identity. F28/F32/F165/F209 remain open.

F32 [mixed delivery results](receipt-mixed-delivery/review.py), base 0a516d61d691c1ec15c5c54c7fe0edd374bb00cf: offline first record previously blocked a healthy second record. Per-record outcomes now persist before reporting the first failure after the pass. Healthy receipt accepted once, offline record dead-lettered after three failures. Local fixture only. Next: distinguish per-identity outcomes for callers when several deliveries fail. F28/F32/F165/F209 open.

F32 [failed-pass outcomes](receipt-pass-outcomes/review.py), base 514be228bc703a28beb69d0265a5fe63d9c2310c: batch errors now expose journal states by processed identity. Offline and invalid receipts remain pending then dead-letter; healthy accepted once and omitted from later pass outcomes. Local fixture only; next distinguish transport failure from invalid receipt in the per-identity diagnostics. F28/F32/F165/F209 open.

F32 [per-identity failure stages](receipt-failure-stage/review.py), base 5213af1513803f239073043bfa159e1013604ae6: failed-pass errors distinguish exceptions during publication from returned receipts failing verification; only failed identities carry stage labels. Three-pass local fixture repeated, healthy delivery not duplicated. Next: restart and inspect failure-stage history from the durable journal. F28/F32/F165/F209 remain open.

F32 [restart history](receipt-restart-history/review.py), base b8afa9bc5656e2909660f27abfde254e29e7d347: each failed reservation now journals its stage before releasing the lock. Two different failures and later acceptance in three fresh interpreters retained both ordered records; no exception text persisted. Local filesystem only. Next: verify legacy journals lacking history during redrive, without backfilling unobserved causes. F28/F32/F165/F209 remain open.

F32 [legacy redrive](receipt-legacy-history/review.py), current source bec334a592ad6dfc73a85df4a9bf6356c8cd3041: actual pre-history writer at 5213af1513803f239073043bfa159e1013604ae6 generated a sealed three-attempt dead letter. Current code recorded only the observed verification failure at reservation four and preserved it through acceptance at five. Two local runs passed; no code change. Next: reconcile receipt QA evidence with the original F32 shared-input integration contract and identify remaining source-level obligations. F28/F32/F165/F209 open.

F32 [serialized scenario boundary](f32-json-scenario/README.md), base bec334a592ad6dfc73a85df4a9bf6356c8cd3041: receipt integrity does not resolve duplicate amounts or currency labels before dictionary conversion. A supplemental bounded JSON reader rejects three ambiguous documents and passes the valid fixture to the Section 2.12 listing with only input assignments replaced. Two independent financial rows pass twice. Next: diagnose multiple dated input records with conflicting snapshot metadata before any scenario runs. F28/F32/F165/F209 remain open.

F32 [mixed snapshot preflight](f32-snapshot-batch/review.py), base 33e6e1bcaf4c6e849b9f53a57abd65d96e6fe9bb: streaming the local records ran one scenario before finding a stale second record. Supplemental bounded batch validates all records first; both mixed-date orders now reject with position and no scenario calls. Four Section 2.12 fixture-substituted rows pass twice. Next: distinguish missing vs duplicate scenario identities in dated batches. F28/F32/F165/F209 remain open.

F32 [identified batch](f32-identified-batch/review.py), base 5e41ee10fc2b5ec89fd760a91784cf40e3cf1cf6: opt-in supplemental batch requires distinct explicit scenario IDs and pairs outputs with IDs. Four invalid fixtures caused zero callbacks; two valid records retained input order. Previous date and Section 2.12 listing regression passed. Legacy unnamed batch remains available. Next: verify identity associations under record reordering and repeated snapshots. F28/F32/F165/F209 open.

F32 [snapshot reorder/replay](f32-snapshot-reorder/review.py), source 1aba0403a5097e3e9068f2e4b590424e3a7fca85: forward and reversed records, next-day changed contributions, and replay of the older date preserved both IDs and the independently derived Section 2.12 rows. Supplemental local adapter, no persistence or external provenance claim. Next: verify exact date/ID/result associations after serialized export and re-import. F28/F32/F165/F209 open.

F32 [result export round trip](f32-result-roundtrip/review.py), pin 4faaa0547fcc03040092851eaec33b17bf3cfc46: eight Section 2.12 fixture-substituted rows reconciled by date/ID/rate after JSON file order reversal. Money retained as decimal text; three date, identity or amount alterations rejected against independent expected rows. Supplemental local fixture only. Next: exercise round-trip ambiguity when a scenario contains repeated rates. F28/F32/F165/F209 open.

F32 [repeated-rate result slots](f32-repeated-rates/review.py), source 4b04a00dee6aab2f3b1cbce96a7bb540dc62fbc5: six Section 2.12 fixture-substituted rows produced only four distinct date/ID/rate keys. Adding the original zero-based rate position preserved all six across reversed JSON file order; five altered associations rejected, twice. Supplemental local result format only. Next: test a producer that drops or truncates a repeated slot before export. F28/F32/F165/F209 remain open.

F32 [producer loss controls](f32-repeated-rates/check_loss.py), source 19b24626ab3b0f04829368db2c9c60ccbc19f366: rejected three incomplete synthetic exports including a missing repeated slot invisible to a distinct-rate check; intact listing-derived six-row control passed. Next: reconcile rates and positions from the actual source result fields rather than fixture order alone. F28/F32/F165/F209 open.

F32 [source rate reconciliation](f32-repeated-rates/review.py), base c59967bb29eb3357d4a974293d1c1f8388c03f83: the supplemental exporter now reads annual_return from every fixture-substituted listing result and checks it against the requested position before serialization. Six rows and prior loss controls passed. Next: check outcome labels against first-hit status and ending balance. F28/F32/F165/F209 remain open.

F32 [first-hit outcome labels](f32-repeated-rates/check_outcomes.py), base 56db2ea694aff6f5368311fe9d4358c8083e2680: initial integer money/float rate fixture violated the Decimal prerequisite and the harness raised KeyError: results. Corrected Decimal fixture matched independent year/balance/label triples at inception, threshold year 10, year 11 and exhaustion. No listing defect. Next: preserve and verify the label across export/import. F28/F32/F165/F209 open.

F32 [outcome round trip](f32-repeated-rates/review.py), base 7beb221cde2c8fcdd616a1032fef303a93dc8f34: six reordered listing-derived rows retained their outcome and an altered label was rejected. Four first-hit classification controls and three loss controls passed. Next: test imported year type strictly (boolean versus integer). F28/F32/F165/F209 open.

F32 [target-year type check](f32-repeated-rates/check_year_types.py), base 8c021891e5a9365e8d51a1dd441d0f2ac6f9a14f: [initial failure](f32-repeated-rates/year-type-baseline.log) reproduced acceptance of true as year 1. Supplemental importer now rejects Boolean and float years before value comparison; valid integer/null rows and loss controls passed. Next: verify malformed monetary text is rejected consistently. F28/F32/F165/F209 open.

F32 [money text](f32-repeated-rates/check_money_text.py), pin 2cab0e7b88dcc7fee521852c91cdd86dfa2fa306: [baseline](f32-repeated-rates/money-text-baseline.log) accepted 1_30 as 130. Supplemental result reader now checks ASCII decimal syntax before numeric comparison. Nine malformed/non-text controls rejected; existing integer/null and round-trip controls passed. Next: bound text length and exponent before conversion. F28/F32/F165/F209 open.

F32 [money bounds](f32-repeated-rates/check_money_bounds.py), base 529bc69d0be162b5a037f0b2a40fca77dae76d4a: [initial failure](f32-repeated-rates/money-bound-baseline.log) accepted 129 characters. Supplemental reader enforces 128 characters and absolute written exponent 64 before Decimal conversion. All six boundary encodings denote 130; three within bounds passed, three outside rejected. Nine prior malformed controls passed. Next: bound serialized input size before JSON decoding. F28/F32/F165/F209 open.

F32 [pre-parse payload bound](f32-repeated-rates/check_payload.py), source 6d60a6e7c0adf0fe6a7089132c503d69843f828b: [initial failure](f32-repeated-rates/payload-baseline.log) reached the decoder with oversized input. Corrected supplemental reader accepts valid 65536-byte exports and rejects oversized byte, ASCII and multibyte text before parser dispatch. Prior money boundaries passed. Next: ensure byte input obeys the same UTF-8 contract as text. F28/F32/F165/F209 remain open.

F32 [wire encoding](f32-repeated-rates/check_wire_encoding.py), base 0cd74690ffe0d03c853163799bdbe256b710cfac: [baseline](f32-repeated-rates/encoding-baseline.log) accepted UTF-16. Supplemental reader now decodes bytes explicitly after the size check. UTF-8 text/bytes passed, seven alternative encoding/BOM forms rejected; payload-bound regression passed. Next: verify malformed top-level row shapes produce consistent import errors. F28/F32/F165/F209 open.

F32 [shape controls](f32-repeated-rates/check_shapes.py), base f3c97a8cc8f83f843e695afa8e381ec503fc9cfe: [initial failure](f32-repeated-rates/shape-baseline.log) leaked TypeError for JSON null. Corrected supplemental importer validates containers and metadata before unpacking/key lookup. Six valid rows accepted, 16 malformed controls raised ValueError; encoding regression passed. Next: review cross-chapter shared-input handoff against the F32 integration requirement. F28/F32/F165/F209 open.

F32 [imported handoff](f32-imported-handoff/review.py), base 4f077b92b9dc05cc397a870e3e95c65991eca703: six reordered, verified fixture-substituted Section 2.12 result rows fed the exact Section 10.10 listing via a supplemental float bridge. One additional year and end-period deposit matched separate 140/120/100 expectations, twice. No native shared schema or arbitrary-precision bridge claim. Next: propagate the actual first-hit/horizon period when combining original and continuation flows. F28/F32/F165/F209 open.

F32 [absolute timeline handoff](f32-imported-handoff/review.py), base b5a3ba217816fff74e9025bd7fd9a94f0ee39915: six verified rows joined back to dated inputs; first-hit or original horizon selected periods 1/3. Section 10.10 matched balances at the stop and independently expected 155/135/115 after a distinct 25-unit deposit, twice. Supplemental bridge only. Next: test immediate year-zero handoff and missing horizon metadata. F28/F32/F165/F209 open.

F32 [stopping boundaries](f32-imported-handoff/boundaries.py), base 4ee293669ad33f576c2d0cfb98d93c533042eb2f: fixture-substituted Section 2.12 emitted year 0 at balance 100; Section 10.10 gave 115 after one year at -10% plus 25, with no original annual deposit. Absent, boolean or zero horizon rejected when year is null. Next: exercise a mismatched date/identity at this consumer boundary. F28/F32/F165/F209 open.

F32 [consumer identity check](f32-imported-handoff/identity.py), base 3be9fc0e6213f8d87967cc38bce7bfd3c0d6b336: [baseline](f32-imported-handoff/identity-baseline.log) accepted a different record under the expected key at matching date/rate. Supplemental resolver now validates embedded ID/date and slot before cash-flow composition. Both substitutions rejected; valid six-row and year-zero/horizon regressions passed. Next: check ambiguous duplicate records before constructing the consumer index. F28/F32/F165/F209 open.

F32 [duplicate consumer inputs](f32-imported-handoff/duplicates.py), base dc90b7e742167eb20883450e88336e3f34c9e147: [baseline](f32-imported-handoff/duplicate-baseline.log) silently overwrote an existing scenario. Supplemental single-snapshot index now rejects identical repeats and conflicting duplicates in either order; unique records, identity/date checks and six timelines passed. Next: test context isolation across successive snapshot indexes sharing scenario IDs. F28/F32/F165/F209 open.

F32 [snapshot isolation](f32-imported-handoff/snapshot_isolation.py), base 2515c72442e2a8f78e9c4bab0087a32644bd601d: [baseline](f32-imported-handoff/isolation-baseline.log) lost the old date when a producer reused a mutable record. Supplemental index now copies nested input values on ingestion. The same ID on two dates retained its two end-of-year outcomes (110 and 170); duplicate and identity regressions passed. Next: verify whether modifications through a resolved record can alter later consumers of the same snapshot. F28/F32/F165/F209 open.

F32 [consumer mutation regression](f32-imported-handoff/consumer_mutation.py), base 19b4ed3549f4a78f56808db8dc8e4091e39a2722: [initial failure](f32-imported-handoff/consumer-baseline.log) showed a reader could alter stored contributions and rates. Supplemental resolver now returns a deep copy: first reader gets 175 for its modified fixture, next reader gets original 100. Identity/date and producer snapshot regressions passed. Next: reconcile handoff assumptions with the loan/bond shared-input adapter and identify remaining unit/timing differences. F28/F32/F165/F209 open.

F32 [annual/monthly handoff](f32-imported-handoff/loan_bond_basis.py), source 8cf4c2511f62546df310690bfb9c2fc9c4b0b5b5: Section 10.10 annual growth, 11.02 monthly conversion and 12.06 nominal-yield price agreed on USD 100 today versus 112.5 at year 1/month 12. Using annual effective 0.125 directly as nominal yield gave 99.34511291686908. Two passes; supplemental single maturity, no intermediate payments or calendar convention. Next: test timing differences between annual deposits and monthly amortizing payments. F28/F32/F165/F209 open.

F32 [installment timing](f32-imported-handoff/payment_timing.py), source a0e84f7288d4110b9bca1807a31aaab6b533af09: exact discounted-payment sum sets principal to yield twelve $100 month-end installments. Compared their Section 10.10 future value with one $1200 year-end deposit at equivalent rates. Zero and 1% monthly cases passed twice; [output](f32-imported-handoff/payment-timing.log). Positive amounts are receipt magnitudes, not a net borrower cash flow. Next: reconcile signed principal disbursement and repayments on the borrower timeline. F28/F32/F165/F209 remain open.

F32 [borrower timeline](f32-imported-handoff/payment_timing.py), base 9e2d19316ea34570a5f228f02313d300794997a3: signed principal and repayments summed to zero within 1e-9 at months 0, 6 and 12 at both rates. A $25 upfront fee gave PV -25; cash flows through month six matched exact discounted remaining payments ([two-rate output](f32-imported-handoff/borrower-timeline.log)). Two runs; supplemental fixture only. Next: compare advance versus arrears payment dates on the signed timeline. F28/F32/F165/F209 open.

F32 [advance vs arrears](f32-imported-handoff/payment_timing.py), base 1a5ff1fabe8c766a553cb1b25788091a28584a83: moved twelve negative installments one period earlier with principal unchanged. Endpoint difference 100/(1+r)^12 minus 100 matched actual PV at zero and 1% monthly; reducing each installment to 100/(1+r) restored zero PV. [Replay](f32-imported-handoff/advance.log), two passes. Supplemental timeline, not a native advance-mode loan schedule. Next: test cent-rounded advance payments and the final balancing installment. F28/F32/F165/F209 open.

F32 [final cent installment](f32-imported-handoff/payment_timing.py), base a8da7af75ec8de98988ec2d3f8058d037161fc54: exact rational recurrence and accumulated-flow formula agree after eleven advance installments. At 1% monthly, eleven payments of 99.01 leave 99.008744307 due; paying 99.01 overpays by 0.001255693. Zero-rate control settles exactly. Payment-only nearest-cent rounding, no interim interest rounding. [Two-rate output](f32-imported-handoff/final-cent.log); twice passed. Next: compare with monthly interest rounded to cents and state the settlement policy. F28/F32/F165/F209 open.

Supplemental [monthly cent ledger](f32-imported-handoff/payment_timing.py), base 3b7b320d6095b32d25be5e891aaa61089350c3d5. On the $1,125.51 disbursement at 1% monthly, deduct eleven $99.01 advance payments before posting half-even interest. Integer division independently confirms each posting: $62.61 total interest leaves $99.01 due. Without rounding interim interest the same opening gives $99.01125752 due, also $99.01 to cents. Zero-rate control settles at $100. [Initial mistaken $99.00 test expectation](f32-imported-handoff/posted-interest-initial.log); [corrected run](f32-imported-handoff/posted-interest.log). No chapter-source fix or new exercise record. Next: explicit even and odd half-cent interest ties. F28/F32/F165/F209 remain open.

[Half-cent postings](f32-imported-handoff/payment_timing.py), base 7902807c5a6f093646d5e165619934f484c6b723: supplemental exact rational checks passed. At 1%, 249/250/251 cents post 2/2/3 cents; 349/350/351 post 3/4/4. Ties select the even cent. No exercise or source defect added. Next: reconcile a multi-period tied posting with the final settlement; existing findings stay open.

[Tied-posting settlement](f32-imported-handoff/payment_timing.py), source 1c4276368d13be65d20f1443383a3f02a306b9b1. Supplemental 450-cent ledger: after advance payments of 100 and 104 cents the balances are 354 and 252 cents. Opposite half-cent adjustments occur a month apart; source FV gives -0.005 cents before adjustments and zero within tolerance afterward. [Output](f32-imported-handoff/tie-settlement.log). Next: check this reconciliation against an externally supplied schedule through the F32 handoff. No new exercise record; F28/F32/F165/F209 remain open.

[External JSON schedule](f32-imported-handoff/tied-schedule.json) and [supplemental checker](f32-imported-handoff/check-tied-schedule.mjs), base 44c0b3170766944f7d53ca1d1f181c3ca9cf1bfe. The checker body executed on serialized fixture data: settlement 252 cents; a first close changed to 353 was rejected at period 1. The Node file reader and Python source handoff were not executed (runtime unavailable). Next: feed this file through the Python valuation handoff and check the dated rounding adjustments. No new exercise or finding closure.

[File settlement](f32-imported-handoff/file-settlement.py), source 7161bd8cee9c2087e1c5a76332dece5a4b7b3002. Node file reader returned 252; Python read the same schedule and checked both posted closes. Section 10.10 FV agreed with the dated half-cent oracle before and after adjustments ([run](f32-imported-handoff/file-settlement.log)). Supplemental integration; F32 and platform/reviewer gaps remain. Next: exercise malformed external schedules before valuation.

[Malformed schedule cases](f32-imported-handoff/malformed-schedule.py), source 59edbb47ea2c41881879f0c73fe017c7a0be4474. Supplemental readers now check schedule structure, amounts and posted balances before valuation; seven malformed cases per reader were rejected without stdout. [Initial failures](f32-imported-handoff/malformed-initial.log); [corrected checks](f32-imported-handoff/malformed-rerun.log). Valid settlement still 252 cents. Next: reconcile cross-language JSON numeric representations near the exact integer boundary. F28/F32/F165/F209 remain open.

[Numeric token boundary](f32-imported-handoff/number-boundary.py), source d455292dc730f131fbacc61fca79b3813d23769c: [initial failures](f32-imported-handoff/number-initial.log) exposed rounded decimal tokens in Node and cancellation of simultaneous large flows in the Python bridge. Check token spelling (Node v24.22.3 with JSON source context); net simultaneous integer cents before calling source FV. [All ten reader/case outcomes](f32-imported-handoff/number-rerun.log) matched, and the seven malformed fixtures per reader still passed. Supplemental QA only. Next: validate duplicate JSON fields before mapping to schedule keys. F28/F32/F165/F209 remain open.

[Duplicate member test](f32-imported-handoff/duplicate-fields.py), source 0279d20640336f7574b58324a9ca751169b203d1: both supplemental file readers silently accepted repeated opening fields ([baseline](f32-imported-handoff/duplicates-initial.log)); both now reject equal, conflicting and Unicode-escaped duplicates before valuation output ([rerun](f32-imported-handoff/duplicates-corrected.log)). Prior numeric and malformed cases passed. Next: reconcile encoding/byte-order-mark policy across readers. F28/F32/F165/F209 remain open.

[Schedule encoding](f32-imported-handoff/encoding-cases.py), source 8119ac95cfae11a460afe68caa2f9e8efe536a49: both supplemental readers use strict UTF-8 and accept one optional leading UTF-8 BOM. [Initial results](f32-imported-handoff/encoding-before.log); [rerun](f32-imported-handoff/encoding-after.log): both accept the ordinary and BOM fixtures and reject double BOM, malformed UTF-8 and UTF-16 without valuation output. Duplicate-field regression passed. Next: compare file handoff with a second valid schedule whose rounding adjustments differ from the tied fixture. F28/F32/F165/F209 open.

[Two valid schedules](f32-imported-handoff/two-schedules.py), source c238016359312ad67efcc098b8bd670a33ccb71c. A valid 503-cent opening exposed hardcoded tie adjustments in the supplemental bridge ([failure](f32-imported-handoff/non-tied-before.log)). A 403-cent balance accrues 4.03 cents; posting 4 moves month-two value by -0.0303 cents. The bridge now accumulates dated adjustments exactly before comparing Section 10.10 FV. A test expecting positive formatted zero also failed ([trace](f32-imported-handoff/two-schedules-format-failure.log)); compare numeric zero instead. [Both readers, both fixtures passed](f32-imported-handoff/two-schedules.log). Next: test differing horizons, including single-payment settlement. Existing gaps remain open.

[Variable horizons](f32-imported-handoff/two-schedules.py), base f50bb4eca90e4605be8758f7e0915f0a7d4084ec. One advance payment leaves 350 cents plus 4 posted cents; three leave 200 plus 2. Python valuation residuals before adjustments were -0.5 and -0.00505 cents respectively, zero within tolerance afterward. Node settlements and both prior two-month controls passed ([output](f32-imported-handoff/horizon-settlements.log)). Supplemental handoff only. Next: verify zero-balance settlement and rejection of payment beyond outstanding principal. F28/F32/F165/F209 remain open.

[Payoff boundary](f32-imported-handoff/payoff-boundary.py), source 612b0874082eccd539ca04eb5479f471e9040679: after a 354-cent posted balance, advance payments of 353/354 cents leave 1/0 cents; 355 cents is rejected before valuation output. Both readers and the dated source FV checks passed ([log](f32-imported-handoff/payoff-boundary.log)). Next: check whether zero-payment periods preserve accrued interest and timing. F28/F32/F165/F209 remain open.

[Zero-payment month](f32-imported-handoff/zero-payment-schedule.json), base 274f079caded9c9d0df4742cb520a80fa3ee7ca6: extending the one-month fixture with a zero payment accrues interest on 354 cents; 3.54 posts as 4 and settlement rises to 358. Without posting adjustments 350 × 1.01² − 358 = −0.965 cents; adjusted FV is zero within tolerance. [Five file cases passed](f32-imported-handoff/zero-payment.log). Next: test consecutive zero payments and a later catch-up against a same-total earlier payment. F28/F32/F165/F209 remain open.

[Catch-up vs early](f32-imported-handoff/two-schedules.py), base f062cfffae632dc3480e853a198a845ea89e85b4. Same opening 1000 cents, total payments 200, three months. Paying first leaves 824 posted cents; paying after two zero periods leaves 828. Unrounded terminal values 800×1.01³ and 1000×1.01³−200×1.01 independently give raw residuals 0.2408 and 0.301 cents. Both readers and adjusted source valuations passed ([output](f32-imported-handoff/catch-up.log)). Next: reconcile split versus combined payments at the same date before rounding. F28/F32/F165/F209 open.

[Same-date splits](f32-imported-handoff/same-date.py), base 93a15b19b8587de537bdf822e52edcd92f8e2044: supplemental ledger aggregates before monthly interest posting. A 100-cent payment and 40+60 in either order produced identical 358-cent closes and -0.965-cent raw Section 10.10 FV residuals. Delaying 60 cents one month changed raw FV by 0.606 cents despite the same posted close. All adjusted residuals within 1e-12 cents ([output](f32-imported-handoff/same-date.log)). Next: validate a file-backed dated-event adapter against these same-date controls. F28/F32/F165/F209 open.

[Dated CSV adapter](f32-imported-handoff/dated-adapter.py), base 045346c7acd5638895ea6586a6552f81503111b6. Read interleaved [events](f32-imported-handoff/dated-payments.csv), grouped by case and month before interest, and passed emitted schedules to both file readers. Combined and split produced monthly payments [100,0], delayed [40,60]; closes and source FV residuals matched the separate hand oracles ([output](f32-imported-handoff/dated-adapter.log)). Supplemental two-month fixture only. Next: validate invalid month/amount and input header contracts. F28/F32/F165/F209 open.

[CSV contract](f32-imported-handoff/csv-contract.py), base f212b03456e7c886ef9fbe5ad99d56942da7dc97. Extra header and surplus cell initially passed; several malformed records failed without the intended input diagnostic ([baseline](f32-imported-handoff/csv-contract-before.log)). Supplemental adapter checks unique required columns, row width, integer syntax and two-month range before valuation. Seven malformed cases rejected without stdout; three valid source valuation controls passed ([rerun](f32-imported-handoff/csv-contract-after.log)). Next: verify header/row permutations and case-label integrity. F28/F32/F165/F209 open.

[Case-order contract](f32-imported-handoff/case-order.py), base 9ae48a18bb33f42edad2c1d2e5016da34e4d450d. Reversed rows and permuted columns preserved all three named source valuations. Unknown or misassigned labels now reject before any output against the fixture’s expected case totals. [Initial diagnostic failure](f32-imported-handoff/case-order-before.log); [corrected and schema regression](f32-imported-handoff/case-order-after.log). This checks fixture identity, not arbitrary provenance. Next: distinguish event identities when different source events have equal monthly totals. F28/F32/F165/F209 remain open.

[Identified CSV events](f32-imported-handoff/event-identity.py), base 5bd43f6f0b42afcec0cf9e23a2476c738f53f439. Reordered [five-row fixture](f32-imported-handoff/identified-payments.csv) retained three expected source valuations. Swapping two IDs without changing any dates, amounts or case totals, repeating an ID, and omitting an event all failed before aggregation ([output](f32-imported-handoff/event-identity.log)). Supplemental known-manifest check, not authentication. A preliminary scratch-only invocation could not locate a sibling Node reader; corrected the adapter path and reran in place. Next: check stale batch/revision identity when two valid manifests reuse event IDs. Existing findings remain open.

[Batch revision checker](f32-imported-handoff/batch-revision.mjs), base 25eee15b0e6efcf8eac0a63836ab5b5a569f2c5f. Two fixture revisions reuse IDs and the same 100-cent split total but exchange the per-ID amounts. Supplemental JavaScript execution accepted both correct revisions (including reversed rows), rejected stale revision, different batch and relabeled stale contents ([output](f32-imported-handoff/batch-revision.log)). Expected batch key supplied separately; no authentication or Python handoff claim. Next: connect the validated revision to the dated-file adapter and verify no output on mismatch.

[Revision-gated dated handoff](f32-imported-handoff/revision-handoff.py), source bfb8ebea5b55666e627c9b27577294b6458325ac. Reordered valid revision 2 projected to CSV and both readers reconciled all three source valuations. Wrong revision, different batch, and stale rows carrying the current revision produced no CSV or valuation ([run](f32-imported-handoff/revision-handoff.log)). Known QA manifests only. Next: check envelope field types/arity and malformed revisions before projection. F28/F32/F165/F209 remain open.

[Batch envelope contract](f32-imported-handoff/envelope-contract.py), source aa471501b0d936b0c32d61ed871ac0297e14a60a: extra fields, array batch IDs and string/array revisions could pass via coercion ([baseline](f32-imported-handoff/envelope-before.log)). Require the exact three fields, string batch ID, positive safe-integer revision, and four strings per event row. Eight malformed fixtures rejected before CSV output; valid control and revision handoff passed ([rerun](f32-imported-handoff/envelope-after.log)). Supplemental only. Next: check duplicate top-level JSON envelope members, including escaped aliases. F28/F32/F165/F209 open.

[Duplicate envelope members](f32-imported-handoff/duplicate-envelope.py), base 92bff396edacb2e34edb55b9f52447c091d4906e. Four ambiguous inputs initially emitted CSV, including a conflicting revision and an escaped revision alias ([baseline](f32-imported-handoff/duplicate-envelope-before.log)). After JSON syntax validation, compare decoded member names before reconciliation. All four rejected without output; valid, malformed-envelope and dated handoff controls passed ([rerun](f32-imported-handoff/duplicate-envelope-after.log)). Next: confirm strict UTF-8 decoding of revision envelopes before parsing. F28/F32/F165/F209 open.

[Envelope encoding](f32-imported-handoff/envelope-encoding.py), source 261e8ed24af0b184303e358535dd679d341063a1. [Baseline](f32-imported-handoff/envelope-encoding-before.log) rejected one BOM and rejected malformed bytes only downstream. Strict UTF-8 decoding now accepts one optional BOM, rejects invalid/truncated bytes at decode and rejects double BOM without CSV. Duplicate-key and handoff regressions passed ([rerun](f32-imported-handoff/envelope-encoding-after.log)). Next: test numeric revision tokens that round to a valid integer during JSON parsing. Supplemental only; F28/F32/F165/F209 open.

### F32 revision token • base 930684b31345664c7c29ca0e1bf43f40e86753dc
[Probe](f32-imported-handoff/revision-token.py) with Node 24.22.3: [before](f32-imported-handoff/token-before.log), both fractions either side of one rounded to one and emitted CSV. Require positive decimal integer spelling via reviver source (requires source-aware Node; fail closed otherwise); 1.0 and 1e0 excluded by policy. [After](f32-imported-handoff/token-after.log): run python -B on revision-token.py, envelope-contract.py, duplicate-envelope.py and revision-handoff.py in that directory. Isolated handoff initially lacked sibling f32-repeated-rates/review.py; full checkout passed. Supplemental only; F28/F32/F165/F209 open. Next: mixed-revision event sets.

At a86c93fb06d9438d5063ef84a36fab928d8c766a run python -B [mixed.py](f32-imported-handoff/mixed.py): reversed rows, both revisions passed exact CSV projection; two stale equal-total and four mixed 80/120-cent combinations blocked before output. Supplemental only; F28/F32/F165/F209 open. Next: test duplicate IDs with balanced totals.

88d08e719b6bbab6fe1c71987d070b3136b0f5b8: python -B [balanced.py](f32-imported-handoff/balanced.py) blocked all 20 directed ID replacements in both orders without CSV despite identical projected fields. mixed.py controls passed. Supplemental only; F28/F32/F165/F209 open. Next: exchange IDs between equal amounts across cases.

d40b0a242dfae124690b2c20964fc216fc1beba7: python -B [exchange.py](f32-imported-handoff/exchange.py) passed both exact CSV controls and blocked six split/delayed ID exchanges (40, 60 or both cents across two revisions) despite unchanged projected fields and unique IDs. Supplemental only; F28/F32/F165/F209 open. Next: verify downstream valuation invariance under valid row permutations.

293497216e3aff3406066d7798595d48d7c6965a: python -B [order.py](f32-imported-handoff/order.py) passed five cyclic rotations per revision through dated adapter. Same-month 40+60 matches 100; delayed 60 leaves first close 414 versus 354, both settle at 358. Supplemental only; F28/F32/F165/F209 open. Next: test settlement mismatch propagation.

209bc9ca6dfa3a3fca56432ade61ec80d8e351eb: python -B [mismatch.py](f32-imported-handoff/mismatch.py) passed four controls and eight silent-output rejections across Node/Python. Both schedules reach 354 before final interest; 3.54 rounds to 4, excluding 357 and 359. Supplemental readers only; F28/F32/F165/F209 open. Next: simultaneous closing and settlement corruption.

6dfeaff6c3a70048686f946e5bed18c3e95e9519: python -B [paired.py](f32-imported-handoff/paired.py) passed four controls and eight Node/Python closing rejections without output. Both schedules require 354 + round(3.54) = 358 even if final close and settlement agree at 357 or 359. Supplemental only; F28/F32/F165/F209 open. Next: test half-cent ties with even and odd quotients across readers.

100f6703487261953cbdc05254193bc152ac7a6c: python -B [half-even.py](f32-imported-handoff/half-even.py) passed 12 valid and rejected 12 alternative postings across Node and Python. At 1%, 250 and 350 cents yield 2.5 → 2 and 3.5 → 4; adjacent cents straddle each tie. Supplemental only; F28/F32/F165/F209 open. Next: verify accumulated adjustment across consecutive opposite ties.

799d5bc73bb74ed90f208a8f7d574339477f145b: python -B [opposite.py](f32-imported-handoff/opposite.py) passed Node closes and Python valuation. First half-cent adjustment grows by 1.01 before its opposite, leaving raw −0.005 and +0.005 cents respectively; both corrected to zero at printed precision. Supplemental only; F28/F32/F165/F209 open. Next: check a three-period carry with intervening zero payment.

d6710665bd35fb9e212b12477fb712645df772c6: python -B [carry3.py](f32-imported-handoff/carry3.py) passed both Node settlements and Python residuals −0.47465 and −0.45455 cents, corrected to printed zero. Zero middle payment still compounds for a full period. Supplemental only; F28/F32/F165/F209 open. Next: reject skipped middle interest despite balanced final totals.

2502fec1353a006bd70711367c9204f2222e9340: python -B [skipped.py](f32-imported-handoff/skipped.py) passed eight Node/Python rejections without output. Middle closes must grow from 354/454 to 358/459 even with zero payment. Tested restored terminal amounts and carried errors (246+2, 345+3). Both carry3.py controls passed. Supplemental only; F28/F32/F165/F209 open. Next: early payoff followed by zero versus excess payment.

8ffa47b89d995a53603f422019a58add3a610495: python -B [payoff.py](f32-imported-handoff/payoff.py) passed four controls and four one-cent excess rejections. Immediate payoff leaves zero; paying 354 after first accrual carries −0.5 × 1.01² cents before correction. Supplemental only; F28/F32/F165/F209 open. Next: partial payoff leaving one cent.

72dfe3707715e03e52e2c50be5e3447e77ebbc24: python -B [penny.py](f32-imported-handoff/penny.py) passed four controls and two excess rejections. One cent left earns zero posted interest; raw 1.01² minus final cent or intermediate payment grown by 1.01 gives .0201 or .0101 cents, corrected to zero. Supplemental only; F28/F32/F165/F209 open. Next: compare zero opening with nonzero payment.

8f8d93749a7713b3e24b01dccd880fc1e2bc6dd2: python -B [zero-opening.py](f32-imported-handoff/zero-opening.py) passed two zero controls and four one-cent excess rejections without valuation output. Zero earns zero; neither period has funds for a payment. Supplemental only; F28/F32/F165/F209 open. Next: probe safe-integer cent limits against exact posted balances.

732b2a222949e3ce57382b10073efe5bf513ca86: python -B [limit.py](f32-imported-handoff/limit.py) initially hit Python AssertionError at 8918019064099991 → 9007199254740991: float FV lost −0.09 cent. Supplemental reader now reports float mismatches for openings ≥2^52 on stderr and independently revalues rational flows. [Rerun](f32-imported-handoff/limit-after.log): four valid controls and four range exclusions; penny.py passed. Not a float FV pass. F28/F32/F165/F209 open. Next: characterize cancellation below fallback threshold.

023c677283fcdd8ab138dd77a549a5fd97dfeb44: python -B [below.py](f32-imported-handoff/below.py) initially failed Python AssertionError at 2^52−1. Removed opening cutoff; eight reader runs passed. Python disclosed cancellation at 2^52−1, 2^40+1 and 1000001 cents and revalued rationally; 451 needed none. Supplemental only, not float acceptance. F28/F32/F165/F209 open. Next: distinguish material float errors from roundoff before fallback.

a40c0a82854d5a4d78dc42fb34a271b260811736: python -B [material.py](f32-imported-handoff/material.py) initially masked +0.5 cent twice on 100→101 (expected zero residual). Supplemental guard now rejects nonfinite or absolute discrepancies ≥0.5 cent before fallback; five injected cases passed. Actual below.py, limit.py and carry3.py reruns passed. Smaller differences are not proven roundoff. F28/F32/F165/F209 open. Next: prevent partial output on second-pass failure.

2437ee23a7b41c5797cabf43db7a0168c6606086: python -B [second.py](f32-imported-handoff/second.py) initially failed empty stdout on second-pass +0.5 cent injection. Buffer both reports until validated. Five second-pass and five first-pass injections now blocked; carry3.py passed both real schedules. Supplemental only; F28/F32/F165/F209 open. Next: check multi-case adapter output on late failure.

90aae6fed8c29cc091b12dd84cea3f93e2f51713: python -B [late.py](f32-imported-handoff/late.py) initially exposed combined −0.965 before call 3 failed. Buffered all three reports; four injected Node/Python failures at calls 3–6 yielded no stdout. revision-handoff.py passed valid and rejected controls. Supplemental only; F28/F32/F165/F209 open. Next: check optimized Python execution where assert suppresses reader calls.

b1de18ff4a07786b6b847eab36e0130095c2a715: python -B [optimized.py](f32-imported-handoff/optimized.py) initially recorded only three Python calls at optimization 1, skipping Node entirely. Explicit adapter checks passed six injected failures and three valid reports at compile levels 0/1/2; late.py passed. Child interpreters normal. Supplemental only; F28/F32/F165/F209 open. Next: inherited PYTHONOPTIMIZE in settlement child.

cb52f8d947a19a72925399484718756c1a0e9bc8: valid inherited level 2 already ran, but optimization stripped three settlement assertions. Converted to explicit checks. python -B [inherited.py](f32-imported-handoff/inherited.py) passed three complete adapter reports and six invalid child schedules at levels 0/1/2. Invalid inputs exercise prevalidation only. Supplemental; F28/F32/F165/F209 open. Next: inject inconsistent post-validation ledger under optimization.

81f29960ab2633203543c316c863a6681cba82eb: python -B [ledger.py](f32-imported-handoff/ledger.py) injected payment, close and settlement changes after validation at compile levels 0–2. All nine rejected before FV without stdout (100 + 1 = 101); inherited.py passed real child controls. Supplemental only; F28/F32/F165/F209 open. Next: coordinated payment and close changes preserving consistency.

c47eeb3f422ce0bbaf22986411871976f93bb482: python -B [coordinated.py](f32-imported-handoff/coordinated.py) initially accepted replacement of 100→101 with immediate payoff. Snapshot comparison before FV blocked all three injected replacements at optimization levels 0–2. ledger.py and inherited.py passed. Supplemental only; F28/F32/F165/F209 open. Next: check mutation during FV calls before report emission.

9e5c9bfdbebbc14a39f61886cfb76195eb1124a9: python -B [during.py](f32-imported-handoff/during.py) initially allowed a payment mutation on FV call one. Recheck validated snapshot after each call; six injected changes blocked without stdout across levels 0–2. coordinated.py and inherited.py passed. Supplemental only; F28/F32/F165/F209 open. Next: verify FV argument lists cannot be changed silently.

476b9ca401f71b4019040934ff91ceb57379af87: python -B [arguments.py](f32-imported-handoff/arguments.py) initially allowed clearing the first FV list. Compare tuple snapshots across each call; six injected clears now blocked without output. during.py and inherited.py passed. Supplemental only; F28/F32/F165/F209 open. Next: test equal-valued type replacements in flow arguments.

462fcd1b4e335c1cfe22fdf92d0a98565342f324: python -B [flow-types.py](f32-imported-handoff/flow-types.py) initially accepted (False,100.0) for (0,100). Typed signatures rejected six injected replacements before output. arguments.py and inherited.py passed. Supplemental only; F28/F32/F165/F209 open. Next: check nonnumeric FV return types before reconciliation.

acd9cb10f8705d517ca43bd39183dc0190a61455: python -B [returns.py](f32-imported-handoff/returns.py) initially accepted False as zero on 100→101. Require built-in int or float before reconciliation. Twelve injected invalid returns blocked without stdout; material.py, second.py and inherited.py passed. Supplemental only; F28/F32/F165/F209 open. Next: check out-of-range integer FV results.

343773e49527592cff3431e1bcc5df0801e2eb15: python -B [oversized.py](f32-imported-handoff/oversized.py) initially raised OverflowError during float conversion. Explicit range check blocked eight oversized results without stdout. returns.py, material.py and inherited.py passed. Supplemental only; F28/F32/F165/F209 open. Next: verify largest finite integer conversion boundary.

fb8d1617572c2c5787de5bb674d22d03d1714354: python -B [edge.py](f32-imported-handoff/edge.py) passed 12 supplemental injections: both calls and signs at (2^53−1)×2^971 ±1 and center; material through maximum, range above, no stdout. F28/F32 remain open. Next: half-cent adjacent floats.

0eb6ba0757b2c84b161ae97462cf00b46e78f453: python -B [half.py](f32-imported-handoff/half.py) passed 12 supplemental cases. 100×1.01−101=0 cents. Both calls and signs: adjacent below half disclosed exact fallback and two zero reports; tie and above blocked without stdout. F28/F32 open. Next: nonzero correction threshold.

e8541baf5a12539f1e201bf2b34abec0889b2817: python -B [nonzero.py](f32-imported-handoff/nonzero.py): 125×1.01−126=.25. Initially nextafter(−.25,0) triggered material FV because subtraction rounded to half. Exact comparison of represented operands passed six boundary cases plus 12 half.py controls. Supplemental only; F28/F32 open. Next: negative correction.

a09e3612de7bcfc04f21f2c4cecce21076bf3c7a: python -B [negative.py](f32-imported-handoff/negative.py) passed six supplemental injections. 175×1.01−177=−0.25 cents; inside (−0.75,0.25) disclosed fallback, endpoints and adjacent exterior blocked without stdout. F28/F32 open. Next: two-period compounded rounding.

5d51a23ce78c842e651f987138795a885f5e9645: python -B [two.py](f32-imported-handoff/two.py) initially parsed unrelated output (“by”); filtering month-two residuals passed four supplemental reader runs using imported FV against rational compounded flows including both tie parities, plus four corrupt intermediate rejections. F28/F32 open. Next: early payoff and zero tail.

38cb3f9778232acadcba5d5c715453b08f4863a1: python -B [tail3.py](f32-imported-handoff/tail3.py) passed four supplemental imported FV zero tails against (opening×1.01−payoff)×1.01² and corrected zero; four post-payoff overpayments blocked. F28/F32 open. Next: payoff after partial payments.

c43cd48ccc68fd4731f74255170636cd01a7715c: python -B [partial3.py](f32-imported-handoff/partial3.py) passed four supplemental imported FV schedules against rational terminal flows after two partial payments and payoff, plus four one-cent overpayment rejections. F28/F32 open. Next: one-cent remaining balance.

dbf938cd8ab62d4a7117bf2038950312f20867ee: python -B [cent3.py](f32-imported-handoff/cent3.py) passed four supplemental imported FV one-cent schedules against rational net flows and four false zero settlement rejections. F28/F32 open. Next: carry the cent to later payoff.

57761743a734448b4eb7582d461f9823fb446cdc: python -B [carry5.py](f32-imported-handoff/carry5.py) passed four supplemental imported FV schedules carrying one cent through month four to month-five payoff against rational flows at report precision, plus four excess payment rejections. F28/F32 open. Next: longer carry with accumulated rounding above half a cent.

36f913f5e50f1e8684b66b1abbe53e1124523cf9: python -B [longcent.py](f32-imported-handoff/longcent.py) passed supplemental imported FV at months 40,41,60,120. Exact (101/100)^n−1 crosses half a cent between 40 and 41; adjusted residual stayed zero. F28/F32 open. Next: long carry with intervening payment.

d6d1a1a0a2e8bcc703301527a3114e5069de98ba: python -B [timing120.py](f32-imported-handoff/timing120.py) passed six supplemental imported FV payment dates k over 120 months against 2q^120−q^(121−k)−1 and corrected zero. F28/F32 open. Next: reject shifted payment with stale balances.

deb587dd9c3f2c522759e19c3525ac2b661dc87f: python -B [stale120.py](f32-imported-handoff/stale120.py) rejected six one-month shifts without stdout despite unchanged totals and settlement. Six timing120.py controls passed. Supplemental only; F28/F32 open. Next: offsetting edits across two payment dates.

75447438c0f56240ac6686e735ba125fd59816cc: python -B [offset120.py](f32-imported-handoff/offset120.py) passed six supplemental imported FV schedules against exact dated flows and rejected six stale intermediate histories despite equal total payments and final settlement. F28/F32 open. Next: paired edits crossing posted interest rounding thresholds.

8c727d5d80bb96882e4af374c200bb7110a44426: python -B [tiepairs.py](f32-imported-handoff/tiepairs.py) passed six supplemental imported FV schedules against rational flows around 0.5 and 1.5 cents of interest at fixed total payments; six stale histories rejected. F28/F32 open. Next: second-period ties after first-period rounding.

5b4de46c555db54fad115c99abbc21f65e55e050: python -B [tieperiod2.py](f32-imported-handoff/tieperiod2.py) passed eight supplemental imported FV schedules against rational terminal flows after first-period rounding. Second-period interest 0.5→0 and 1.5→2; eight opposite postings rejected despite matching settlements. F28/F32 open. Next: test near-tie odd balances above binary64 fractional-cent precision.

da0219c1938afe2b2ad63435264b82f1f1fb23e3: python -B [oddlarge.py](f32-imported-handoff/oddlarge.py) supplemental characterization. Valid 5000000000000049 initially failed material FV; silence check also failed from review import chatter. Captured import stdout; inherited.py and tiepairs.py passed. Four wrong closes rejected, two .51 cases reconciled, both .49 cases still blocked silently by material discrepancy. F28/F32 open. Next: investigate exact flow decomposition for these two without weakening rejection.

01d712f2324561a3072a8e3d322ac9e1a2217dfa: python -B [oddlarge.py](f32-imported-handoff/oddlarge.py) now reconciles both previously blocked .49 cases and both .51 cases; four wrong closes rejected. Supplemental one-period netting cancels each 100 opening cents against 101 terminal cents before FV. Half-cent and material controls retained. F28/F32 open. Next: large two-period flows.

bc5d0a03b51375c7b93f7ea39c6adb34ae27496e: python -B [large2.py](f32-imported-handoff/large2.py) expanded grid initially raised material FV discrepancy. Carrying 100 cents as 101 to each next date before imported FV passed 24 supplemental rational comparisons; oddlarge, half and material controls passed. F28/F32 open. Next: large three-period flows.

edd27f7da4af2939895b120eb6cc66093b4f4da3: python -B [large3.py](f32-imported-handoff/large3.py) initially raised material FV discrepancy. Removing the two-period cap on exact 100→101 carries passed 24 supplemental imported FV comparisons plus large2, half and material. Longer large schedules unverified. F28/F32 open. Next: long large-balance carry and payoff.

ee2f9a645d08eb51e20559e6e55a1bfd83551545: python -B [longlarge.py](f32-imported-handoff/longlarge.py) passed eight supplemental imported FV payoffs after 12/60/120/360 postings. Both signs of 0.49-cent rounding accumulated by geometric sum and corrected to zero. F28/F32 open. Next: long payoff with a midterm principal reduction.

2eea195c0739322c62594ec80f0d44b76d13d9ab: python -B [midterm.py](f32-imported-handoff/midterm.py) passed eight supplemental imported FV payoffs over 12/60/120/360 postings. Opposite rounding streams after principal reduction give ±0.49q(q^m−1)^2/(q−1), then corrected zero. F28/F32 open. Next: stale midterm payment and payoff controls.

6252946df52241c158168029782ed0b020757ca8: python -B [stalemid.py](f32-imported-handoff/stalemid.py) rejected 16 offsetting one-cent payment edits preserving totals and 16 payoff-only edits without stdout; eight valid midterm.py controls passed. Supplemental only; F28/F32 open. Next: reconcile corrected balances after midterm edits.

148d4ee05ae27328ceb28f2de14209d4e4fb198a: python -B [repost.py](f32-imported-handoff/repost.py) passed 16 supplemental imported FV schedules after ±1 cent midterm edits with recomputed half-even interest and payoff against rational cash flows. 32 stalemid controls rejected. F28/F32 open. Next: test partial reposts retaining old interest payments.

3e2617e8aea9b28bb953bac91f6e5cb6c8ce1453: python -B [partialrepost.py](f32-imported-handoff/partialrepost.py) retained original recurring payments after midterm edits. Four stale streams crossing the half-even boundary rejected silently; twelve unchanged streams matched rational FV and corrected zero. Supplemental only; F28/F32 open. Next: recompute the declining balance when old payments continue.

2a737523580cfcb6b3673879ab201411d1a116d0: python -B [decline.py](f32-imported-handoff/decline.py) passed four supplemental declining schedules with retained payments over 12–360 postings using integer half-even balances and rational dated FV; four stale payoffs rejected. F28/F32 open. Next: increasing balances when retained payments fall short.

b9068b3b9729d2e04187bc6394290274c4e3d64a: python -B [rising.py](f32-imported-handoff/rising.py) passed four supplemental increasing balances after a two-cent smaller principal reduction with retained payments over 12–360 postings. Rational FV matched; four stale payoffs rejected. F28/F32 open. Next: catch-up payment restoring the original balance.

8aebf6cb3dc884409915c82344ede3adc60b8bd6: python -B [catchup.py](f32-imported-handoff/catchup.py) passed eight supplemental early/late catch-ups over 12–360 postings restoring pre-interest principal and reconciling rational dated flows. Sixteen ±1 cent edits rejected without output. F28/F32 open. Next: split catch-up across two postings.

c3d066d82fccd6d8fa8e6ef3a70d2147d965ddd9: python -B [splitcatch.py](f32-imported-handoff/splitcatch.py) passed eight supplemental split recoveries with interim interest and rational dated FV. Sixteen second-payment ±1 cent changes rejected silently. F28/F32 open. Next: delayed second installment with intervening interest.

5c44dfa9525524b20bd681333de18f04b907364e: python -B [delaycatch.py](f32-imported-handoff/delaycatch.py) passed eight supplemental delayed recoveries with two intervening interest postings against rational dated FV; eight obsolete quotes and eight one-cent excess payments rejected without stdout. F28/F32 open. Next: partial prepayment during the delay.

6c28f03fbffbb023f2c29a774d1a166516bca916: [prepaydelay.py](f32-imported-handoff/prepaydelay.py) passed eight supplemental recoveries with a one-cent interim prepayment, rational dated FV and cent-rounded closing balances. Sixteen erroneous payments rejected without stdout. Run with python -B. F28/F32 open. Next: check the actual lab entry points for a common file-input contract.

ba4f14ff59cb318af51d11377df2246d58f036a4: [Exact listing CLI probe](f32-imported-handoff/entrypoints.py), python -B: both default executions passed. Given the same tied-schedule.json path, §2.12 ignored it (unchanged stdout); §10.10 unittest treated it as a test selector and failed. Neither implements a shared schedule CLI. F28/F32 open. Next: specify the adapter boundary for scenario records versus dated cash flows before changing any lab interface.

bc790596e051274a2c9e14ea0a48dc0e5b52cf2b: [Scenario-to-flow contract](f32-imported-handoff/scenario_flows.py), python -B: exact §2.12 and §10.10 listings, supplemental mapping of initial principal at zero and contributions at year end. Four default balances and stopping years (12/10/9/8) verified against rational geometric sums. No file CLI, no extra terminal flow. F28/F32 open. Next: check year-zero and exhausted scenarios against this mapping.

bacbe6403741b50d7083137ec39009f1690cb7ff: [Stopping boundary check](f32-imported-handoff/stopping_flows.py), python -B: changed only the §2.12 target literal; unmodified §10.10 FV. Four year-zero targets and four exhausted 20-year horizons agreed with exact rational sums and the expected stopping markers. Supplemental mapping only. F28/F32 open. Next: distinguish a target hit on the final contribution from exhaustion at that same horizon.
Follow-up in the same script: with a one-year horizon the 3% scenario ended at 30,750 in both runs; an equal target reported year 1, while a target one cent higher reported no hit. Next: test a threshold that differs from the displayed rounded balance.

f5a82e8a61b17a99e2a9800db4d59b502accf288: [Displayed threshold](f32-imported-handoff/display_threshold.py), python -B. With only target and horizon literals varied, the §2.12 listing printed 42,772.68 in three cases. Internal balance 42,772.675 met the equal target in year 3 and missed both higher targets. Supplemental fixtures; F28/F32 open. Next: verify the exported result retains the stopping decision when balance is serialized.

b76236c4054c011079fb555d830d43fac2475667: [Threshold export](f32-imported-handoff/display_threshold.py) ran three §2.12 target fixtures and a supplemental reversed-order JSON file round trip. All retained exact Decimal text, integer year or null, and outcome against an independent threshold comparison. No native file interface claimed. F28/F32 open. Next: probe importer rejection of inconsistent year/outcome pairs.

531bb1b4a94cea4d886b3fdb62896e87e9522c59: [Outcome association check](f32-imported-handoff/outcome_pairs.py): six valid slots passed the existing supplemental importer. Eighteen mutations of year alone, outcome alone, or both were rejected, including internally consistent but wrong decisions. Fixture-specific reconciliation; F28/F32 open. Next: verify the actual book-level data interchange requirements against the supplemental schema.

34891b668689b2896ba3a4e215e1006fa50b1519: [Schema boundary probe](f32-imported-handoff/schema_boundary.py) ran the §19.3 JSON listing and supplemental result verifier: both native fixtures accepted and both opposite fixtures rejected. §19.3 requires a five-field USD price observation; the QA result array carries date, scenario identity, slot, rate, target year, balance and outcome. Its date and money fields cannot establish price type or currency. Section guidance on versions and provenance is not a shared schema. F28/F32 open. Next: inspect the actual chapter-19 project input/output contract before proposing a cross-chapter adapter.

658fd10323956529fa601d8bcc6cc4badc949095: [§19.14 project contract](f32-imported-handoff/project19_contract.py): all 12 exact listing tests passed. At the availability cutoff two dated USD prices produced 3/200 return; both byte hashes independently matched. Removing availability from both records was rejected. A scenario ending balance is not an observed close; neither price type nor availability should be invented. F28/F32 open. Next: compare the project output with the Chapter 21 return workflow input.

7904bc393756119a6b2fc062ec76f1a7e9773cbc: [§19.14 to §21.9](f32-imported-handoff/project19_to_returns.py), python -B. Unmodified source functions, supplemental two-interval adapter. Chapter 19 emits decimal text; linked_return rejects text and accepts floats. Prices 100→101.50→100 have zero endpoint return; the two converted returns link to 1.643287312464729e-19, as independently derived from their exact binary fractions. Only contiguous synthetic records for one instrument/price basis tested. F28/F32 open. Next: test rejecting discontinuous or mismatched intervals before linking.

b7914672ae084093d2a88061edeeca26f2cda280: [Interval guard](f32-imported-handoff/interval_link.py) preserved the valid §19.14→§21.9 linked return and rejected four individually processable interval pairs: different instrument, changed boundary close, overlap and gap. Supplemental adapter requires original dated price records; the published return summaries alone do not expose closing prices. F28/F32 open. Next: check availability/revision provenance for the common observation.

92508171ccaa3083913b085ce132bfc57ae94de1: [Shared release](f32-imported-handoff/availability_link.py): initial supplemental guard accepted a shared close released one second later. Comparing the source parser’s normalized availability instant now rejects it; equivalent UTC offsets pass, and availability beyond cutoff fails in the source pipeline. Original continuity regressions passed. Same timestamp is not proof of revision identity; F28/F32 open. Next: reconcile manifests with raw input bytes before chaining.

09d61542b4f2295f0efd8b663c492ee326c463d7: [Manifest chain replay](f32-imported-handoff/manifest_chain.py) reconciles two original §19.14 byte streams, outputs and manifests at one decision time before supplemental linking. Rejected changed input whitespace, changed output bytes, swapped manifest and a valid different-cutoff replay. Byte integrity is not authenticity or independent revision identity. F28/F32 open. Next: inspect the chapter’s revision-selection guidance for point-in-time replay.

4e03565ca49f00aece269793db1cbce9fc907212: [Revision cutoff](f32-imported-handoff/revision_cutoff.py) executed exact §19.13 listing: 12 source tests passed plus 18 additional selections across six row permutations. The prior release remains eligible one second before revised ingestion; equality admits the revision and late arrival of an older publication does not replace it. No assumption of complete history or authoritative vendor sequence. F28/F32 open. Next: determine which selected record fields can be carried to §19.14 without inventing price metadata.

7db59aa63f9cc0e575505c709ba9868e285e4a6b: [Revision-to-price mapping](f32-imported-handoff/revision_price.py) ran the §19.13 selector and §19.14 pipeline with supplemental fixture metadata. Only an explicit observation-date, USD, unadjusted-close contract permits effective date/value to map to observation date/close. Use the later publication/ingestion instant. Two mapped records returned 0.015; six missing/incompatible metadata cases rejected. No native universal adapter; F28/F32 open. Next: validate the transformed rows and raw revision lineage together in replay.

4018cd7775226b10949581fc36458b3e5dcfca5a: [Revision history replay](f32-imported-handoff/revision_replay.py): supplemental replay binds complete raw-history digest separately from §19.14 transformed-input manifest. Changing an ineligible revision changed only history identity; retaining raw bytes and advancing to ingestion changed selected prices and return from 1.5% to 5%. Exact replay at original cutoff matched. Synthetic daily USD closes only; no historical completeness/authenticity guarantee. F28/F32 open. Next: check ambiguous latest revisions are rejected before any transformed result is emitted.

ecc9a079cb8f1dcc7b10b7cb979a48852adffb88: [Tied release replay](f32-imported-handoff/tied_release.py) called the §19.13 selector through the supplemental replay. In both input orders the earlier-ingested revision produced 5% one second before the second ingestion; at equality, equal latest publication times raised ambiguity before the first projection call. Synthetic scope; F28/F32 open. Next: verify replay handles an unavailable observation explicitly rather than attempting to project None.

ad59509c58887de2efdfe14de3e4219ee391800f: [Unavailable observation replay](f32-imported-handoff/unavailable_replay.py). Initial probe raised AssertionError: projection attempted. Supplemental replay now rejects absent selections before transforming any row. Both incomplete cutoffs rejected and cutoff equality produced the original eligible output; tied-release regression passed. F28/F32 open. Next: review revision-history decoding and duplicate fields before selection.

27fb4584ca6554fdf3818226eab15fb448284560: [Duplicate revision fields](f32-imported-handoff/duplicate_revision.py): initial probe reached selection after default JSON decoding discarded the first value. Supplemental replay now uses the §19.14 duplicate-key hook. Four duplicate publication/value fields in eligible or excluded rows rejected before selection; valid replay and missing-observation regression passed. F28/F32 open. Next: verify revision history accepts only the documented raw encoding and top-level collection.

ec4eae4fb6d59b8fad3f8952408abd6c49d8efc7: [Replay wire boundary](f32-imported-handoff/replay_wire.py). Initial UTF-16 probe reached selection. Supplemental replay now decodes original UTF-8 bytes explicitly and requires an array. Eight unsupported encodings/types/shapes rejected before selection, original bytes replayed; duplicate-field regression passed. F28/F32 open. Next: review handling of malformed individual revision records in mixed histories.

b78d1543fb98a564850f02d361c54018546a3f8a: [Mixed revision records](f32-imported-handoff/mixed_revision.py) tested null values, malformed timestamps and unexpected fields alongside valid history, before/after valid rows and using eligible or future source records. All 12 stopped before projection; reversing clean history preserved transformed prices, output and pipeline manifest. Supplemental replay of §19.13/14; F28/F32 open. Next: audit failure diagnostics against the Chapter 19 lab instructions.
Diagnostic follow-up: asserted the exact schema, string-field and missing-offset errors, including §19.13 lab step 8. The pre-projection sentinel checks §19.14’s no-partial-result exercise within the supplemental replay only. Next: review §19.14 lab step 12 sink key and retry design separately from source execution.

760aa744d2b7dae5d9d0428d57afb0e8f65bd9b2: [Sink retry design](f32-imported-handoff/sink_retry.py) models §19.14 step 12 using actual pipeline output. Key: schema, decision instant, instrument, price basis/currency and date interval. Validate first; atomically insert or compare stored output and lineage. Retrying after a lost acknowledgement preserved one entry; changed raw bytes, changed close and unavailable input left it unchanged. This is a single-process in-memory illustration, not a database/concurrency guarantee. F28/F32 open. Next: compare the project’s text on retries with its manifest/versioning guidance.

84b5ee5a5e66de66ed9b177b3cc02158ef29857c: [§19.14 retry and provenance check](f32-imported-handoff/sink_retry.py): the initial supplemental sink accepted a changed python_version with identical bytes and key. Comparing the entire manifest now rejects changes to Python version, decimal precision or rounding without mutating state; reordered fields replay successfully. The manuscript distinguishes schema from code revision. The exact listing's 12 tests and the existing return/hash/availability checks passed separately. No real sink, dependency capture or platform test. F28/F32 remain open. Next: check how a provider correction is identified when event dates and cutoff are unchanged.

f369f33fec805e8d9d7cc88dd4e60ea6d37bdef7: [Provider correction](f32-imported-handoff/provider_correction.py). At one cutoff the supplied original and corrected pairs returned 3/200 and 1/50; only input/output hashes distinguished the manifests. A cutoff before correction availability rejected it. The listing checks supplied vintages; provider revision identity and historical selection are absent. Its 12 source tests passed separately. F28/F32 open. Next: test ambiguous competing revisions in a supplemental as-of selection design.

de5feb31648e9dbd5e00146fe5d7aa67020b931b: [As-of tie policy](f32-imported-handoff/asof_ties.py). Supplemental single-provider, single-observation selector: latest eligible instant wins, exact duplicate rows replay, differing rows tied at the latest instant reject in every tested order. Passing selected inputs through the exact chapter listing returned 3/200 and 1/50 at the original and corrected cutoffs; 12 listing tests also passed. No real provider selection or persistence. F28/F32 open. Next: test separating revision groups across instruments and dates.

7f827c6447c6bd3083dce58b44a3974acdcf62f2: [Grouped revisions](f32-imported-handoff/asof_groups.py). Supplemental single-provider grouping by instrument, currency, price type and observation date kept four groups separate. In both input orders the exact pipeline returned 3/200 then 1/20 for the corrected instrument, and -1/20 at both cutoffs for the other. Eight comparisons plus the existing 12 listing tests passed. No provider integration; F28/F32 open. Next: validate handling of an unavailable observation in one group while another pair is eligible.

742fbb7280a936770f96d5de1ccaa5dafd58e7b6: [Unavailable observation](f32-imported-handoff/asof_unavailable.py). Supplemental group isolation plus exact pipeline: A returned 3/200 at both cutoffs, B was explicitly unavailable at the first cutoff and returned -3/100 at its availability instant. Both processing orders passed, as did the 12 listing tests. No production integration. F28/F32 open. Next: distinguish missing eligibility from invalid data in the group error policy.

4cbf32612a7becdf1df5828dfca38ae1ae0a7062: [Group error policy](f32-imported-handoff/asof_errors.py). Supplemental selection now signals no eligible revision with a distinct exception. Empty and future-only groups were skipped; invalid timestamp, malformed eligible close and ambiguous tie propagated errors. Exact listing’s 12 tests and the prior group-isolation regression passed. No provider integration. F28/F32 remain open. Next: document validation order for malformed future data.

446b44d889a5adcf335ce1cf3b4b63d65043af30: [Future payload validation order](f32-imported-handoff/asof_future.py). In this supplemental decision-time policy, availability timestamps must parse before selection; price validity is checked by the exact listing for the selected pair. Both input orders retained 3/200 before a malformed correction became available and rejected it at equality; unparseable availability rejected. This is not ingestion-wide quality control. The listing’s 12 tests passed separately. F28/F32 open. Next: compare the chapter’s raw-input digest with the selector’s reconstructed JSON lineage.

e19034931f5a37ded046da5cd4511557862310cf: [Snapshot and selected-pair digests](f32-imported-handoff/asof_lineage.py). Original input whitespace and future-price changes produced three distinct source hashes but identical selected-pair and output hashes at the cutoff (return 3/200). Exact listing hashes its supplied pair, not the upstream snapshot. Supplemental selector must retain snapshot lineage separately; no archival or provider guarantee. Listing’s 12 tests passed. F28/F32 open. Next: test replay from retained snapshot bytes and a declared selection policy.

156c1fb2106169b3676cf572ec4e334e82481fcc: [Retained snapshot replay](f32-imported-handoff/asof_replay.py) uses adjacent JSON fixture and two receipts. Named supplemental selector plus exact listing reproduced both pair/output hashes and independently expected returns 3/200 and 1/50. Six changed snapshot, policy or output cases rejected. Listing’s 12 tests passed. Controlled fixture only; hashes do not authenticate the provider. F28/F32 open. Next: check the first-base positional prerequisite against reordered snapshot records.

568c6c3bea4389fa9d7870168583e3319fcb55f2: [First-base layout](f32-imported-handoff/replay_order.py). Rebound only the snapshot digest to isolate ordering from byte identity. Misplaced base initially reached the downstream increasing-dates error; supplemental replay now checks one base date followed by revisions of one later date before selection. All six permutations at both cutoffs: four valid replays and eight explicit layout rejections. Original receipt regressions and 12 listing tests passed. Fixture-specific; F28/F32 open. Next: check the single-instrument prerequisite across unselected revisions.

5c61ffa3d677df8ff3229b2988b33b109c922433: [Series identity](f32-imported-handoff/replay_identity.py). Rebinding only the snapshot digest exposed acceptance of a foreign instrument in an unused revision. The supplemental replay now checks instrument, currency and price type across the entire fixture before selection. Six mismatches (superseded and future rows) rejected; original receipts, layout checks and 12 listing tests passed. Fixture only; F28/F32 open. Next: test schema errors in replay identity fields.

9b3aba6aed27e38c70ca7006c84e243556fe2282: [Replay key schema](f32-imported-handoff/replay_key_schema.py). Missing instrument originally leaked KeyError. Supplemental replay now rejects absent, non-string and blank identity fields before comparing price series. All 27 mutations across base and revisions rejected; series mismatch, receipt regressions and 12 listing tests passed. Fixture only; F28/F32 open. Next: check malformed snapshot container and observation-date layout errors.

cdc3d07a385758940f70073d0398de663ada85e7: [Snapshot layout schema](f32-imported-handoff/replay_layout_schema.py). Null payload originally leaked TypeError on unpacking. Supplemental replay now checks list length, row mappings and parseable dates before selection. Six malformed containers/rows and six missing, mistyped or impossible dates rejected; order and receipt regressions and 12 listing tests passed. Fixture only; F28/F32 open. Next: compare accepted date spellings with the source parser.

cfc1712344ce6fa6b9a782f98f223fa9c85edcaa: [Observation-date spelling](f32-imported-handoff/replay_date_spelling.py). Chapter 19 requires exact YYYY-MM-DD. The exact listing rejected a compact date, but supplemental replay accepted it on an unused future revision. Replay now checks canonical spelling before grouping; compact and ISO week spellings rejected by both. Original receipts, layout-schema regression and 12 listing tests passed. F28/F32 open. Next: check duplicate JSON keys during replay decoding against the strict chapter loader.

59d3b13cfb0af2f44c32a6d253101f5c71d953f7: [Duplicate names](f32-imported-handoff/replay_duplicate.py). Original replay discarded the first close in a duplicated pair while the exact listing rejected it. Use the listing’s strict JSON hooks before selection. Duplicates in base, eligible and future rows rejected by both paths; existing layout, receipt and 12 listing tests passed. Supplemental replay only; F28/F32 open. Next: verify invalid UTF-8 and nonstandard JSON constants, including unused rows.

46a75b12dc8611a8949336cc156aec28974c78e2: [Snapshot encoding](f32-imported-handoff/replay_encoding.py). Both paths rejected invalid UTF-8, but replay exposed the codec-specific message rather than the listing’s decoding error. Aligned the supplemental decoder; invalid UTF-8 and NaN/Infinity/-Infinity in a future row now match the exact listing’s diagnostics before selection. Duplicate-key, receipt and 12 listing tests passed. F28/F32 open. Next: review receipt validation and replay assumptions for missing metadata.

ec771cd07e8f04b52d4e181009a6544fe5bf7511: [Receipt prerequisites](f32-imported-handoff/replay_receipt_schema.py). A null receipt originally leaked TypeError on policy lookup. Supplemental replay now checks required metadata before selection: nonblank policy/cutoff and three lowercase hexadecimal SHA-256 fields. All 24 malformed receipts rejected; two retained receipts reproduced 3/200 and 1/50; prior tampering/encoding and 12 listing tests passed. This checks structure and consistency, not provider authenticity. F28/F32 open. Four alternative timestamp spellings (including next-day offsets) replayed unchanged; four invalid or offset-free cutoffs rejected. Next: reconcile the receipt’s selection policy with code-revision provenance.

b6fdf8a54260e066e7ef3d520dbd82a5bc429cef: [Selector source pin](f32-imported-handoff/replay_policy_code.py). Replay initially accepted an absent or arbitrary selector hash with the expected policy label. Both fixture receipts now bind the SHA-256 of asof_ties.py. Four absent/mismatched pin cases rejected; original returns 3/200 and 1/50, receipt-schema checks and 12 listing tests passed. This pins the selector module only, not its dependencies or provider identity. F28/F32 open. Next: identify the executed chapter listing separately from the selector.

5c643440666914be205d0537456cb8fa52057468: [Listing source pin](f32-imported-handoff/replay_listing_code.py). Replay initially accepted a missing listing hash. Receipts now separately bind the UTF-8 source text compiled from the chapter fence, apart from the selector module. Four absent/substituted listing cases rejected; original returns 3/200 and 1/50, selector pin regressions and 12 source tests passed. This is a replay consistency check, not pre-execution authentication or a complete environment pin. F28/F32 open. Next: reconcile runtime and decimal settings with retained replay evidence.

824ecc420d6acb679d05679b1d8fd7a809c95dbe: [Replay environment reconciliation](f32-imported-handoff/replay_environment.py). Output-only replay previously offered no environment comparison. Supplemental receipts now record Python version, decimal precision and rounding; optional strict comparison uses the exact listing’s returned manifest. At ambient precision 3/ROUND_DOWN both retained returns still matched 3/200 and 1/50; six environment substitutions rejected, valid receipts and 12 source tests passed. No complete dependency or platform claim. F28/F32 open. Next: compare retained record count and decision timestamp to replay manifest.

113f4cd416a7b6c008b9117a95704786a7e477a5: [Decision metadata](f32-imported-handoff/replay_decision.py). The supplemental replay originally accepted a receipt claiming three rows for a two-row pipeline input. Both fixture receipts now require an integer selected-record count and the exact canonical decision_utc from the listing manifest. Two next-day offset cutoffs reproduced 3/200 and 1/50; six changed count/type/instant cases rejected. Prior receipt-schema checks and 12 source tests passed. F28/F32 open. Next: reconcile schema-version metadata with replay evidence.

9f2c1055d595eccdd7d5d71135ae54516263e568: [Manifest schema revision](f32-imported-handoff/replay_schema_version.py). Supplemental replay accepted an absent schema version. Both receipts now require a strict integer equal to the executed listing’s manifest version. Ten missing, wrong-type or unknown versions rejected; original returns, decision metadata checks and 12 listing tests passed. F28/F32 open. Next: reconcile all retained receipt and manifest fields in a single documented replay contract.

b7006a8a8f9a3d7f1b99b71cf97fb21dddd483d9: [Receipt contract](f32-imported-handoff/receipt-contract.md) maps every retained field and separates optional environment equality from default replay. [Fixture check](f32-imported-handoff/receipt_fields.py) independently selected rows at each cutoff and matched all eight emitted manifest fields, both byte hashes and expected returns; 12 listing tests passed. Fixture consistency only. F28/F32 open. Next: audit the F32 integration handoff against its unresolved acceptance criteria beyond the receipt fixture.

184c3c4b80b16843f350c368c25f9c44348c2e6a: [F32 scope audit and runnable range probe](f32-imported-handoff/f32-scope.md). Exact §19.14 output retained 1e-330, but supplemental linkage silently converted it to zero. Adapter now rejects that transfer; 1e-300, prior continuity/availability checks and 12 listing tests passed. F28/F32 remain open. Next: reconcile near-total-loss returns that round to -1 at the consumer boundary.

At 693b8c8bfd20aea0177f8d741494ca3265c62ded the [near-total-loss probe](f32-imported-handoff/near_loss.py) exposed a false total loss in the supplemental adapter. From a close of 1 to 1e-17, §19.14 retained the exact return but binary64 rounded it to -1; at 1e-30 the producer already rounded it. Both transfers now raise; 1e-15 transfers. [Failure](f32-imported-handoff/near-loss-before.txt) / [rerun and range regression](f32-imported-handoff/near-loss-after.txt). No listing change; F28 and F32 remain open. Next: test cumulative wealth loss across individually representable intervals.

0bcc1f5: [Cumulative-loss probe](f32-imported-handoff/chain_loss.py). Exact remaining wealth 2^-52 transferred; 2^-54 correctly rejected by §21.9 despite both individual rates being representable. Initial probe expected the wrong exception message; before/after logs retained alongside probe. No listing or adapter fix needed. F28/F32 open. Next: cumulative gain overflow across representable intervals.

baa4aaec: [Two-interval gain boundary](f32-imported-handoff/chain_gain.py), [execution](f32-imported-handoff/chain-gain.txt). Exact represented-rate compounding matched the finite control and predicted overflow for two factors near 1e155. No listing fix. F28/F32 open; next check mixed gain/loss ordering and intermediate overflow.

3c868ba4: [Mixed-order chain](f32-imported-handoff/mixed_chain.py), [execution](f32-imported-handoff/mixed-chain.txt). Both orders matched exact represented-factor compounding through supplemental linkage despite naive prefix overflow in one. F28/F32 open. Next: reconcile imported return receipts with source availability at the exact decision cutoff.

e23e043: [Cutoff replay](f32-imported-handoff/cutoff_receipt.py), [results](f32-imported-handoff/cutoff-receipt.txt). Independent pair digests and rational returns agreed at cutoff minus one second, equality and plus one second under an equivalent offset decision. Supplemental single-provider policy only. F28/F32 open; a separately delayed base row was rejected by the chapter pipeline before digest reconciliation. Next: check whether decimal context changes affect receipt replay under the default environment policy.

f4b4c23: [Caller decimal settings](f32-imported-handoff/caller_decimal.py), [output](f32-imported-handoff/caller-decimal.txt). Both fixture receipts replayed at precision one with opposite directed rounding and an inexact trap; caller flags stayed clear. Default replay only, not general environment equivalence. F28/F32 open. Next: test a nonterminating return receipt under the same settings.

1580deb3: [Repeating-return replay](f32-imported-handoff/repeating_receipt.py), [results](f32-imported-handoff/repeating-receipt.txt). Four synthetic replays matched integer-derived 28-digit reports for 1/3 and 2/3; opposite caller rounding modes, precision one, and trapped Inexact did not alter output or flags. F28/F32 remain open. Next: exact halfway rounding with alternating last retained digit parity.

22586b1c: [Signed exact halfway receipt cases](f32-imported-handoff/half_even_receipt.py), [results](f32-imported-handoff/half-even-receipt.txt). Four replays matched integer parity oracles after the exact chapter listing produced the output. F28/F32 remain open. Next: distinguish exact midpoint from its adjacent decimal inputs.

ee5fb615: [Midpoint neighbors](f32-imported-handoff/midpoint_neighbors.py), [results](f32-imported-handoff/midpoint-neighbors.txt). Twelve signed cases on a 29-digit input grid distinguish strict neighbors from ties at both parities. F28/F32 open. Next: reconcile signed rounding across a power-of-ten carry boundary.

86433f1a: [Signed carry probe](f32-imported-handoff/carry_receipt.py), [results](f32-imported-handoff/carry-receipt.txt). Six cases match integer rounding at the carry into unit magnitude. Negative cases at/above the tie report total loss despite positive close; earlier adapter rejection remains necessary. Next: check carry receipts through the adapter end to end. F28/F32 open.

2cff8e80: [Carry handoff](f32-imported-handoff/carry_handoff.py), [execution](f32-imported-handoff/carry-handoff.txt). Replayed six receipts and separately sent the same price pairs through the interval adapter: three gains transferred as +1; three positive-wealth losses rejected (including the decimal neighbor that only rounds to -1 in binary64). F28/F32 open. Next: review receipt-to-consumer provenance binding beyond same-pair execution.

3012f151: [One-receipt consumer binding](f32-imported-handoff/consumer_binding.py), [results](f32-imported-handoff/consumer-binding.txt). Supplemental wrapper passes replayed output into §21.9 and returns its canonical receipt digest. Byte-distinct snapshots with equal returns retained distinct identities, swapped receipts rejected, key reordering stable. Not authenticity or multi-interval continuity. F28/F32 open. Next: bind ordered receipt identities to a contiguous multi-interval chain.

6dfa3827: [Ordered two-row receipt chain](f32-imported-handoff/receipt_chain.py), [initial exact-endpoint assertion](f32-imported-handoff/receipt-chain-before.txt), [rerun](f32-imported-handoff/receipt-chain.txt). Supplemental wrapper replays each receipt and calls the §21.9 consumer. The decimal endpoint return is zero; binary64 −0.2 is below −1/5 by 1/(5·2^54), so multiplying its gross factor by 5/4 produces a linked return of −2^-56. Three broken chains rejected. F28/F32 open; next: bind selected boundaries across revision-bearing snapshots.

d98648cd: [Revision-chain probe](f32-imported-handoff/revision_chain.py), [execution](f32-imported-handoff/revision-chain.txt). Supplemental wrapper uses replay and the source consumer. Two decision cutoffs selected distinct boundary revisions; both correct links matched 103/100−1 within 1e-16, both stale/future substitutions rejected. Single fixture only. Next: enforce decision-time ordering across receipts. F28/F32 remain open.

e902e5a1: [Decision-order test](f32-imported-handoff/decision_order.py), [before](f32-imported-handoff/decision-before.txt), [after](f32-imported-handoff/decision-after.txt). Supplemental selected-chain wrapper now rejects a decreasing replay-verified decision instant; equal and increasing instants yield the expected endpoint. Previous revision tests passed. F28/F32 open. Next: exercise the documented handoff as a learner without QA-only imports.

744557b8: [Clean-directory exercise](f32-imported-handoff/learner_handoff.py), [output](f32-imported-handoff/learner-handoff.txt). Copied unmodified §19.14 and §21.9 listings into two modules; supplemental bridge decoded producer JSON, converted text to float and passed it to the consumer without importing QA helpers. Both matched 3/200. Single interval only; next: put these steps and representation limits in the learner-facing lab. F28/F32 open.

d933ee1f: §21.9 lab now includes the one-interval bridge and decimal/binary limits. [Runner](f32-imported-handoff/learner_handoff.py) executed all three manuscript listings from an empty directory; [result](f32-imported-handoff/documented-handoff.txt). Next: check the packaged import route in the assembled teaching project. F28/F32 open.

e723ec5f: [Package handoff](f32-imported-handoff/package_handoff.py), [execution](f32-imported-handoff/package-handoff.txt). Assembled the five manuscript modules and public initializer in a temporary src tree. Changed only the bridge import to financial_toolkit; source pipeline and exported consumer reproduced 3/200. Source-layout check, not wheel installation. Next: run this bridge against the installed wheel outside its source tree. F28/F32 open.

b8b767b0: [Installed-wheel handoff](f32-imported-handoff/wheel_handoff.py), [execution](f32-imported-handoff/wheel-handoff.txt). Built the manuscript scaffold offline, installed into a fresh environment, hid src and checked the public module resolved under the consumer prefix. The one-interval producer/consumer matched 3/200. Single Linux environment; F28/F32 open. Next: check the packaged bridge with two contiguous intervals and compare with the price endpoint.

eba3253e: [Two-interval wheel check](f32-imported-handoff/wheel_two_intervals.py) via [wheel runner](f32-imported-handoff/wheel_handoff.py), [execution](f32-imported-handoff/wheel-two-intervals.txt). One fixture, two shared-boundary producer calls; installed consumer agreed with exact multiplication of represented rates, while the price endpoint gave zero. F28/F32 open. Next: verify the learner-facing bridge rejects a positive-wealth loss rounded to total loss.

68529ce9: [Loss guard probe](f32-imported-handoff/wheel_loss_guard.py) and [wheel execution](f32-imported-handoff/wheel-loss-guard.txt). A fall from 10^18 to 1 was linked as total loss by the previous conversion. The revised §21.9 positive-price bridge rejects that conversion; ordinary and two-interval regressions passed. F28/F32 open. Next: check producer rounding to zero before the bridge receives a tiny nonzero change.

db1345cd: [Tiny producer changes](f32-imported-handoff/tiny_change.py), [results](f32-imported-handoff/tiny-change.txt). Exact §19.14 listing retained signed one-unit changes and unchanged controls at bases 10^28, 10^40 and 10^324. At the last scale the nonzero decimal survived production but conversion rounded to signed binary zero. Next: exercise both signs through the documented installed-wheel conversion guard. F28/F32 open.

4ee7b148: [Signed underflow controls](f32-imported-handoff/wheel_loss_guard.py) via [installed-wheel runner](f32-imported-handoff/wheel_handoff.py), [results](f32-imported-handoff/wheel-underflow.txt). With base 10^324, the documented bridge rejected both unit changes that would round to zero; unchanged and ±5-unit controls linked to zero and signed minimum subnormals respectively. Producer and package listings unchanged. Next: check the half-minimum-subnormal tie and neighboring prices. F28/F32 open.

49708e31: [Price-to-binary halfway experiment](f32-imported-handoff/wheel_loss_guard.py), [wheel execution](f32-imported-handoff/wheel-halfway.txt). At each sign three different price pairs below, at and above half the smallest subnormal produced identical 28-digit reports. Guard rejected all six; direct price rounding would preserve the outer pair. Next: document why preserving that distinction requires original prices. F28/F32 open.

004fdc9f: §21.9 now distinguishes rounding the reported rate from rounding the original price ratio. [Installed-wheel replay](f32-imported-handoff/original-price-replay.txt) verified the six boundary cases supporting the explanation. Next: verify the documented original-price expression with asymmetric decimal price strings. F28/F32 open.

1fdffa69: [Inline expression check](f32-imported-handoff/original_strings.py), [results](f32-imported-handoff/original-strings.txt). Four validated-input examples matched common-tick integer expectations: gain, reversed loss, equal values with different formatting and a cent beyond binary64 integer precision. This checks the expression, not the producer. Next: reconcile these fixtures with §19.14 reporting precision. F28/F32 open.

5c30d2db: [Producer report reconciliation](f32-imported-handoff/price_report.py), [output](f32-imported-handoff/price-report.txt). Four asymmetric price fixtures matched rational rounding to the nearest even integer multiple of the 28-digit reporting unit. Next: validate a true decimal halfway tie using both even and odd retained coefficients. F28/F32 open.

9e00837e: [Exact decimal ties](f32-imported-handoff/decimal_ties.py), [output](f32-imported-handoff/decimal-ties.txt). Twelve signed cases use integer prices and independently select the retained coefficient by the discarded digit and parity. All midpoint and neighbor reports matched. Next: verify the rounding carry across a decimal decade in the published producer. F28/F32 open.

7cbfdf04: [Decimal carry](f32-imported-handoff/decimal_carry.py), [output](f32-imported-handoff/decimal-carry.txt). Eight signed price fixtures around 0.1 verify carry from an odd all-nines coefficient at the halfway price and the exact endpoint. Next: check the wider decimal spacing immediately above the decade. F28/F32 open.

d6a9449e: [Spacing beyond the decade](f32-imported-handoff/decimal_spacing.py), [output](f32-imported-handoff/decimal-spacing.txt). Twelve signed price fixtures verified the wider 100-tick spacing above magnitude 0.1, including the first two halfway prices. Next: reconcile the lab explanation of the 28-digit report with these adjacent-decade examples. F28/F32 open.

c43548f7: §21.9 lab now explains unequal spacing on either side of 0.1 and the first upper tie. [Exact-source replay](f32-imported-handoff/lab-decimal-spacing.txt): eight carry and twelve upper-spacing cases, single environment. Next: review the producer lab for consistent terminology about precision and decimal places. F28/F32 open.

411f8ec6: §19.14 producer now specifies 28 significant digits rather than a fixed number of fractional places. [Price-report replay](f32-imported-handoff/producer-precision.txt) checked four exact-source reports against integer-tick expectations. Next: reconcile the lab’s environment-manifest description with fields emitted by the listing. F28/F32 open.

1984f0c8: Executed the §19.14 reference listing on Python 3.12.16: 12 unittest methods passed. The example emitted schema_version, input_sha256, output_sha256, decision_utc, decimal_precision, rounding, python_version and record_count (2); no OS or dependency inventory. Lab step 3 now distinguishes those fields. Replay: save the reference listing as instructed and run it. Next: check output digest against retained emitted bytes. F28/F32 open.

c6af42d892dc90261bf432a79ae27dca9c18db31: [Retained-byte replay](f32-imported-handoff/check_manifest_bytes.py) verified 147 bytes against the example manifest (SHA-256 d3411b63b7bbb697e8207bf7aaac27d1881c2029362774f2265d7bfc880a884a); adding the display newline changed the digest. Lab now specifies binary retention. Single local replay; F28/F32 remain open. Next: check whether input digest tracks semantically identical but byte-distinct valid inputs.

e7439a798841e13f57f05c38f306aa3404dffdcc: [Input identity replay](f32-imported-handoff/check_input_identity.py) executed §19.14 on the original 323 bytes and a 408-byte pretty-printed, key-sorted equivalent. Only input_sha256 changed; output bytes matched and both returns were 0.015. Single local execution environment; F28/F32 remain open. Next: check whether equivalent UTC cutoff spellings normalize to the same manifest and eligibility decision.

c650509e9f1f579c312d28d6e5b558590e684ba2: [Cutoff equivalence replay](f32-imported-handoff/check_cutoff_equivalence.py): three spellings at the second availability instant (including next local calendar day) gave identical payload/manifest and .015 return. Two spellings one microsecond earlier rejected the batch. Single-environment exact listing; F28/F32 remain open. Next: compare producer and consumer handling of the canonical cutoff in a shared fixture.

de0eaa7a061c0c68a1c8cec08766989beb2ad684: [Shared cutoff handoff](f32-imported-handoff/check_cutoff_handoff.py) ran §19.14 and §21.9 source listings with a supplemental adapter. Two equivalent eligible instants produced the canonical UTC timestamp and consumer return 3/200 (binary float); one microsecond earlier, producer rejection prevented a consumer call. Consumer itself takes rates, not a clock. F28/F32 open. Next: test atomic rejection of a multi-interval chain containing one unavailable observation.

fe2f4b182ce81af11bda21c6243c4d3892a42099: [Two-interval cutoff replay](f32-imported-handoff/check_chain_cutoff.py): exact §19.14/§21.9 listings, supplemental adapter. For closes 100, 101.50, 104 the third observation unavailable by one microsecond prevented any consumer call despite the eligible first pair. At availability the consumer linked both rates once, within 1e-15 of 104/100−1. No sink or transaction tested. F28/F32 open. Next: review whether the learner-facing bridge documents this all-interval validation prerequisite.

1e1c36d97d38c02c341dc0a1510813f3b1c0b0b5: §21.9 now instructs learners to validate every adjacent pair at one cutoff before linking; an eligible prefix is not the requested period. [Scoped rerun](f32-imported-handoff/check_chain_cutoff.py): early chain rejected before linking; eligible chain returned 4% within 1e-15. Source listings with supplemental adapter; no platform or transaction claim. F28/F32 open. Next: check shared-boundary observation identity across successive interval inputs.

84f8fe87f43bbf9a2297b644a082c109cb497349: [Boundary identity replay](f32-imported-handoff/check_boundary_identity.py): identical shared record gives 4%; independently valid same-date pairs with inconsistent closes give 5.56% when linked without checking. The supplemental guard rejects the mismatch; §21.9 now states the prerequisite. Single environment; F28/F32 open. Next: check metadata-only shared-boundary changes with unchanged close.

66147f8bec390110c34d32dbbf46d31e75facae5: [Boundary metadata replay](f32-imported-handoff/check_boundary_identity.py) changed only the shared record’s availability time; both intervals still eligible and the unchecked chain still returned 4%, but the supplemental identity guard rejected it. §21.9 explains why endpoint arithmetic cannot verify source identity. Next: distinguish exact source identity from equivalent timestamp encodings in the handoff instructions. F28/F32 open.

4c4843204fe1ad9e88712d268ae48dac8a72d62f: [Boundary identity replay](f32-imported-handoff/check_boundary_identity.py): equivalent Z and -05:00 instants both eligible; strict decoded-field adapter rejected substitution while reordered JSON passed. §21.9 now identifies the identity policy. Exact listings plus supplemental adapter, one environment. Next: check learner handoff instructions against actual input ordering when interval records arrive reversed. F28/F32 open.

2dbaf97d06c8af955cf3d834e15067abc6f27d32: [Ordering replay](f32-imported-handoff/check_boundary_identity.py): reversing either pair was rejected by the §19.14 listing. Swapping internally valid intervals still gave 4% unchecked but failed the supplemental continuity guard. §21.9 now states both ordering requirements. Next: review gaps between nonconsecutive observation dates versus discontinuity between interval boundaries. F28/F32 open.

be6abf7bd43ac1618b7c612e883216371408d21b: [Holding-period replay](f32-imported-handoff/check_boundary_identity.py): a Jan 2–6 interval linked through Jan 6 gave 4%; leaving Jan 5–6 uncovered also gave 4% unchecked when boundary closes matched, but the supplemental join guard rejected it. §21.9 distinguishes continuity from calendar frequency. Single environment; F28/F32 open. Next: audit the handoff against the test suite’s documented input-count limit.

53ea28351a1bb80356817135ebf674ac89d312d3: [Period-limit replay](f32-imported-handoff/check_period_limit.py): contiguous source-produced rates from 10,001 observations gave 10,000 periods and a 25% endpoint; the 10,001st rate raised the documented period-limit ValueError. §21.9 now distinguishes observation and rate counts. Supplemental assembly, one environment. Next: examine the lower observation-count boundary of the same handoff. F28/F32 open.

ebebf362046dad14a020b8f1604d9a5774cd1db0: [Lower count boundary](f32-imported-handoff/check_period_limit.py): exact producer rejected zero/one observations; exact consumer rejected empty rates. A valid pair with unchanged close linked to zero. §21.9 distinguishes missing from flat performance. Supplemental assembly, one environment. Next: check the learner exercise’s treatment of duplicate dates with different availability times. F28/F32 open.

f509c3b6d9cf987c1d0eeb46e8aaa425636dbb4b: [Revision-date replay](f32-imported-handoff/check_period_limit.py): same-date prices 100 and 125 with different eligible availability times rejected in both orders. Changing only the second observation date produced 25%. §21.9 clarifies the producer does not select a revision. Single environment. Next: audit the worked answer on revisions against the explicitly supplied-pair contract. F28/F32 open.

63c7ef1bc9b7384613679a98354bf75f6317a005: [Supplied release replay](f32-imported-handoff/check_period_limit.py): same start/end dates and cutoff, two separately supplied eligible end releases returned 10% and 25%. §19.14 answer 28 now explains why selection is upstream. One environment. Next: check the manifest/provenance worked answer against the two release runs. F28/F32 open.

866038a73aa6e99a555d989f7804b618b86dd92a: [Release manifest replay](f32-imported-handoff/check_period_limit.py): recomputed both byte digests for each 10%/25% run. Only input_sha256 and output_sha256 differed. §19.14 answer 29 distinguishes byte identity from provider and selection provenance. Single environment. Next: review the recovery exercise’s conflict policy when input releases differ but output is identical. F28/F32 open.

ae0e024eccb6cec51d0dc476a40714d16236e2b2: [Retry inputs replay](f32-imported-handoff/check_period_limit.py): an exact replay matched both output and manifest. A later availability timestamp with unchanged close produced identical output but changed input_sha256 alone. §19.14 now explains the conflict for an existing key under its proposed policy. Source computation plus design review; no sink executed. Next: review the recovery exercise’s key choice and overwrite semantics. F28/F32 open.

1f76bcfc30c01cf6c283ae25bc89ba63cb3fd5af: [Logical-key replay](f32-imported-handoff/check_period_limit.py): source output/manifest supplied to a supplemental sequential store. Insert, identical retry and reissue yielded inserted, unchanged, conflict; original record retained. §19.14 exercise 12 distinguishes logical keys from version identifiers. No sink concurrency or persistence tested. Next: review atomic publication of output and manifest under interrupted retries. F28/F32 open.

73e6eecfa02c6ee218509052f4fc04d0371f7233: [Interrupted publication replay](f32-imported-handoff/check_period_limit.py): exact producer output/manifest in a supplemental temporary SQLite database. Closing before commit after output insertion left both tables empty; retry committed both and reopening matched both artifacts after simulated acknowledgement loss. Local sequential connection-close test, not process/power failure or concurrent writers. Next: check two-writer conflict handling with fresh reads. F28/F32 open.

8644adcca53a99536d46bfc3b5c495d606f041d4: [Two-connection retry replay](f32-imported-handoff/check_period_limit.py): initially absent key, overlapping BEGIN IMMEDIATE returned SQLITE_BUSY, then fresh transactions classified reissue as conflict and exact replay as unchanged; one row retained. Supplemental local SQLite exercise using actual producer results, not load or crash testing. Next: audit recovery prompts against the retained manifest and output verification steps. F28/F32 open.

aeb4774e50fb2fdb662422cdce0b89f473e6fdd1: [Recovery verification replay](f32-imported-handoff/check_period_limit.py): source artifacts and supplemental classifier distinguished an altered output byte stream, an internally consistent reissue, and an identical retry. Exercise 12 now requires verification of stored bytes followed by comparison of the complete pair. Next: audit recovery instructions for a missing member of the stored pair. F28/F32 open.

4ec941b408a68f65fdfc97a2157abfa7fb0de159: [Missing-artifact replay](f32-imported-handoff/check_period_limit.py): supplemental SQLite fixture seeded output-only and manifest-only rows from source artifacts. Independent lookups in one statement classified both as incomplete and a third key as absent. Exercise 12 explains why a join alone is insufficient. No torn transaction or power failure simulated. Next: audit malformed retained manifest handling. F28/F32 open.

80fac9ab5906af27b8507c2b506843383c503850: [Malformed-manifest replay](f32-imported-handoff/check_period_limit.py) passed: supplemental reader rejected six JSON/shape/digest cases and accepted the matching control from the executed Chapter 19 listing. No sink or platform acceptance; F28/F32 remain open. Next: distinguish duplicate retained JSON keys from ordinary replay.

16d21bc57690545c301b69f21681ad746faf65a1: [Duplicate-field replay](f32-imported-handoff/check_period_limit.py): initial AssertionError: duplicate masked by last value. Supplemental reader now rejects repeated names before dictionary construction; both conflicting field orders rejected and matching control passed. Chapter sources unchanged. F28/F32 open. Next: review retained manifest metadata type checks.

ebe4ecde51bd603b99fe87b0a8ff93930aaaa4d3: [Manifest field types](f32-imported-handoff/check_period_limit.py): initial AssertionError (schema_version, unchanged) on JSON true versus integer 1. Supplemental reader now rejects six type substitutions; valid source replay and prior cases pass. Type checks only; F28/F32 open. Next: review same-type unsupported schema versions.

4463d59a56cd46961fa7b088e00559e3dd434f17: [Schema dispatch replay](f32-imported-handoff/check_period_limit.py): initial AssertionError (0, conflict); supplemental recovery now reports unsupported schema before applying v1 layout rules. Versions 0 and 2 tested with v1 and different layouts; original control and malformed cases passed. F28/F32 open. Next: compare Chapter 19 recovery exercise guidance with the verified version-dispatch contract.

ef0c8896a95d067c5476a0b7411a6aff7be25167: Chapter 19 exercise 12 now specifies schema dispatch before v1 digest/replay checks. [Supplemental recovery replay](f32-imported-handoff/check_period_limit.py) passed all version/layout cases with source-produced artifacts. Editorial alignment only; F28/F32 open. Next: review the exercise’s handling of malformed orphan manifests versus missing counterparts.

e633c75f5a68747e8ddcb2f47a2108ebfec90dec: [Orphan recovery precedence](f32-imported-handoff/check_period_limit.py): initial AssertionError: ('{', 'invalid manifest'); exercise 12 requires checking presence first. Corrected supplemental replay returned incomplete publication for all four manifest-only cases; the same malformed JSON with output present remained invalid. No source listing changed. F28/F32 open. Next: verify preserve-on-conflict against persisted bytes before and after replay.

5e6f2d76cb70c6e8ce98ee06060f52161c0a3c7e: [Persisted retry check](f32-imported-handoff/check_period_limit.py) passed. Supplemental SQLite fixture retained a noncanonical JSON encoding. A same-key reissue was classified as conflict and the original replay as unchanged; after each transaction a newly opened connection recovered exactly one original key, payload and manifest byte string. No production sink, notebook/platform or shared-input acceptance. Next: audit the recovery exercise's logical-key isolation using distinct decision cutoffs on identical observations. F28/F32 open.

c727ca33001c532aedbb85fa8f98f75c8fca8ad0: [Cutoff key isolation](f32-imported-handoff/check_period_limit.py): two Chapter 19 source calls received identical observations and different eligible decision cutoffs. Payloads matched and only decision_utc changed in the manifests. A supplemental SQLite primary key kept two records, each recovering unchanged under its own key. Next: check logical-key isolation across instruments with identical dates, prices and cutoff. F28/F32 remain open.

605017e9ab934efdb3ee51fb347e444970445cac: [F28 reattempt](chapter-01-environment-retry-2026-12-21/README.md). TCP and IPC kernel startup still denied by this runtime; no notebook cells executed. Authenticated local server HTML/API returned 200, unauthenticated API 403, clean stop; browser UI pending. Controlled wrong-interpreter import failure repaired by selecting correct interpreter, exact NumPy cell sum 370 verified. ENV-06 scoped Linux pass, ENV-05 partial, F28 remains open for actual kernel/UI and platform checks. [F32 instrument isolation replay](f32-imported-handoff/check_period_limit.py): exact producer returned 1/10 for two instruments, mixed pairs rejected in both orders; supplemental SQLite retained two distinct keys and original records. Twelve existing native pipeline tests passed separately. F32 remains open for broad parsing/resource/metadata and independent integration. Next: review bounded external handoff and remaining F32 source contracts, plus supported notebook/platform follow-up when available.

95c9df7b457e741d56f1c45b902c5a849c9418e2: [F32 bounded external input](f32-bounded-input-2026-12-21/README.md): source listing unchanged; supplemental 4096-byte/two-level/32-digit/±100-exponent preflight passed 22 cases (six accepted original-byte controls, thirteen blocked before source, three delegated rejections), plus three safely sized demonstrations of the source's documented lack of limits and twelve native source tests. No exercise/workflow/historical method totals changed. F32 remains open for external bounded ingestion, source/retrieval/revision provenance and broader independent integration. F28 kernel/UI/platform gap remains open. Next: audit provenance/revision and retrieval metadata at the external handoff.

2fffc5fd87a3ec6ebe391e62f457f90ab2d867ec: [F32 synthetic provenance](f32-provenance-2026-12-21/README.md): unchanged producer; 16 supplemental predicates passed, including exact raw/output/listing identity, inclusive time boundaries, same-key source/release/retrieval conflicts and eight rejected metadata cases. Prior bounded adapter 22 cases, three source policy limitations and 12 native tests rerun. Source lacks external provenance by design. F32 remains open for shared-input/persistence integration with the provenance sidecar; next integrate the sidecar into bounded shared-input and recovery exercise. No exercise/workflow/historical method totals changed. [Initial release scope](RELEASE-SCOPE.md): unavailable platform-specific execution and independent external review deferred, not passed.

9b3cdf5aa200ef1685f9f4116863478f0d4880e8: [F32 bounded provenance chain and recovery](f32-provenance-chain-2026-12-21/README.md): exact Chapter19.14 and 21.9 source listings plus supplemental bounded preflight/provenance/SQLite; 22 reported scoped check groups passed, including actual linked 3/32, seven chain rejections before consumer, rollback/retry/conflict, eight missing/altered artifact cases and interval isolation. Prior 16 provenance predicates, 22 bounded cases, three source policy examples and 12 native tests rerun. Synthetic integrated handoff scoped obligation recorded; broader F32 integration/independent acceptance remains open. No new exercise/workflow/historical-method totals. Next: reconcile remaining release blockers, particularly V13 security/privacy and V14 editorial/source review and final regression inventory. F28/platform/external review deferred.

74ddb4ae89ee6d6e098847cd6a71bde86433495a: [Release safety/source inventory](release-safety-audit-2026-12-21/README.md): 358 non-QA files verified against Git (four declared corrections separately hashed), 322 numbered sections with reference heading or linked companion, 1,159/1,161 matched Python fences compile (two intentional context-only fragments), 998 relative target candidates with five confirmed formula false positives, no credential-shape candidates in defined scan. Three explicit baseline safety predicates failed (executable eval anti-example, literal eval hardening, CSV overwrite); 3/3 corrected twice. V13/V14 scoped evidence now in progress (dependency/advisory, claim-level attribution and final anchor/render/runtime review remain open); README clarifies manuscript labels do not certify release. Next: current-tree native reference regression inventory and remaining release editorial/security obligations. F28/platform and external review deferred, F32 broader scope open.

9ed53c5c996a30e171aa4b38d53f977a8ec78099: [Current-source reference regression](final-reference-regression-2026-12-21/README.md): 268 native suites/2,929 methods passed (199 standalone/2,271, 69 assembled/658); initial 266/268 with two runner fixture/module omissions retained, corrected full rerun passed. Early harnesses: Chapter 1 11 groups/55 console cases, Chapter 2 12 groups/12 independently checked scenario cases, Chapter 3 21 doctests plus labs and 31 methods already included; Chapter 5 68 native methods/7 demos/3 offline workflows; 8 source-only package methods passed, two installed-package verifiers blocked by unavailable exact setuptools 84.0.0 (84.2.1 available). No manuscript changes or new exercise/workflow/historical-method counts. Next: exact backend prerequisite, dependency/advisory and detailed reference/anchor/render review, followed by readiness reconciliation. F28/platform and external review deferred; broader F32 remains open.

57cea5c8171d0e2762de5c92c7ed3badaf4ad421: [Dependency safety and installed-package regression](dependency-safety-2026-12-21/README.md): setuptools 84.0.0 retired on verified Windows legacy-wheel advisory; exact pin/guard and companion updated to 84.2.1, current builder pip 26.3. Both installed package verifiers passed twice (8 base/12 extended methods, 12 distinct historical methods; CLI parity/isolated origin/pip check/cleanup). Prior blocked run and unsuccessful 84.0.0 retrieval retained. Notebook setup constrained to reviewed stable JupyterLab >=4.6.7,<5 and local authenticated use; workbook parser/resource guidance clarified; 19.4 synthetic native suite 10/10. Locked TOC unchanged; 322 headings/index links, 21 chapter links and 243 present numeric footer labels checked. Four manuscript files corrected, 14 fences compile; only 5.12 version guard changed. V13 selected advisory fixes verified; full resolved-transitive scan and claim-level source/render review pending. No new historical methods, exercises or workflow counts. Next: claim-level source attribution and final rendering/release reconciliation; F28 platform/external review deferred, broader F32 remains open.

3dc41c605bdcea2e9f762a737a7629c767c58cef: [Chapter 13 selected claim-level references and reporting review](ch13-claim-review-2026-12-21/README.md): all 15 numbered sections received scoped reference/claim crosswalk; six editorial predicates initially failed (sub-year annualization/reporting, fee basis, XIRR presentation and Sharpe scaling), corrected rerun passed 6/6. Exact source listings unchanged by hash: 15 native suites/180 existing methods passed both runs; 21 independent numerical method comparisons and one supplemental nonnormal variance identity passed. No new historical unique methods, workflows or exercises. GIPS scope distinguished from teaching calculations; no compliance or copyright clearance claimed. V14 remains in progress: next selected claim-level review Chapter 12 fixed income and remaining chapters, final rendering/attribution and resolved dependency checks. F28 platform/external review deferred per RELEASE-SCOPE; broader F32 open.

3bfc41703b653f173bc9fa6f70f8212926359d87: [Chapter 12 selected fixed-income claims and references](ch12-claim-review-2026-12-21/README.md): 17/17 pinned baseline manuscript blobs verified; all 17 numbered sections now have specific references for selected claims, with seven wording predicates initially failing and corrected 7/7 (YTM reinvestment, day-count scope, PV-weight precision, CMT par versus spot, forward term premium and signed DV01). 17 native suites/204 existing methods passed both runs; 33 supplemental comparisons against exact source functions and three illustrative contrasts passed. Listing hashes unchanged; no new historical unique methods, exercises or workflow counts. V14 remains in progress: next Chapter 11 and remaining selected source claims, rendering/attribution/accessibility and resolved dependency review, then readiness reconciliation. F28 platform/external review deferred per RELEASE-SCOPE; broader F32 open.

2b692a2d2d4c6bc93ae95b0254e9cabef302eee5: [Chapter 12–13 scoped static rendering and navigation](ch12-ch13-render-2026-12-21/README.md): 34 pinned Markdown files rendered using Pandoc GFM to HTML5; 642 headings/IDs, 68 structurally consistent headered tables, all 59 fenced blocks preserved, 265 rendered links including 54 internal occurrences with 36 distinct targets verified at baseline; zero defined structural findings. Initial structural scan and strengthened manifest rerun retained. External URLs structurally parsed only; no browser/print/accessibility certification. No manuscript or source changes, new tests, exercises, workflows or historical methods. V14 still in progress: next Chapter 11 selected references and extend rendering through all other chapters, remaining attribution/dependency checks and readiness reconciliation. Broader F32 open; platform and external acceptance deferred.

45c66c11012ee2e8b38640f8610e23dca6c81e01: [Chapter 11 selected loan and mortgage claims, numerical checks and static render](ch11-claim-review-2026-12-21/README.md): 15/15 baseline manuscript blobs verified, 14 native suites/168 existing methods and two standalone snippets passed both runs. 68 grouped independent Decimal cash-flow comparisons against exact-source functions passed; one-time prepayment comparison is supplemental, with worked answer updated. Eight scoped editorial predicates initially failed and corrected 8/8; specific amortization and CFPB references, inverse feasibility and rate-convention/root caveats, portable caption/workflow markup, and numeric one-time-prepayment answer addressed. All Python listing hashes unchanged. Static GFM render: 15 files, 225 headings and IDs, 9 tables, 38 preserved fenced blocks, 95 rendered links including 20 internal occurrences with 17 distinct targets; two initial markup findings, corrected scan zero defined findings. No new historical unique methods, workflows or exercise counts. V14 in progress: next Chapter 10 selected annuity claims and remaining editorial/source/render/attribution, resolved dependency and readiness reconciliation. F28 platform/external review deferred per RELEASE-SCOPE; broader F32 remains open. No external acceptance or copyright clearance claimed.

dc4215df213b068d170f8364ab34865faa5876fa: [Chapter 10 selected cash-flow, annuity and perpetuity claims, numerical and render review](ch10-claim-review-2026-12-21/README.md): 16/16 pinned chapter/index blobs verified; 15 native suites/174 existing methods passed both runs (10.7 index corrected from 12 to actual 14, no historical unique-method increment). 130 independent source-oracle comparisons and 22 separately reported supplemental display calculations passed; Python listings unchanged. Eleven editorial predicates initially failed and corrected 11/11, including precise references, timing/zero-term/signed-flow/convergence/NPV/IRR limits and example totals. Initial inherited checker conflated math fences with code, refined baseline identified literal doubled delimiters and unintended currency math in ten files; after corrections 16 static GFM renders passed with 201 headings/IDs, 5 tables, 42 nonmath fences, 12 display and 48 inline math nodes, 77 links including 20 local occurrences to 19 distinct targets, zero defined structural findings. No new historical exercise/workflow counts. V14 remains in progress: next Chapter 9 time-value-of-money selected references and remaining source/render/attribution, resolved dependency and release reconciliation. F28 platform/external review deferred per RELEASE-SCOPE; broader F32 remains open. No independent acceptance or copyright clearance.

87f9cc3477fb8d626a10369ee16bbd079e61efce: [Chapter 9 selected time-value-of-money claims, precision and static rendering](ch09-claim-review-2026-12-21/README.md): 18 pinned manuscript/index blobs and linked targets verified; 17 exact native suites/152 existing methods passed both runs. F220: sixteen independently derived near-balance rate comparisons initially failed (~11% relative error); use log1p of relative magnitude change in 9.13 while retaining ratio-domain guard. Corrected 283/283 source oracle/contract comparisons, 17/17 separate display calculations and 11/11 editorial predicates passed. F221 corrects 9.14 zero/zero ambiguity and signed-magnitude feasibility wording; only 9.13 Python fence changed; prior F48 replay passed 2 commands/16 predicates/8 existing methods. 18 static GFM files, 225 headings/IDs, 28 tables, 48 nonmath fences, 88 display and 130 inline math nodes, 92 links including 24 local occurrences to 21 targets; zero defined structural findings. No new historical unique methods/workflows/exercise counts. V14 remains in progress: next Chapter 8 visualization claims, source/render/attribution, resolved dependency and release reconciliation. F28 platform/external review deferred per RELEASE-SCOPE; broader F32 open. No independent acceptance or copyright clearance.

b03e1cb9decb20c95f7688aa553ec29d3b47c772: [Chapter 8 selected visualization claims, numerical contracts, worked answers and static rendering](ch08-claim-review-2026-12-21/README.md): 21 pinned baseline blobs, 48 Python fences compiled, 14 exact native suites/132 existing methods, 13 demos and exact dashboard digest checker passed final run. Six initial source-oracle failures corrected: F222 positive price ratio/index representability (8.1), F223 computed positive balance domain (8.2/8.11), F224 nullable currency membership (8.8). F39 percent-overflow fixture adapted to preserve distinct guard; initial corrected native failure retained. Final 336/336 independent source comparisons; F225 four worked-answer output omissions corrected, 6/6 supplemental display predicates; companion listing unchanged. Static GFM: 16 files, 306 headings/IDs, 42 tables, 40 display/62 inline math nodes, 91 preserved nonmath fences, 83 links including 18 local occurrences to 16 targets; zero defined findings. Four selected PNGs visually inspected. No new historical unique methods, exercises or workflows. V14 in progress; next Chapter 7 selected claims and remaining editorial/source/render/attribution, resolved dependency and readiness reconciliation. F28 platform/external review deferred per RELEASE-SCOPE; broader F32 remains open. No independent acceptance or copyright clearance.
