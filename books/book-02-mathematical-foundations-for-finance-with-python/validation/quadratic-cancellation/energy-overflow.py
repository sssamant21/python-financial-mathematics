"""Representability is required for returned norms, not their squares."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'chapter-14/code'))
from section_14_07 import low_rank_diagonal_exposure as solve
m=sys.float_info.max
bad=False
for a,b,k,norm,share in [(m,0,0,m,0),(m,m,1,m,.5),(m,m,2,0,1),(m,m,0,None,0)]:
    try:
        report=solve(a,b,k)
    except ValueError as exc:
        print(k,'rejection:',exc)
        bad|=norm is not None or 'Frobenius' not in str(exc)
    else:
        json.dumps(report,allow_nan=False)
        assert report['frobenius_error']==report['spectral_error']==norm
        assert report['retained_squared_energy_fraction']==share
        print(k,'finite norm',norm,'share',share)
raise SystemExit(bad)
