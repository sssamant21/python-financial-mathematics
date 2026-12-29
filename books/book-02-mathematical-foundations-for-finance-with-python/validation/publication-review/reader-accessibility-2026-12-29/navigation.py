"""Verify navigation and disclosure controls on each chapter landing page."""

import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

root = Path(sys.argv[1]).resolve()


async def test():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(
            executable_path=sys.argv[2], args=["--no-sandbox", "--disable-gpu"]
        )
        files = iter(
            sorted(root.glob("chapter-*/README.html"))
            + sorted(root.glob("book-2/chapter-*/index.html"))
            + [root / "MASTER-TOC.html"]
        )

        async def scan():
            p = await b.new_page()
            for f in files:
                for w in (320, 1280):
                    await p.set_viewport_size(dict(width=w, height=780))
                    await p.goto(f.as_uri())
                    await p.keyboard.press("Tab")
                    assert await p.evaluate(
                        "document.activeElement.matches('.skip:focus-visible')"
                    )
                    await p.keyboard.press("Enter")
                    assert await p.evaluate("document.activeElement.matches('main')")
                    await p.goto(f.as_uri())
                    await p.reload()
                    await p.keyboard.press("Tab")
                    await p.keyboard.press("Tab")
                    target = await p.evaluate("document.activeElement.href")
                    assert target and await p.evaluate(
                        "document.activeElement.matches('nav a:focus-visible')"
                    ), (f, target)
                    await p.keyboard.press("Enter")
                    await p.wait_for_url(target, timeout=5000)
                    await p.go_back()
                    assert p.url == f.as_uri()
                    detail = p.locator("details:not([hidden]) > summary")
                    if await detail.count():
                        el = detail.first
                        await el.focus()
                        before = await el.evaluate("e=>e.parentNode.open")
                        await p.keyboard.press("Space")
                        assert await el.evaluate("e=>e.parentNode.open") != before
                        await p.keyboard.press("Enter")
                        assert await el.evaluate("e=>e.parentNode.open") == before
                    print(
                        json.dumps(
                            dict(
                                page=f.relative_to(root).as_posix(),
                                width=w,
                                disclosure=bool(await detail.count()),
                                passed=True,
                            )
                        ),
                        flush=True,
                    )

        await asyncio.gather(scan(), scan())
        await b.close()


asyncio.run(test())
