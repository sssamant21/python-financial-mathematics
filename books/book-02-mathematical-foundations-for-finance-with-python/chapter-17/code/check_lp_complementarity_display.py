from section_17_05 import certificate
from math import ulp
# First product is u1*(budget-x-y). At half a minimum subnormal,
# a zero display would falsely portray exact complementary slackness.
tiny=ulp(0.)
for budget in (0.,2*tiny,tiny):
    try:
        report=certificate(0.,0.,.5,1.,budget,1.,0.)
    except ValueError as exc:
        assert budget==tiny and str(exc)=='complementarity underflow'
    else:
        assert budget!=tiny, 'nonzero complementary product displayed as zero'
        assert report['complementarity'][0]==budget/2
print('zero and minimum subnormal retained; half-subnormal report rejected')
