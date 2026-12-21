from math import ulp
from fractions import Fraction as F
from section_17_05 import intersections, solve_vertices
tiny=ulp(0.)
for discover in (intersections,lambda b,r:solve_vertices(b,r)['vertices']):
    for units in (2,3,4):
        cap=units*tiny
        try: points=discover(1.,cap)
        except ValueError as exc:
            assert units==3 and 'rounded vertex infeasible' in str(exc)
        else:
            assert all(2*F(x)+F(y)<=F(cap) for x,y in points), 'displayed vertex violates resource bound'
            assert (cap/2,0.) in points
print('two representable intercepts retained; outward half-step rejected by both APIs')

# At resource tiny there are THREE mathematical corners:
# (0,0), (tiny/2,0), (0,tiny). The first two have identical float displays.
for discover in (intersections,lambda b,r:solve_vertices(b,r)['vertices']):
    assert discover(1.,0.)==((0.,0.),)
    try: discover(1.,tiny)
    except ValueError as exc: assert str(exc)=='distinct vertices round to the same point'
    else: raise AssertionError('a three-corner region silently became two displayed points')
print('true singleton preserved; rounded collision rejected by both APIs')
