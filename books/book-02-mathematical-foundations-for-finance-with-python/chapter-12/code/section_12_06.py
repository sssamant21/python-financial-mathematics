"""Book 02 Section 12.6: labeled 2x2 inverse and determinant teaching lab."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

def finite(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result):
        raise ValueError(f"{name} must be finite")
    return result

def labels_checked(values,name):
    result=tuple(values)
    if len(result)!=2 or any(type(x) is not str or not x.strip() for x in result):
        raise ValueError(f"{name}: exactly two nonempty labels required")
    if len(set(result))!=2:
        raise ValueError(f"{name}: duplicate labels")
    return result

@dataclass(frozen=True)
class Matrix2:
    row_labels: tuple
    column_labels: tuple
    rows: tuple
    unit: str
    def __post_init__(self):
        rows=labels_checked(self.row_labels,"row labels")
        columns=labels_checked(self.column_labels,"column labels")
        data=tuple(tuple(row) for row in self.rows)
        if len(data)!=2 or any(len(row)!=2 for row in data):
            raise ValueError("matrix must be 2x2")
        if type(self.unit) is not str or not self.unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self,"row_labels",rows)
        object.__setattr__(self,"column_labels",columns)
        object.__setattr__(self,"rows",tuple(tuple(finite(x,"matrix entry") for x in row) for row in data))

@dataclass(frozen=True)
class Vector2:
    labels: tuple
    values: tuple
    unit: str
    def __post_init__(self):
        labels=labels_checked(self.labels,"vector labels")
        values=tuple(self.values)
        if len(values)!=2:
            raise ValueError("vector length must be two")
        if type(self.unit) is not str or not self.unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self,"labels",labels)
        object.__setattr__(self,"values",tuple(finite(x,"vector entry") for x in values))
    def align(self,labels):
        target=labels_checked(labels,"target labels")
        if set(target)!=set(self.labels):
            raise ValueError("target labels mismatch")
        lookup=dict(zip(self.labels,self.values))
        return Vector2(target,tuple(lookup[x] for x in target),self.unit)

def _report(value,name):
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} outside reportable float range")
    return result


def determinant(matrix):
    if not isinstance(matrix,Matrix2):
        raise TypeError("expected Matrix2")
    (a,b),(c,d)=tuple(tuple(map(Fraction,row)) for row in matrix.rows)
    return _report(a*d-b*c,"determinant")


def _parts(matrix,relative_tolerance):
    if not isinstance(matrix,Matrix2):
        raise TypeError("expected Matrix2")
    tol=finite(relative_tolerance,"relative tolerance")
    if not 0<tol<1:
        raise ValueError("relative tolerance must be between zero and one")
    (a,b),(c,d)=tuple(tuple(map(Fraction,row)) for row in matrix.rows)
    scale=max(abs(a),abs(b),abs(c),abs(d))
    det=a*d-b*c
    if not scale or abs(det)<=Fraction(tol)*scale*scale:
        raise ValueError("singular or numerically unresolved matrix")
    return a,b,c,d,det


def inverse(matrix,relative_tolerance=1e-12):
    a,b,c,d,det=_parts(matrix,relative_tolerance)
    result=((_report(d/det,"inverse entry"),_report(-b/det,"inverse entry")),
            (_report(-c/det,"inverse entry"),_report(a/det,"inverse entry")))
    return Matrix2(matrix.column_labels,matrix.row_labels,result,"inverse_standardized_sensitivity")


def solve_exposures(matrix,target):
    if not isinstance(matrix,Matrix2) or not isinstance(target,Vector2):
        raise TypeError("expected Matrix2 and Vector2")
    if matrix.unit!="standardized_sensitivity" or target.unit!="standardized_exposure":
        raise ValueError("unit mismatch")
    rhs=target.align(matrix.row_labels)
    a,b,c,d,det=_parts(matrix,1e-12)
    u,v=map(Fraction,rhs.values)
    quantities=(_report((u*d-b*v)/det,"quantity"),_report((a*v-u*c)/det,"quantity"))
    x,y=map(Fraction,quantities)
    residual={matrix.row_labels[0]:_report(u-a*x-b*y,"residual"),
              matrix.row_labels[1]:_report(v-c*x-d*y,"residual")}
    return {"quantities":dict(zip(matrix.column_labels,quantities)),
            "residual":residual,"runtime_certified":False}

def assessment():
    a=Matrix2(("RATE","CREDIT"),("BOND_A","BOND_B"),
              ((2,1),(1,-1)),"standardized_sensitivity")
    target=Vector2(("CREDIT","RATE"),(1,5),"standardized_exposure")
    inv=inverse(a)
    return {"determinant":determinant(a),"inverse":inv.rows,
            "exposure_match":solve_exposures(a,target),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
