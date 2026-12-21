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
