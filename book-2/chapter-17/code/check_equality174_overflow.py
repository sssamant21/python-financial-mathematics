from sys import float_info
from section_17_04 import kkt_report

largest = float_info.max
def report(x, y):
    return kkt_report(dict(weights=(x,y), cap=1., multipliers=(0.,0.,0.), **{"lambda":0.}))

for sign in (1, -1):
    x = sign * largest
    assert report(x, 0.)["equality_residual"] == x
    try:
        report(x, x)
    except ValueError as exc:
        assert str(exc) == "equality residual outside floating-point range"
    else:
        raise AssertionError("unrepresentable budget residual")
print("both signed finite and overflowing budget residuals passed")
