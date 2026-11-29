"""Section 11.5: label-safe cosine similarity, angles, orthogonality."""
from dataclasses import dataclass
import json
import math
from fractions import Fraction
from decimal import Decimal, Context, localcontext, ROUND_HALF_EVEN, InvalidOperation, DivisionByZero, Overflow

def finite(x,name):
    if type(x) not in (int,float):
        raise TypeError(f"{name} must be numeric, excluding bool")
    try:
        value=float(x)
    except OverflowError as exc:
        raise ValueError(f"{name} outside float range") from exc
    if not math.isfinite(value):
        raise ValueError(f"{name} must be finite")
    return value

@dataclass(frozen=True)
class Vector:
    labels: tuple
    values: tuple
    unit: str
    axis: str="factor"
    def __post_init__(self):
        labels=tuple(self.labels)
        values=tuple(self.values)
        if not labels or len(labels)!=len(values):
            raise ValueError("labels and values must have equal positive length")
        if any(type(k) is not str or not k.strip() for k in labels):
            raise ValueError("labels must be nonempty strings")
        if len(set(labels))!=len(labels):
            raise ValueError("duplicate labels")
        if type(self.unit) is not str or not self.unit.strip():
            raise ValueError("unit required")
        if type(self.axis) is not str or not self.axis.strip():
            raise ValueError("axis required")
        object.__setattr__(self,"labels",labels)
        object.__setattr__(self,"values",tuple(finite(x,"component") for x in values))
    def align(self,labels):
        target=tuple(labels)
        if len(target)!=len(self.labels) or len(set(target))!=len(target) or set(target)!=set(self.labels):
            raise ValueError("labels must be a complete unique permutation")
        lookup=dict(zip(self.labels,self.values))
        return Vector(target,tuple(lookup[k] for k in target),self.unit,self.axis)

def _geometry(left,right):
    if not isinstance(left,Vector) or not isinstance(right,Vector):
        raise TypeError("expected Vector")
    if left.unit!=right.unit or left.axis!=right.axis:
        raise ValueError("unit or axis mismatch")
    aligned=right.align(left.labels)
    x=tuple(map(Fraction,left.values))
    y=tuple(map(Fraction,aligned.values))
    xx=sum(v*v for v in x)
    yy=sum(v*v for v in y)
    if not xx or not yy:
        raise ValueError("angle undefined for zero vector")
    dot=sum(a*b for a,b in zip(x,y))
    return dot,xx*yy

def _root_ratio(value):
    with localcontext(Context(prec=100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
        return (Decimal(value.numerator)/Decimal(value.denominator)).sqrt()

def cosine(left,right):
    dot,product=_geometry(left,right)
    magnitude=float(_root_ratio(dot*dot/product))
    if dot and magnitude==0:
        raise ValueError("nonzero cosine outside reportable float range")
    return -magnitude if dot<0 else magnitude

def angle_degrees(left,right):
    dot,product=_geometry(left,right)
    gram=product-dot*dot
    if not gram:
        return 0.0 if dot>0 else 180.0
    if not dot:
        return 90.0
    if gram>dot*dot:
        ratio=float(_root_ratio(dot*dot/gram))
        return math.degrees(math.atan2(1,ratio if dot>0 else -ratio))
    ratio=_root_ratio(gram/(dot*dot))
    if ratio<Decimal("1e-150"):
        # atan(r) = r + O(r^3); convert to degrees before float
        # rounding so representable subnormal degree results survive.
        with localcontext(Context(prec=100,rounding=ROUND_HALF_EVEN,Emin=-999999,Emax=999999,flags=[],traps=[InvalidOperation,DivisionByZero,Overflow])):
            degrees=float(ratio*Decimal.from_float(math.degrees(1)))
        if dot>0 and degrees==0:
            raise ValueError("nonzero angle outside reportable float range")
        return degrees if dot>0 else 180.0-degrees
    return math.degrees(math.atan2(float(ratio),1 if dot>0 else -1))

def orthogonal(left,right,tolerance=1e-12):
    tolerance=finite(tolerance,"tolerance")
    if not 0<=tolerance<=1:
        raise ValueError("tolerance must be between 0 and 1")
    dot,product=_geometry(left,right)
    return dot*dot<=Fraction(tolerance)**2*product

def assessment():
    first=Vector(("RATE","CREDIT"),(2,1),"normalized_exposure")
    second=Vector(("CREDIT","RATE"),(-2,1),"normalized_exposure")
    same=Vector(first.labels,(4,2),"normalized_exposure")
    opposite=Vector(first.labels,(-2,-1),"normalized_exposure")
    tolerance=1e-12
    return {"orthogonality_tolerance":tolerance,
            "cosine_orthogonal":cosine(first,second),
            "angle_orthogonal_degrees":angle_degrees(first,second),
            "is_orthogonal":orthogonal(first,second,tolerance),
            "angle_positive_rescale_degrees":angle_degrees(first,same),
            "angle_opposite_degrees":angle_degrees(first,opposite),
            "runtime_certified":False,"independent_review_completed":False}

if __name__=="__main__":
    print(json.dumps(assessment(),indent=2,allow_nan=False))
