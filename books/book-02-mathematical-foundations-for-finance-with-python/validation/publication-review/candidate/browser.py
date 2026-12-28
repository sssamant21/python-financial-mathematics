"""Run with site directory, Chromium executable, axe-core JS file and new JSONL file."""

import asyncio, sys, json
from pathlib import Path
from playwright.async_api import async_playwright

root = Path(sys.argv[1]).resolve()
axe = Path(sys.argv[3]).read_text()
sizes = [1280, 390, 320]
geometry = """() => {
sizeRegions();
const all=s=>Array.from(document.querySelectorAll(s)), maths=all('math');
const missing=maths.filter(e=>!e.getBoundingClientRect().width||!e.getBoundingClientRect().height||e.querySelector('merror'));
const problems=all('pre,.scroll,.formula').filter(e=>
  (e.scrollWidth-e.clientWidth>0 && e.tabIndex!=0) || e.scrollHeight-e.clientHeight>2);
const gap=all('h1,h2,h3,p,li,td,th').filter(e=>!e.closest('.scroll') && e.scrollWidth>e.clientWidth+3 && e.clientWidth>0);
const colors=new Set();
for(const m of maths){
 let p=m, bg;
 do {bg=getComputedStyle(p).backgroundColor;p=p.parentElement;}while(bg=='rgba(0, 0, 0, 0)'&&p);
 colors.add(getComputedStyle(m).color+'/'+bg);
}
return {colors:[...colors],width:innerWidth,excess:document.documentElement.scrollWidth-innerWidth,math:maths.length,
 badMath:missing.length,groups:all('[role=group]').length,
 overflow:problems.length,unexpected:gap.length,
 samples:[...problems,...gap].slice(0,2).map(e=>[e.tagName,e.scrollWidth-e.clientWidth,e.scrollHeight-e.clientHeight,e.textContent.slice(0,38)]),
 heading:all('h1').length,tables:all('table').length,pre:all('pre').length,
 anchors:all('a[href^="#"]').filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).length,
 outlineOpen:document.querySelector('#outline').open,imgs:all('img').filter(i=>!i.complete||!i.naturalWidth||!i.alt).length};
}"""
scan = """async()=>{const a=await axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag21a','wcag22aa','best-practice']}});
return {violations:a.violations.map(v=>[v.id,v.nodes.length,v.nodes[0].html.slice(0,120)]),
manual:a.incomplete.map(v=>[v.id,v.nodes.length,v.nodes[0].html.slice(0,70)]),passes:a.passes.length}}"""


async def main():
    files = iter([root / p for p in sys.argv[5:]] or sorted(root.rglob("*.html")))
    async with async_playwright() as pw:
        b = await pw.chromium.launch(
            executable_path=sys.argv[2], args=["--no-sandbox", "--disable-gpu"]
        )

        async def worker():
            page = await b.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            page.on("requestfailed", lambda req: errors.append(req.url))
            for f in files:
                errors.clear()
                data = {
                    "page": str(f.relative_to(root)),
                    "views": [],
                    "browser": b.version,
                }
                for width in sizes:
                    await page.set_viewport_size({"width": width, "height": 830})
                    await page.goto(url + f.relative_to(root).as_posix())
                    await page.evaluate("document.fonts.ready")
                    data["views"].append(await page.evaluate(geometry))
                await page.evaluate(axe + "\n;void 0")
                data["axe"] = await page.evaluate(scan)
                data["errors"] = list(errors)
                print(json.dumps(data), file=log, flush=True)
            await page.close()

        await asyncio.gather(*[worker() for _ in range(4)])
        await b.close()


from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import threading


class Static(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=root, **kwargs)

    def log_message(self, *args):
        pass


srv = ThreadingHTTPServer(("127.0.0.1", 0), Static)
url = "http://127.0.0.1:%d/" % srv.server_port
threading.Thread(target=srv.serve_forever, daemon=True).start()
with open(sys.argv[4], "x") as log:
    asyncio.run(main())
