"""An exactly represented outer product where the two large products nearly cancel."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from section_14_02 import apply
from section_14_03 import quadratic_form
n=2**26
u=(n+1,n)
x=(n+1,-n-2)
assert sum(i*j for i,j in zip(u,x))==1
for sign in (-1,1):
    a=tuple(tuple(sign*i*j for j in u) for i in u)
    want=tuple(sign*i for i in u)
    r=apply(a,x); s=quadratic_form(a,x)
    assert r["product"]==s["matrix_vector_product"]==want,(r,want)
    assert r["quadratic_form"]==s["quadratic_value"]==sign
print("Both signed outer-product cases matched exact Ax and scalar")
