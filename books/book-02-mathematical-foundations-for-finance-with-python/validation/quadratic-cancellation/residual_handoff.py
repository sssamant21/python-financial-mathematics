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
