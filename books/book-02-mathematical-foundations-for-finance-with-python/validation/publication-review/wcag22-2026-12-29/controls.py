"""Test native checkboxes and text spacing on the published reader."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

root, chrome = [Path(x).resolve() for x in sys.argv[1:]]
sample = {root / "index.html", root / "book-2/index.html"}
for book in (root, root / "book-2"):
    for chapter in book.glob("chapter-??"):
        sample.add(max(sorted(chapter.rglob("*.html")), key=lambda p: p.stat().st_size))
for f in root.rglob("*.html"):
    if "<input" in f.read_text(encoding="utf-8"):
        sample.add(f)
with sync_playwright() as pw:
    browser = pw.chromium.launch(
        executable_path=str(chrome), args=["--disable-gpu", "--no-sandbox"]
    )
    p = browser.new_page(viewport={"width": 320, "height": 740})
    for f in sorted(sample):
        p.goto(f.as_uri())
        p.evaluate("document.querySelectorAll('details').forEach(d=>d.open=true)")
        boxes = p.locator("input[type=checkbox]")
        issues = []
        for i in range(boxes.count()):
            box = boxes.nth(i)
            box.focus()
            before = box.is_checked()
            p.keyboard.press("Space")
            if before == box.is_checked() or not box.evaluate(
                "e=>e.labels.length>0 && e.labels[0].innerText.trim().length>0 && e.matches(':focus-visible') && getComputedStyle(e).outlineStyle!=='none'"
            ):
                issues.append(i)
            p.keyboard.press("Space")
            if before != box.is_checked():
                issues.append(i)
        p.add_style_tag(
            content="""*:not(math,math *){line-height:1.5!important;letter-spacing:.12em!important;word-spacing:.16em!important}p{margin-bottom:2em!important}"""
        )
        p.evaluate(
            "async()=>{await document.fonts.ready; await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}"
        )
        clip = p.evaluate(
            """()=>[...document.querySelectorAll('main *,nav *,footer *')].filter(e=>e.clientWidth&&e.clientHeight&&((e.scrollWidth>e.clientWidth+2&&['hidden','clip'].includes(getComputedStyle(e).overflowX))||(e.scrollHeight>e.clientHeight+2&&['hidden','clip'].includes(getComputedStyle(e).overflowY)))).map(e=>e.tagName)"""
        )
        print(
            json.dumps(
                dict(
                    page=f.relative_to(root).as_posix(),
                    boxes=boxes.count(),
                    issues=issues,
                    clipped=clip,
                    overflow=p.evaluate(
                        "document.documentElement.scrollWidth>innerWidth+1"
                    ),
                )
            ),
            flush=True,
        )
    browser.close()
