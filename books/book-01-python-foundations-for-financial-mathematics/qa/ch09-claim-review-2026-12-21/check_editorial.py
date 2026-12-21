"""Check scoped corrected manuscript contracts and reference targets.
Usage: python check_editorial.py BOOK_DIR
These are text/claim-alignment predicates, not numerical tests or certification.
"""
import sys
from pathlib import Path
root=Path(sys.argv[1])/"chapter-09"
def section(n):
    return next(root.glob(f"9.{n:02}*.md")).read_text()
ref7="https://openstax.org/books/principles-finance-2e/pages/7-3-methods-for-solving-time-value-of-money-problems"
ref16="https://openstax.org/books/principles-finance-2e/pages/16-2-net-present-value-npv-method"
algebra="https://openstax.org/books/intermediate-algebra-2e/pages/10-5-solve-exponential-and-logarithmic-equations"
checks={
    "9.11 frequency domain": "positive integer frequency" in section(11) and "positive periodic growth factor" in section(11),
    "9.12 fractional-horizon limit/positive factor": "whole-year horizon" in section(12) and "fractional-year mathematical extension" in section(12) and "positive accumulation factor" in section(12),
    "9.12 log derivation nonzero principal": "nonzero principal" in section(12),
    "9.12 precise continuous reference": algebra in section(12),
    "9.13 close balances and ratio range": "relative change" in section(13) and "ratio is positive and representable" in section(13) and ref7 in section(13),
    "9.14 zero/zero distinction": "both balances are zero" in section(14) and "every allowed time" in section(14) and "exactly one balance is zero" in section(14),
    "9.14 signed magnitude feasibility": "compare their absolute magnitudes" in section(14) and ref7 in section(14) and algebra in section(14),
    "9.15 inverse domain and scalar output": "nonzero same-sign balances" in section(15) and "returns only a scalar" in section(15) and ref7 in section(15) and ref16 in section(15),
    "9.16 audit/certification status": "scoped source execution" in section(16) and "independent acceptance remains pending" in section(16) and ref7 in section(16) and ref16 in section(16),
    "9.17 accurate runtime and specific references": "Scoped runtime execution is recorded" in section(17) and ref7 in section(17) and ref16 in section(17),
    "chapter index 9.12 status": "execution verification pending" not in (root/"README.md").read_text() and "ch09-claim-review-2026-12-21" in (root/"README.md").read_text(),
}
for k,v in checks.items(): print("PASS" if v else "FAIL",k)
print(f"TOTAL {sum(checks.values())}/{len(checks)}")
sys.exit(not all(checks.values()))
