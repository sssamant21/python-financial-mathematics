"""At half weight, a lower-bound multiplier contributes minus half its value."""
from section_17_04 import optimal_portfolio, kkt_report

unit = float.fromhex('0x0.0000000000001p-1022')
s = optimal_portfolio(.5)
for multiplier in (0., 2*unit, unit):
    s['multipliers'] = (multiplier, 0., .05)
    if multiplier == unit:
        try:
            kkt_report(s)
        except ValueError as exc:
            assert 'complementarity residual underflow' in str(exc)
        else:
            raise AssertionError('nonzero half-subnormal reported as zero')
    else:
        assert kkt_report(s)['complementarity'][0] == -multiplier/2
print('zero, representable subnormal and underflow cases passed')
