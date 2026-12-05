"""Separate illustrative inclusive absolute and relative residual budgets."""
from fractions import Fraction as F
from pathlib import Path
import math,sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import decompose
for exponent in (-20,0,20):
    k=2.**exponent
    a=((k,2*k),(2*k,5*k))
    out=decompose(a)
    rec=out["reconstructed_matrix"]
    e2=sum((F(a[i][j])-F(rec[i][j]))**2 for i in range(2) for j in range(2))
    n2=34*F(k)**2
    err=out["reconstruction_error_frobenius"]
    for absolute,relative in [(2.**-50,0.),(0.,2.**-52),(0.,2.**-58)]:
        budget=max(absolute,relative*math.sqrt(float(n2)))
        oracle=e2<=max(F(absolute)**2,F(relative)**2*n2)
        assert (err<=budget)==oracle
        assert oracle==(exponent<=0 if absolute else relative==2.**-52)
    print(exponent,err,"absolute pass:",exponent<=0,"relative loose/tight: pass/fail")
