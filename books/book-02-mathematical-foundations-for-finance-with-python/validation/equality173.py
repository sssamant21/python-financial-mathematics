from pathlib import Path
import runpy,math
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# Starting at 1/2 + 1/2, change exactly one weight by one adjacent spacing.
for y,want in [(math.nextafter(.5,0),-2**-54),(.5,0),(math.nextafter(.5,1),2**-53)]:
    got=f((.5,y),-.1,(0,0,.05),.5,0)['equality_residual']
    print(y.hex(),got,'expected',want)
    assert got==want
