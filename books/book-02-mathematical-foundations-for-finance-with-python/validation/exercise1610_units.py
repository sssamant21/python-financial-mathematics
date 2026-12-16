import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'chapter-16/code'))
import section_16_10 as m
rows=[(1,750),(2,1125)]
# Raw errors +250,-125 cancel in the time-weighted gradient.
assert m.residuals(0,rows)==(250,-125)
assert m.loss(0,rows)==5/128 and m.gradient(0,rows)==0 and m.hessian(rows)==5
report=m.assessment()
assert report['acceptance_scope']=='synthetic_numerical_only'
assert not report['runtime_certified'] and not report['independent_review_completed']
assert 'price units' in report['calibration_units']
print('Stationary with nonzero normalized loss 5/128; report identifies price units and synthetic scope.')
