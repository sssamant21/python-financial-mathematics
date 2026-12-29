"""Compare labeled QR output with positional SVD output on one exposure map."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(root/f"chapter-{ch}/code") for ch in (13,14)]
from section_13_06 import solve_qr
from section_14_06 import diagonal_exposure_svd
for z in (-5,0,5):
    a=solve_qr(("X","Y","Z"),("A","B"),((4,0),(0,2),(0,0)),("Z","Y","X"),(z,4,8))
    b=diagonal_exposure_svd(4,2,(8,4,z))
    # Positions (2,2) fit the first two rows; row three is identically zero.
    assert a["residual_target_minus_achieved"]==dict(X=0,Y=0,Z=z)
    assert tuple(b["signed_residual"])==(0,0,z)
    assert a["objective_half_squared_l2"]==b["half_squared_residual"]==z*z/2
    print("target Z",z,"signed residual Z",z,"objective",z*z/2)

# A zero column leaves its position unconstrained by the least-squares loss.
# Zero in that coordinate uniquely minimizes squared position norm.
for first,second,pos,res in [(4,0,(2,0),(0,-6,5)),(0,2,(0,-3),(8,0,5)),(0,0,(0,0),(8,-6,5))]:
    matrix=((first,0),(0,second),(0,0))
    try:
        solve_qr(("X","Y","Z"),("A","B"),matrix,("Z","Y","X"),(5,-6,8))
    except ValueError as exc:
        assert str(exc) == "dependent columns in represented input",exc
    else:
        raise AssertionError("QR accepted a zero column")
    b=diagonal_exposure_svd(first,second,(8,-6,5))
    assert b["positions"]==pos and b["signed_residual"]==res
    assert b["half_squared_residual"]==sum(x*x for x in res)/2
    assert b["rank_at_tolerance"]==sum(v!=0 for v in (first,second))
    assert b["condition_number_full_column_rank"] is None
    print("columns",first,second,"QR rejected; minimum-norm positions",pos,"signed residual",res,"objective",b["half_squared_residual"])

# A nonzero singular value remains part of the input condition number even
# when excluded by the absolute rank threshold in the restricted SVD.
import math
small=2.**-10
for tol,keep in [(math.nextafter(small,0),True),(small,False),(math.nextafter(small,1),False)]:
    b=diagonal_exposure_svd(4,small,(8,-6,5),tol)
    assert b["condition_number_full_column_rank"]==4096
    assert b["rank_at_tolerance"]==1+keep
    assert b["positions"]==(2,-6144 if keep else 0)
    assert b["signed_residual"]==(0,0 if keep else -6,5)
    assert b["half_squared_residual"]==(12.5 if keep else 30.5)
    print("threshold",tol,"effective rank",b["rank_at_tolerance"],"input condition",4096,"positions",b["positions"])

# Convert both the map and target to new exposure units. The normalized
# QR ratio is 1/4, whereas SVD's absolute cutoff carries exposure units.
for scale in (0.5,2):
    rows=((4*scale,0),(0,scale),(0,0))
    target=(8*scale,-6*scale,5*scale)
    qr=solve_qr(("X","Y","Z"),("A","B"),rows,("X","Y","Z"),target,0.125)
    assert qr["positions"]=={"A":2,"B":-6}
    fixed=diagonal_exposure_svd(4*scale,scale,target,1)
    converted=diagonal_exposure_svd(4*scale,scale,target,scale)
    assert fixed["positions"]==(2,-6 if scale>1 else 0)
    assert converted["positions"]==(2,0)
    assert converted["signed_residual"]==(0,-6*scale,5*scale)
    print("unit scale",scale,"QR positions",qr["positions"],"fixed SVD rank",fixed["rank_at_tolerance"],"converted SVD rank",converted["rank_at_tolerance"])
