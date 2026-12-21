# Section 17.6 complete-expression variance and gradient reports

Baseline pinned source: 058b38a87345bdb9e8cfd6a144484416dd99aa62. [Initial range/model-policy probe](range-before.txt): 9 passed and 8 failed. Five failures concern one-ulp rounding differences relative to the newly explicit single-rounding rational policy, not previous-tolerance defects. The other three failures are substantive: a finite final variance was rejected after intermediate overflow, a nonzero tiny variance displayed as zero, and a nonzero tiny gradient displayed as zero.

For y=4.5e154 and x=-y/4, the complete mathematical variance equals 0.0875 y², which rounds to 1.771875e308; 0.09 y² on its own is outside the float range. Compute the full expression over the exact represented weights and decimal-model coefficients, then convert once. Reject unreportable final values, including nonzero underflow; preserve exact zero. The fixed Hessian is unchanged and this result does not extend to arbitrary covariance matrices.

[Corrected check](../../chapter-17/code/check_qp_range.py) passed 17 cases. [Diagnostic regression](contract-after-range.txt) passed all 24 labeled predicates; original check_section_17_06.py also passed and [assessment](range-assessment.json) ran successfully. This is scoped, with no new full-book run or COV closure. Reproduce with python -B check_qp_range.py from chapter-17/code.
