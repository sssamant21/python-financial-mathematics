"""Bound contrast for opaque text and outlines on the proof's solid CSS backgrounds."""
import re,sys
from pathlib import Path

css=Path(sys.argv[1]).read_text()
def luminosity(hexcolor):
    def linear(x):
        v=x/255
        return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
    return sum(c*linear(x) for c,x in zip((.2126,.7152,.0722),bytes.fromhex(hexcolor[1:])))
bg=set(re.findall(r'background:(#[0-9a-f]{6}|white)',css))
bg.discard('white')
bg.add('#ffffff')
for key,pattern,threshold in [('text',r'color:(#[0-9a-f]{6})',4.5),('outline',r'outline:3px solid (#[0-9a-f]{6})',3)]:
    colors=set(re.findall(pattern,css))
    assert len(colors)==(4 if key=='text' else 2)
    for fg in sorted(colors):
        ratio,background=min(((luminosity(b)+.05)/(luminosity(fg)+.05),b) for b in bg)
        print(key,fg,'minimum across background palette',background,round(ratio,3))
        if ratio<threshold:raise ValueError(fg)
