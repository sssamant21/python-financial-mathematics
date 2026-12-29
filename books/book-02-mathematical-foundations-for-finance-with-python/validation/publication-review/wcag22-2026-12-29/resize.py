"""Exercise doubled font sizes on a chapter-spanning browser sample."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

root, chrome = map(Path, sys.argv[1:])
sample = [root / "index.html", root / "book-2/index.html"]
for book in (root, root / "book-2"):
    for ch in sorted(book.glob("chapter-??")):
        sample.append(max(sorted(ch.rglob("*.html")), key=lambda x: x.stat().st_size))
with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=str(chrome.resolve()), args=["--disable-gpu", "--no-sandbox"]
    )
    p = b.new_page(viewport={"width": 1280, "height": 800})
    for f in sample:
        p.goto(f.resolve().as_uri())
        p.evaluate("""()=>{document.querySelectorAll('details').forEach(e=>e.open=true);
        const nodes=[...document.querySelectorAll('body,body *:not(math *,script,style)')];
        const sizes=nodes.map(e=>parseFloat(getComputedStyle(e).fontSize));
        nodes.forEach((e,i)=>e.style.setProperty('font-size',2*sizes[i]+'px','important'))}""")
        p.evaluate(
            "async()=>{await document.fonts.ready;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}"
        )
        result = p.evaluate(
            """()=>({pageOverflow:document.documentElement.scrollWidth>innerWidth+1,clip:[...document.querySelectorAll('main *,nav *,footer *')].filter(e=>e.clientHeight&&e.clientWidth&&(e.scrollWidth>e.clientWidth+2&&['hidden','clip'].includes(getComputedStyle(e).overflowX)||e.scrollHeight>e.clientHeight+2&&['hidden','clip'].includes(getComputedStyle(e).overflowY))).map(e=>e.tagName)})"""
        )
        print(
            json.dumps(dict(page=f.relative_to(root).as_posix(), **result)), flush=True
        )
    b.close()
