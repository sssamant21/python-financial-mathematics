"""Book 02 Section 12.9: educational exposure-matching solver capstone."""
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
    labels=tuple(values)
    if not labels or any(type(v) is not str or not v.strip() for v in labels):
        raise ValueError(f"{name}: nonempty string labels required")
    if len(set(labels))!=len(labels):
        raise ValueError(f"{name}: duplicate labels")
    return labels

@dataclass(frozen=True)
class Vector:
    labels: tuple
    values: tuple
    unit: str
    def __post_init__(self):
        labels=labels_checked(self.labels,"vector labels")
        values=tuple(self.values)
        if len(labels)!=len(values):
            raise ValueError("vector shape mismatch")
        if type(self.unit) is not str or not self.unit.strip():
            raise ValueError("unit required")
        object.__setattr__(self,"labels",labels)
        object.__setattr__(self,"values",tuple(finite(v,"vector value") for v in values))
    def align(self,labels):
        target=labels_checked(labels,"target labels")
        if len(target)!=len(self.labels) or set(target)!=set(self.labels):
            raise ValueError("labels mismatch")
        lookup=dict(zip(self.labels,self.values))
        return Vector(target,tuple(lookup[label] for label in target),self.unit)

@dataclass(frozen=True)
class ExposureSystem:
    factors: tuple
    instruments: tuple
    rows: tuple
    unit: str
    def __post_init__(self):
        factors=labels_checked(self.factors,"factors")
        instruments=labels_checked(self.instruments,"instruments")
        data=tuple(tuple(row) for row in self.rows)
        if len(data)!=len(factors) or any(len(row)!=len(instruments) for row in data):
            raise ValueError("matrix shape mismatch")
        if self.unit!="standardized_sensitivity":
            raise ValueError("matrix unit mismatch")
        object.__setattr__(self,"factors",factors)
        object.__setattr__(self,"instruments",instruments)
        object.__setattr__(self,"rows",tuple(tuple(finite(v,"coefficient") for v in row) for row in data))

def _report(value,name):
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value and result==0):
        raise ValueError(f"{name} not reportable")
    return result

def _rows_and_tolerance(rows,tolerance):
    n=len(rows)
    if n==0 or any(len(row)!=n for row in rows):
        raise ValueError("square system required")
    tol=Fraction(finite(tolerance,"pivot tolerance"))
    if not 0<tol<1:
        raise ValueError("invalid pivot tolerance")
    return tuple(tuple(Fraction(finite(v,"coefficient")) for v in row) for row in rows),tol

def _solve_exact(rows,rhs,tolerance):
    n=len(rows)
    if len(rhs)!=n:
        raise ValueError("square system required")
    a=[list(row) for row in rows]
    b=list(rhs)
    scale=max(abs(v) for row in a for v in row)
    if scale==0:
        raise ValueError("singular matrix")
    for k in range(n):
        pivot=max(range(k,n),key=lambda i:abs(a[i][k]))
        if abs(a[pivot][k])<=tolerance*scale:
            raise ValueError("singular or numerically unresolved pivot")
        if pivot!=k:
            a[k],a[pivot]=a[pivot],a[k]
            b[k],b[pivot]=b[pivot],b[k]
        for i in range(k+1,n):
            factor=a[i][k]/a[k][k]
            a[i][k]=Fraction(0)
            for j in range(k+1,n):
                a[i][j]-=factor*a[k][j]
            b[i]-=factor*b[k]
    x=[Fraction(0)]*n
    for i in range(n-1,-1,-1):
        tail=sum(a[i][j]*x[j] for j in range(i+1,n))
        x[i]=(b[i]-tail)/a[i][i]
    return tuple(x)

def gaussian_solve(rows,rhs,relative_pivot_tolerance):
    exact,tol=_rows_and_tolerance(rows,relative_pivot_tolerance)
    target=tuple(Fraction(finite(v,"target")) for v in rhs)
    return tuple(_report(v,"solution") for v in _solve_exact(exact,target,tol))

def _condition_exact(rows,tolerance):
    n=len(rows)
    norm_a=max(sum(abs(v) for v in row) for row in rows)
    inverse_columns=[]
    for j in range(n):
        basis=tuple(Fraction(i==j) for i in range(n))
        inverse_columns.append(_solve_exact(rows,basis,tolerance))
    norm_inv=max(sum(abs(inverse_columns[j][i]) for j in range(n)) for i in range(n))
    return norm_a*norm_inv

def condition_inf(rows,tolerance):
    exact,tol=_rows_and_tolerance(rows,tolerance)
    return _report(_condition_exact(exact,tol),"condition number")

def evaluate(system,target,tolerances,condition_limit=1000.0,pivot_tolerance=1e-12):
    if not isinstance(system,ExposureSystem) or not isinstance(target,Vector) or not isinstance(tolerances,Vector):
        raise TypeError("expected ExposureSystem and Vectors")
    if target.unit!="standardized_exposure" or tolerances.unit!="standardized_exposure":
        raise ValueError("target and tolerance unit mismatch")
    limit=finite(condition_limit,"condition limit")
    pivot=finite(pivot_tolerance,"pivot tolerance")
    if limit<1 or not 0<pivot<1:
        raise ValueError("invalid numerical guardrail")
    n=len(system.instruments)
    if n!=len(system.factors):
        raise ValueError("square matching system required")
    b=target.align(system.factors)
    allowed=tolerances.align(system.factors)
    if any(v<0 for v in allowed.values):
        raise ValueError("negative tolerance")
    x=gaussian_solve(system.rows,b.values,pivot)
    rows,tol=_rows_and_tolerance(system.rows,pivot)
    condition_exact=_condition_exact(rows,tol)
    condition=_report(condition_exact,"condition number")
    quantities=tuple(map(Fraction,x))
    targets=tuple(map(Fraction,b.values))
    achieved_exact=tuple(sum(a*v for a,v in zip(row,quantities)) for row in rows)
    residual_exact=tuple(t-y for t,y in zip(targets,achieved_exact))
    achieved=tuple(_report(v,"achieved exposure") for v in achieved_exact)
    residual=tuple(_report(v,"residual") for v in residual_exact)
    factor_pass={label:abs(residual_exact[i])<=Fraction(allowed.values[i]) for i,label in enumerate(system.factors)}
    norm_a=max(sum(map(abs,row)) for row in rows)
    norm_x=max(map(abs,quantities))
    norm_b=max(map(abs,targets))
    norm_r=max(map(abs,residual_exact))
    denominator=norm_a*norm_x+norm_b
    backward=_report(norm_r/denominator if denominator else 0,"backward error")
    condition_pass=condition_exact<=Fraction(limit)
    accepted=all(factor_pass.values()) and condition_pass
    reason="accepted" if accepted else ("condition_guardrail_exceeded" if not condition_pass else "factor_tolerance_exceeded")
    return {"decision":"ACCEPT" if accepted else "REJECT","reason":reason,
            "positions":dict(zip(system.instruments,x)),
            "target":dict(zip(system.factors,b.values)),
            "achieved":dict(zip(system.factors,achieved)),
            "residual_target_minus_actual":dict(zip(system.factors,residual)),
            "factor_pass":factor_pass,
            "factor_tolerances":dict(zip(system.factors,allowed.values)),
            "condition_number_inf":condition,"condition_limit":limit,
            "residual_inf":_report(norm_r,"residual norm"),"normwise_backward_error_inf":backward,
            "gross_position":_report(sum(map(abs,quantities)),"gross position"),
            "net_position":_report(sum(quantities),"net position"),
            "pivot_tolerance":pivot,
            "runtime_certified":False,"independent_review_completed":False}

def assessment():
    reference=ExposureSystem(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    fragile=ExposureSystem(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),((1,1),(1,1.0001)),"standardized_sensitivity")
    return {"reference":evaluate(reference,Vector(("CREDIT","RATE"),(1,5),"standardized_exposure"),Vector(("CREDIT","RATE"),(0.10,0.15),"standardized_exposure")),
            "near_duplicate":evaluate(fragile,Vector(("RATE","CREDIT"),(2,2.0001),"standardized_exposure"),Vector(("RATE","CREDIT"),(0.01,0.01),"standardized_exposure"))}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
