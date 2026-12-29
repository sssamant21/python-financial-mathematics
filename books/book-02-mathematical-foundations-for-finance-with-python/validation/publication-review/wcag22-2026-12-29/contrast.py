"""Inspect text color pairs in the axe sample. Does not inspect images or interaction states."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

base, chrome = map(Path, sys.argv[1:])
script = """() => {
const lum=c=>c.slice(0,3).map(x=>x/255).map(x=>x<=0.04045?x/12.92:((x+0.055)/1.055)**2.4).reduce((s,x,i)=>s+x*[0.2126,0.7152,0.0722][i],0);
const rgb=s=>(s.match(/[.0-9]+/g)||[]).map(Number);
let pairs={},skip=0,checked=0;
for(const e of document.body.querySelectorAll('*')){
 if(![...e.childNodes].some(n=>n.nodeType===3&&n.data.trim())||!e.getClientRects().length)continue;
 let fg=rgb(getComputedStyle(e).color), bg;
 for(let t=e;t;t=t.parentElement){
   let s=getComputedStyle(t);
   if(s.backgroundImage!=='none'||s.opacity!=='1'){bg=null;break}
   bg=rgb(s.backgroundColor); if(bg.length===3||bg[3]!==0)break;
 }
 if(fg.length!==3||!bg||bg.length!==3){skip++;continue}
 let a=lum(fg),b=lum(bg); pairs[fg+' on '+bg]=(Math.max(a,b)+.05)/(Math.min(a,b)+.05); checked++;
}
return {checked,skip,pairs};
}"""
with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=str(chrome.resolve()), args=["--no-sandbox", "--disable-gpu"]
    )
    p = b.new_page(viewport={"width": 1280, "height": 900})
    for file in sorted(base.rglob("*.html")):
        p.goto(file.resolve().as_uri())
        p.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        p.evaluate("document.fonts.ready.then(()=>true)")
        result = p.evaluate(script)
        ratios = result.pop("pairs")
        low = min(ratios, key=ratios.get)
        print(
            json.dumps(
                dict(
                    page=file.relative_to(base).as_posix(),
                    minimum=ratios[low],
                    pair=low,
                    **result,
                )
            ),
            flush=True,
        )
    b.close()
