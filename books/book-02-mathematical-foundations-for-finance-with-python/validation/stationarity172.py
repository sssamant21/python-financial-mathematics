from pathlib import Path
import runpy
f=runpy.run_path(str(Path(__file__).resolve().parents[1]/"chapter-17/code/section_17_02.py"))["residuals"]
# (4a+c)/50 and (a+9c)/50 vanish at these integer ratios.
bad=[]
for k in (5,11,29,101,-5,-101):
    for i,a,c in ((0,k,-4*k),(1,-9*k,k)):
        got=f(a,c,0)["stationarity"][i]
        print(a,c,i,got,"expected zero")
        if got!=0: bad.append(got)
assert not bad,bad
