import math,runpy
from fractions import Fraction
from pathlib import Path
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/'chapter-17/code/section_17_03.py'))['kkt_report']
# Neighbor above 2^-54 is (2^52+1)/2^106.
for mul in (-3,3):
    for x,n in [(2**-54,2**52),(math.nextafter(2**-54,1),2**52+1)]:
        want=float(Fraction(mul*(n-2**106),2**106))
        got=f((x,1),0,(0,0,mul),1,0)['complementarity'][2]
        print(mul,x.hex(),got.hex(),want.hex())
        assert got==want
