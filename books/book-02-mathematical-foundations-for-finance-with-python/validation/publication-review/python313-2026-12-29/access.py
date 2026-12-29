"""Run with site root, Chromium executable and local axe-core 4.10.3 JS file."""

import json
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

root, chrome, axe = map(Path, sys.argv[1:])
pages = []
for book in (root, root / "book-2"):
    pages.append(book / "index.html")
    for ch in sorted(book.glob("chapter-??")):
        files = sorted(ch.rglob("*.html"))
        pages.append(max(files, key=lambda f: f.stat().st_size))
with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=str(chrome.resolve()), args=["--no-sandbox", "--disable-gpu"]
    )
    p = b.new_page(viewport=dict(width=1280, height=800))
    for f in pages:
        p.goto(f.resolve().as_uri())
        assert p.evaluate("document.styleSheets.length>0")
        p.add_script_tag(path=str(axe))
        r = p.evaluate(
            """async()=>{let a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {version:axe.version,passed:a.passes.length,review:a.incomplete.map(i=>i.id),violations:a.violations.map(i=>[i.id,i.nodes.length,i.nodes[0].target,i.nodes[0].failureSummary])}}"""
        )
        print(
            json.dumps(
                dict(page=f.relative_to(root).as_posix(), browser=b.version, **r)
            ),
            flush=True,
        )
    b.close()
