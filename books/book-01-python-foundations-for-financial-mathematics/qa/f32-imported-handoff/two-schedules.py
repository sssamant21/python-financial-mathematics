"""Check both file entry points against separately worked settlement oracles."""
from pathlib import Path
import subprocess,sys
d=Path(__file__).parent
# The third payment leaves exactly 200 cents accruing 2 cents.
# Thus the two-month rounding discrepancy carries one more factor of 1.01.
for name,horizon,due,raw in [('one-month',1,354,'-0.500000000'),
                             ('zero-payment',2,358,'-0.965000000'),
                             ('early',3,824,'0.240800000'),
                             ('catch-up',3,828,'0.301000000'),
                             ('tied',2,252,'-0.005000000'),
                             ('non-tied',2,303,'0.030300000'),
                             ('three-month',3,202,'-0.005050000')]:
    p=d/(name+'-schedule.json')
    assert subprocess.check_output(['node',d/'check-tied-schedule.mjs',p],text=True).strip()==str(due)
    lines=subprocess.check_output([sys.executable,d/'file-settlement.py',p],text=True).splitlines()
    assert lines[-2].startswith(f'month {horizon}: residual '+raw+' cents;')
    assert float(lines[-1].split()[3])==0.0  # signed zero at displayed precision; reader checks raw tolerance
    print(name,'settlement cents',due,'raw residual cents',raw,'corrected zero within tolerance')
