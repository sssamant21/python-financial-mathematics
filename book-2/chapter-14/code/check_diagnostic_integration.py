"""Fault-detection checks for Section 14.8 computed-helper integration."""
from copy import deepcopy
from typing import Any
from collections.abc import Callable
import math
from unittest.mock import patch
import section_14_08 as report
from check_section_14_08 import validate as check_report
from section_14_01 import eigenpairs_symmetric_2x2
from section_14_05 import solve_2x2
from section_14_06 import diagonal_exposure_svd
from section_14_07 import low_rank_diagonal_exposure

def validate(value: report.Assessment) -> None:
    check_report(value)
    for error in (value["eigen_reconstruction_error"], value["eigen_orthogonality_error"],
                  value["cholesky_reconstruction_error"], value["cholesky_solve_residual"], value["svd_reconstruction_error"]):
        assert abs(error) <= 1e-12
    assert math.isclose(value["low_rank_frobenius_error"],2,abs_tol=1e-12)
    assert value["calculation_source"]=="computed_teaching_helpers"

def run() -> None:
    for name,helper in (("eigenpairs_symmetric_2x2",eigenpairs_symmetric_2x2),
                        ("solve_2x2",solve_2x2),("diagonal_exposure_svd",diagonal_exposure_svd),
                        ("low_rank_diagonal_exposure",low_rank_diagonal_exposure)):
        with patch.object(report,name,wraps=helper,create=True) as called:
            result=report.assessment()
            assert called.call_count==1,name
            validate(result)
    faults=(
        ("eigenpairs_symmetric_2x2",eigenpairs_symmetric_2x2,"eigenvectors",((1.,0.),(0.,1.))),
        ("solve_2x2",solve_2x2,"solution",(0.,0.)),
        ("diagonal_exposure_svd",diagonal_exposure_svd,"right_singular_directions",((2.,0.),(0.,1.))),
        ("low_rank_diagonal_exposure",low_rank_diagonal_exposure,"approximation",((0.,0.),(0.,0.),(0.,0.))),
    )
    for name,helper,key,bad in faults:
        def corrupt(*args: object, helper: Callable[..., Any]=helper, key: str=key, bad: object=bad, **kwargs: object) -> object:
            result=deepcopy(helper(*args,**kwargs));result[key]=bad;return result
        with patch.object(report,name,side_effect=corrupt):
            try:
                validate(report.assessment())
            except AssertionError:
                pass
            else:
                raise AssertionError("undetected wrong helper output: "+name)
    def corrupt_factor(*args: Any, **kwargs: Any) -> object:
        result=deepcopy(solve_2x2(*args,**kwargs))
        result["factorization"]["factor"]=((1.,0.),(0.,1.))
        return result
    with patch.object(report,"solve_2x2",side_effect=corrupt_factor):
        try:
            validate(report.assessment())
        except AssertionError:
            pass
        else:
            raise AssertionError("undetected wrong Cholesky factor")
    # Preserve reconstruction while violating other factor requirements.
    negative = solve_2x2(((4,2),(2,3)),(6,5))
    negative["factorization"]["factor"] = ((-2.,0.),(-1.,math.sqrt(2)))
    scaled = diagonal_exposure_svd(3,2,(6,4,5))
    scaled["left_singular_directions"] = ((2.,0.,0.),(0.,1.,0.))
    scaled["right_singular_directions"] = ((0.5,0.),(0.,1.))
    wrong = low_rank_diagonal_exposure(4,2,1)
    # Same Frobenius residual of 2, but the candidate has rank two.
    wrong["approximation"] = ((2.,0.),(0.,2.),(0.,0.))
    for name,changed in (("solve_2x2",negative), ("diagonal_exposure_svd",scaled),
                         ("low_rank_diagonal_exposure",wrong)):
        with patch.object(report,name,return_value=changed):
            value = report.assessment()
            try:
                check_report(value)
            except AssertionError:
                pass
            else:
                raise AssertionError("missed structural fault in "+name)
    print("PASS: four computed-helper calls and eight corrupted-output detections")

if __name__=="__main__":
    run()
