"""Exercise the inline manuscript expression; oracle counts common price ticks."""
from fractions import Fraction
from pathlib import Path
import re
doc,=Path(__file__).resolve().parents[2].glob('chapter-21/21.09*')
expr,=re.findall(r'retain both validated close strings and compute `([^`]+)`',doc.read_text())
for start,end,left,right in [('12.3','12.30045',1230000,1230045),('12.30045','12.3',1230045,1230000),('1.20000','1.2',12,12),('9007199254740992.0','9007199254740992.01',900719925474099200,900719925474099201)]:
    assert expr=='(Fraction(end) - Fraction(start)) / Fraction(start)'
    got=eval(expr,{'__builtins__':{},'Fraction':Fraction,'start':start,'end':end})
    assert got==Fraction(right-left,left)
    print(start,end,got)
