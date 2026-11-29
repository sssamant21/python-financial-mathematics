"""Book 02 Section 12.7: condition numbers and financial perturbations."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction

def finite(value,name):
    if type(value) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        x=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(x):
        raise ValueError(f"{name} must be finite")
    return x

def labels_checked(values,name):
    labels=tuple(values)
    if len(labels)!=2 or any(type(x) is not str or not x.strip() for x in labels):
        raise ValueError(f"{name}: exactly two nonempty labels required")
    if len(set(labels))!=2:
        raise ValueError(f"{name}: duplicate labels")
    return labels

@dataclass(frozen=True)
class Matrix2:
    row_labels: tuple
    column_labels: tuple
    rows: tuple
    unit: str
    def __post_init__(self):
        r=labels_checked(self.row_labels,"row labels")
        c=labels_checked(self.column_labels,"column labels")
        rows=tuple(tuple(row) for row in self.rows)
        if len(rows)!=2 or any(len(row)!=2 for row in rows):
            raise ValueError("matrix must be 2x2")
        if self.unit!="standardized_sensitivity":
            raise ValueError("matrix unit must be standardized_sensitivity")
        object.__setattr__(self,"row_labels",r)
        object.__setattr__(self,"column_labels",c)
        object.__setattr__(self,"rows",tuple(tuple(finite(x,"coefficient") for x in row) for row in rows))

@dataclass(frozen=True)
class Vector2:
    labels: tuple
    values: tuple
    unit: str
    def __post_init__(self):
        labels=labels_checked(self.labels,"vector labels")
        values=tuple(self.values)
        if len(values)!=2:
            raise ValueError("vector must have two entries")
        if self.unit!="standardized_exposure":
            raise ValueError("vector unit must be standardized_exposure")
        object.__setattr__(self,"labels",labels)
        object.__setattr__(self,"values",tuple(finite(x,"target") for x in values))
    def align(self,labels):
        target=labels_checked(labels,"target labels")
        if set(target)!=set(self.labels):
            raise ValueError("target factor labels mismatch")
        lookup=dict(zip(self.labels,self.values))
        return Vector2(target,tuple(lookup[x] for x in target),"standardized_exposure")

def _report(value,name):
    try:
        result=float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(result) or (value != 0 and result == 0):
        raise ValueError(f"{name} not reportable as float")
    return result

def _parts(a):
    if not isinstance(a,Matrix2):
        raise TypeError("expected Matrix2")
    rows=tuple(tuple(Fraction(x) for x in row) for row in a.rows)
    (u,v),(w,z)=rows
    scale=max(abs(u),abs(v),abs(w),abs(z))
    det=u*z-v*w
    if scale==0 or abs(det)<=Fraction(1e-15)*scale*scale:
        raise ValueError("singular or numerically unresolved matrix")
    return rows,det

def _inverse_exact(rows,det):
    (u,v),(w,z)=rows
    return ((z/det,-v/det),(-w/det,u/det))

def _norm(rows):
    return max(sum(abs(x) for x in row) for row in rows)

def inverse_rows(a):
    rows,det=_parts(a)
    return tuple(tuple(_report(x,"inverse") for x in row)
                 for row in _inverse_exact(rows,det))

def infinity_norm(rows):
    return _report(_norm(tuple(tuple(Fraction(finite(x,"coefficient")) for x in row)
                               for row in rows)),"infinity norm")

def condition_inf(a):
    rows,det=_parts(a)
    return _report(_norm(rows)*_norm(_inverse_exact(rows,det)),"condition number")

def solve(a,b):
    if not isinstance(a,Matrix2) or not isinstance(b,Vector2):
        raise TypeError("expected Matrix2 and Vector2")
    target=b.align(a.row_labels)
    rows,det=_parts(a)
    (u,v),(w,z)=rows
    t1,t2=map(Fraction,target.values)
    x=tuple(_report(value,"solution") for value in
            ((z*t1-v*t2)/det,(u*t2-w*t1)/det))
    reported=tuple(map(Fraction,x))
    residual=tuple(_report(t-sum(c*p for c,p in zip(row,reported)),"residual")
                   for t,row in zip((t1,t2),rows))
    return {"positions":dict(zip(a.column_labels,x)),
            "residual":dict(zip(a.row_labels,residual)),
            "gross":_report(sum(abs(v) for v in reported),"gross"),
            "net":_report(sum(reported),"net")}

def perturbation_study(a,b,delta):
    if not isinstance(a,Matrix2) or not isinstance(b,Vector2) or not isinstance(delta,Vector2):
        raise TypeError("expected Matrix2 and Vector2 targets")
    base=b.align(a.row_labels)
    change=delta.align(a.row_labels)
    original=tuple(map(Fraction,base.values))
    shifted=Vector2(base.labels,tuple(_report(v+Fraction(d),"shifted target")
                     for v,d in zip(original,change.values)),"standardized_exposure")
    effective=tuple(map(Fraction,shifted.values))
    before=solve(a,base)
    after=solve(a,shifted)
    rows,det=_parts(a)
    inv=_inverse_exact(rows,det)
    def exact_positions(target):
        return tuple(sum(c*t for c,t in zip(row,target)) for row in inv)
    x=exact_positions(original)
    y=exact_positions(effective)
    norm=lambda values:max(map(abs,values))
    norm_b=norm(original)
    norm_x=norm(x)
    if norm_b==0 or norm_x==0:
        raise ValueError("relative perturbation requires nonzero target and solution")
    observed_exact=norm(tuple(v-u for u,v in zip(x,y)))/norm_x
    input_exact=norm(tuple(v-u for u,v in zip(original,effective)))/norm_b
    kappa_exact=_norm(rows)*_norm(inv)
    bound_exact=kappa_exact*input_exact
    observed=_report(observed_exact,"observed relative change")
    input_change=_report(input_exact,"relative target change")
    kappa=_report(kappa_exact,"condition number")
    bound=_report(bound_exact,"condition bound")
    return {"condition_number_inf":kappa,"before":before,"after":after,
            "relative_target_change_inf":input_change,
            "relative_position_change_inf":observed,
            "worst_case_bound":bound,
            "bound_satisfied":observed_exact<=bound_exact,
            "high_sensitivity_warning":kappa>=1000,
            "runtime_certified":False}

def assessment():
    stable=Matrix2(("RATE","CREDIT"),("BOND_A","BOND_B"),((2,1),(1,-1)),"standardized_sensitivity")
    fragile=Matrix2(("RATE","CREDIT"),("HEDGE_A","HEDGE_B"),((1,1),(1,1.0001)),"standardized_sensitivity")
    return {"well_conditioned":perturbation_study(stable,Vector2(("CREDIT","RATE"),(1,5),"standardized_exposure"),Vector2(("RATE","CREDIT"),(0,0.03),"standardized_exposure")),
            "nearly_dependent":perturbation_study(fragile,Vector2(("RATE","CREDIT"),(2,2.0001),"standardized_exposure"),Vector2(("CREDIT","RATE"),(0.001,0),"standardized_exposure")),
            "independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
