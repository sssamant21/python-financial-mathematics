"""Check keyboard entry, MathML layout and horizontal travel in the staged reader."""

import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

root = Path(sys.argv[1]).resolve()
probe = """async () => {
await document.fonts.ready;
await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));
const issues=[],counts={};
function add(k){ counts[k]=(counts[k]||0)+1 }
if(document.documentElement.scrollWidth>innerWidth+1)issues.push('page overflow');
for(const el of document.querySelectorAll('pre,.scroll,.table-wrap,.formula,.math-wrap')){
 const kind=el.matches('pre')?'code':el.querySelector('table')?'table':'math';
 add(kind);
 if(!el.clientWidth){add(kind+'Hidden');continue;}
 const wide=el.scrollWidth>el.clientWidth;
 if(wide!==(el.tabIndex===0))issues.push([kind,'tab',el.scrollWidth,el.clientWidth]);
 if(wide){
  add(kind+'Wide');
  el.scrollLeft=el.scrollWidth;
  if(el.scrollLeft+el.clientWidth<el.scrollWidth-1) issues.push([kind,'unreachable']);
  el.scrollLeft=0;
 }
 if(kind==='math'){
   const m=el.querySelector('math'), b=m.getBoundingClientRect(),w=el.getBoundingClientRect();
   if(!b.width||!b.height||b.top<w.top-1||b.bottom>w.bottom+1||b.left<w.left-1||b.right>w.left+el.scrollWidth+2||el.scrollHeight>el.clientHeight+2||!m.querySelector('annotation')?.textContent.trim()||m.querySelector('merror'))
     issues.push(['math',m.querySelector('annotation')?.textContent.slice(0,65),Math.round(b.width),Math.round(b.height),el.scrollHeight-el.clientHeight,Math.round(b.left-w.left),Math.round(b.right-w.left-el.scrollWidth)]);
 }
 if(kind==='table'&&(!el.querySelector('caption')?.innerText.trim()||el.querySelector('th:not([scope=col])')))issues.push('semantics');
}
return {counts,issues}
}"""


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(
            executable_path=sys.argv[2], args=["--disable-gpu", "--no-sandbox"]
        )
        files = iter(
            [root / route for route in sys.argv[3:]] or sorted(root.rglob("*.html"))
        )

        async def scan():
            p = await b.new_page()
            errors = []
            p.on("pageerror", lambda e: errors.append(str(e)))
            for f in files:
                errors.clear()
                await p.set_viewport_size(dict(width=320, height=740))
                await p.goto(f.as_uri())
                await p.keyboard.press("Tab")
                if not await p.evaluate(
                    "document.activeElement.matches('a.skip:focus-visible')"
                ):
                    errors.append("skip")
                await p.keyboard.press("Enter")
                if not await p.evaluate("document.activeElement.matches('main')"):
                    errors.append("main")
                await p.evaluate(
                    "document.querySelectorAll('details').forEach(d=>d.open=true)"
                )
                for width in [320, 1280]:
                    if width == 1280:
                        await p.set_viewport_size(dict(width=width, height=800))
                    info = await p.evaluate(probe)
                    print(
                        json.dumps(
                            dict(
                                file=f.relative_to(root).as_posix(),
                                width=width,
                                errors=errors,
                                **info,
                            )
                        ),
                        flush=True,
                    )

        await asyncio.gather(*(scan() for _ in range(4)))
        await b.close()


asyncio.run(main())
