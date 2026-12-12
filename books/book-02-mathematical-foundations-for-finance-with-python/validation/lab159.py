"""Check the lab's emitted JSON using the one-dimensional shock path."""
from decimal import Decimal as D,localcontext
from pathlib import Path
import json,math,subprocess,sys
code=Path(__file__).resolve().parents[1]/'chapter-15/code'
report=json.loads(subprocess.check_output([sys.executable,'-B','section_15_09.py'],cwd=code))
with localcontext() as ctx:
    ctx.prec=70
    for order in ('first','second'):
        errors=[]
        for i,(s,k) in enumerate(((1,D(1)),(-1,D('.5')))):
            # V(z)=k*(1000+100z)*exp(s*(.1+.045z+.005z²)).
            v=k*(s*D('.1')).exp()
            a=s*D('.045')
            change=v*(100+1000*a)
            if order=='second':
                change+=v*(100*a+1000*(s*D('.005')+a*a/2))
            exact=k*(1100*(s*D('.15')).exp()-1000*(s*D('.1')).exp())
            err=change-exact
            for prefix,val in (('',err),('absolute_',abs(err))):
                assert math.isclose(report[prefix+order+'_order_errors'][i],float(val),abs_tol=1e-12)
            errors.append(err)
        total=sum(errors)
        for prefix,val in (('',total),('absolute_',abs(total))):
            assert math.isclose(report[prefix+'portfolio_'+order+'_order_error'],float(val),abs_tol=1e-12)
print('Both Taylor orders: signed and absolute errors match for both instruments and portfolio')
