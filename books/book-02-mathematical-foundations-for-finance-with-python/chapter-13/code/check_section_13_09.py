"""Independent project acceptance checks for Book 02 Section 13.9."""
import math
from collections.abc import Callable
from fractions import Fraction
from itertools import product
from section_13_02 import Rows
from section_13_06 import assessment as qr_assessment
from section_13_09 import analyze,assessment

def close(a: float,b: float) -> None:
    assert math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-10),(a,b)

def rejects(exc: type[Exception],fn: Callable[...,object],*args: object,**kwargs: object) -> None:
    try:
        fn(*args,**kwargs)
    except exc:
        return
    raise AssertionError("expected "+exc.__name__)

def inputs() -> tuple[tuple[str,...],tuple[str,...],Rows,dict[str,float],
                      dict[str,float],dict[str,float],dict[str,str]]:
    f=("RATE","CREDIT","LIQUIDITY")
    return (f,("BOND_A","BOND_B"),((1,0),(0,1),(1,1)),
            {"RATE":2,"CREDIT":3,"LIQUIDITY":6},
            {"RATE":1,"CREDIT":1,"LIQUIDITY":1},
            {"RATE":0.4,"CREDIT":0.4,"LIQUIDITY":0.25},
            {k:"standardized_exposure" for k in f})

def grid() -> None:
    f,n,a,_,_,limits,units = inputs()
    conversion = (8,0.25,2)
    for x,y,w in product((-1,0,1),repeat=3):
        for scales in product((0.5,1,2),repeat=3):
            # Weighted residual lies along diag(s^2) times the plane normal.
            delta = w-x-y
            denom = sum(Fraction(t)**2 for t in scales)
            h = Fraction(delta)/denom
            p = analyze(f,n,a,dict(zip(f,(x,y,w))),dict(zip(f,scales)),limits,units)
            close(p["positions"][n[0]],float(x+h*Fraction(scales[0])**2))
            close(p["positions"][n[1]],float(y+h*Fraction(scales[1])**2))
            close(p["weighted_objective"],float(delta*h/2))
            for g in p["weighted_gradient"].values():
                close(g,0)
            q = [Fraction(p["positions"][j]) for j in n]
            r = (Fraction(x)-q[0],Fraction(y)-q[1],Fraction(w)-q[0]-q[1])
            flags = {k:abs(v)<=Fraction(limits[k]) for k,v in zip(f,r)}
            assert p["factor_pass"] == flags
            assert p["decision"] == ("ACCEPT" if all(flags.values()) else "REJECT")
            converted = analyze(f,n,tuple(tuple(v*d for v in row) for row,d in zip(a,conversion)),
                {k:v*d for k,v,d in zip(f,(x,y,w),conversion)},
                {k:v*d for k,v,d in zip(f,scales,conversion)},
                {k:limits[k]*d for k,d in zip(f,conversion)}, {k:k+"_converted" for k in f})
            assert converted["positions"] == p["positions"]
            assert converted["factor_pass"] == flags
            assert converted["weighted_objective"] == p["weighted_objective"]


def run() -> None:
    if not __debug__:
        raise RuntimeError("Run checks without -O or -OO")
    grid()
    p=assessment()["reference"]
    close(p["positions"]["BOND_A"],7/3)
    close(p["positions"]["BOND_B"],10/3)
    close(p["achieved"]["LIQUIDITY"],17/3)
    for key in ("RATE","CREDIT"):
        close(p["residual_target_minus_achieved"][key],-1/3)
    close(p["residual_target_minus_achieved"]["LIQUIDITY"],1/3)
    close(p["weighted_objective"],1/6)
    for v in p["weighted_gradient"].values():
        close(v,0)
    assert p["factor_pass"]=={"RATE":True,"CREDIT":True,"LIQUIDITY":False}
    assert p["decision"]=="REJECT"
    assert not p["runtime_certified"]
    f,n,a,b,s,limits,units=inputs()
    scaled=analyze(f,n,((1000,0),(0,1),(1,1)),
                   {"RATE":2000,"CREDIT":3,"LIQUIDITY":6},
                   {"RATE":1000,"CREDIT":1,"LIQUIDITY":1},
                   {"RATE":400,"CREDIT":0.4,"LIQUIDITY":0.25},{**units,"RATE":"milliunits"})
    close(scaled["weighted_objective"],1/6)
    close(scaled["positions"]["BOND_A"],7/3)
    assert scaled["decision"]==p["decision"]
    rejects(ValueError,analyze,f,n,a,b,{"RATE":0,"CREDIT":1,"LIQUIDITY":1},limits,units)
    rejects(ValueError,analyze,f,n,a,b,s,limits,{"RATE":"","CREDIT":"unit","LIQUIDITY":"unit"})
    rejects(ValueError,analyze,f,n,((1,1),(2,2),(3,3)),b,s,limits,units)
    rejects(ValueError,analyze,f,n,a,{"RATE":2,"CREDIT":3,"WRONG":6},s,limits,units)
    assert p["positions"] == qr_assessment()["reference"]["positions"]
    reordered = analyze(f[::-1],n[::-1],tuple(row[::-1] for row in a[::-1]),b,s,limits,units)
    assert reordered["positions"] == p["positions"] and reordered["factor_pass"] == p["factor_pass"]
    for field in ("target_units","scale_units","limit_units"):
        rejects(ValueError,analyze,f,n,a,b,s,limits,units,**{field:{**units,"RATE":"USD"}})
    rejects(ValueError,analyze,f,n,a,b,s,{**limits,"RATE":-1},units)
    rejects(ValueError,analyze,f,n,a,{**b,"RATE":math.nan},s,limits,units)
    rejects(ValueError,analyze,f,n,a[:-1],b,s,limits,units)
    rejects(ValueError,analyze,f,("A","A"),a,b,s,limits,units)
    rejects(TypeError,analyze,f,n,set(a),b,s,limits,units)
    one = (("X",),("A",),((3,),),{"X":1},{"X":1})
    gap = 2.0**-54
    for limit in (0.0,math.nextafter(gap,0),gap):
        report = analyze(*one,{"X":limit},{"X":"USD"})
        assert report["residual_target_minus_achieved"]["X"] == gap
        assert report["factor_pass"]["X"] == (limit == gap)
    for value,scale in ((1e-200,1e200),(1e200,1e-200)):
        rejects(ValueError,analyze,("X",),("A",),((1,),),{"X":value},{"X":scale},{"X":0},{"X":"USD"})
    print("PASS: Section 13.9 project acceptance checks")

if __name__=="__main__":
    run()
