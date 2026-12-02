# V-374 — Section 21.9 integrated component exclusions

Baseline revision `064b2308ff820110a6124dbadaced3c2e0674621`. The retained baseline passes 2/12 predicates and fails ten structured-exclusion predicates. Relevant limits existed in prose or a flat list, but the report did not associate exclusions with individual components. Existing results and pending states already pass.

The corrected report adds two exclusions for each component: cash flow excludes currency conversion and dated day-count conventions; sensitivity excludes a numerical second-derivative diagnostic and global error guarantee; replication excludes a general-rank solver and condition number; allocation excludes a generic objective and economic-suitability conclusion; account excludes trajectory/event reporting and jump/depletion interventions. Corrected and repeat evidence passes 12/12; all 19 Chapter 21 check scripts pass. Results and pending statuses remain unchanged.

This scoped Linux evidence is newer than V-371 and does not replace its full-runtime counts. Exclusion labels do not prove model suitability or acceptance. COV-90 and all 38 selected categories remain partial; none closed. Next substantive report/manuscript obligation; refresh runtime after more executable accumulation.
