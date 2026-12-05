"""Check both file entry points against separately worked settlement oracles."""
from pathlib import Path
import subprocess,sys
d=Path(__file__).parent
for name,due,raw in [('tied',252,'-0.005000000'),('non-tied',303,'0.030300000')]:
    p=d/(name+'-schedule.json')
    assert subprocess.check_output(['node',d/'check-tied-schedule.mjs',p],text=True).strip()==str(due)
    lines=subprocess.check_output([sys.executable,d/'file-settlement.py',p],text=True).splitlines()
    assert lines[-2].startswith('month 2: residual '+raw+' cents;')
    assert float(lines[-1].split()[3])==0.0  # signed zero at displayed precision; reader checks raw tolerance
    print(name,'settlement cents',due,'raw residual cents',raw,'corrected zero within tolerance')
