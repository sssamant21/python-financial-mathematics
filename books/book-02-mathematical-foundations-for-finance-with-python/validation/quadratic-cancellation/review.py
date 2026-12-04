"""Rank-one forms: (x+y)^2 must agree across both report fields."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_03 import quadratic_form
for sign in (-1,1):
    for offset in (0,1,3):
        n=2**27
        row=quadratic_form(((sign,sign),(sign,sign)),(n+offset,-n))
        want=sign*offset**2
        assert row["quadratic_value"] == row["polynomial_value"] == want,(row,want)
print("Six exact rank-one cancellation cases passed")
