"""Exercise the actual section 14.8 acceptance helper around zero and 2."""
from pathlib import Path
import sys, math
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"chapter-14/code"))
from check_section_14_08 import close,run
run()
for value,target,want in [(1e-10,0,True),(math.nextafter(1e-10,math.inf),0,False),
                          (2+1.5e-10,2,True),(2+3e-10,2,False)]:
    try:
        close(value,target)
        passed=True
    except AssertionError:
        passed=False
    assert passed==want
    print(value,target,passed)
