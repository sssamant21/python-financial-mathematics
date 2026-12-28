"""Test the combined site at the GitHub project prefix on loopback. Supply site and Chromium."""

import asyncio, threading, sys, json
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.async_api import async_playwright

if not __debug__:
    raise RuntimeError("Run without optimization")
site = Path(sys.argv[1]).resolve()
assert site.name == "python-financial-mathematics"


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kw):
        super().__init__(*args, directory=site.parent, **kw)

    def log_message(self, *args):
        pass


srv = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
base = f"http://127.0.0.1:{srv.server_port}/{site.name}/"


async def run():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(
            executable_path=sys.argv[2],
            args=["--no-sandbox", "--disable-gpu", "--disable-back-forward-cache"],
        )
        files = iter(sorted(site.rglob("*.html")))

        async def check():
            for f in files:
                for attempt in range(3):
                    p = await b.new_page(viewport={"width": 320, "height": 780})
                    errors = []
                    p.on("requestfailed", lambda r: errors.append(r.url))
                    p.on("pageerror", lambda e: errors.append(str(e)))
                    p.on(
                        "response",
                        lambda r: errors.append(r.url) if r.status >= 400 else None,
                    )
                    try:
                        path = f.relative_to(site).as_posix()
                        res = await p.goto(base + path)
                        assert res.status == 200 and not errors, (path, errors)
                        m = await p.evaluate(
                            """()=>({title:document.title,by:document.querySelector('meta[name=author]')?.content,css:document.styleSheets.length,overflow:document.documentElement.scrollWidth-innerWidth,links:[...document.querySelectorAll('footer a')].map(a=>a.href),footer:document.querySelector('footer')?.textContent})"""
                        )
                        assert (
                            m["title"]
                            and m["css"]
                            and m["by"] == "Surendra Samant"
                            and "© 2026 Surendra Samant" in m["footer"]
                        ), (path, m)
                        if path.startswith("book-2/"):
                            assert m["links"] == [base + "index.html"] + [
                                base + "book-2/index.html#" + k
                                for k in (
                                    "about-the-author",
                                    "editorial-credits",
                                    "copyright-and-disclaimer",
                                    "copyright-concerns-and-corrections",
                                )
                            ]
                            assert not m["overflow"], path
                        print(json.dumps([path, res.status, m["overflow"]]), flush=True)
                        break
                    except Exception as exc:
                        print(f, exc, file=sys.stderr)
                        if attempt == 2:
                            raise
                    finally:
                        await p.close()

        await asyncio.gather(*[check() for _ in range(3)])
        for width in (320, 1280):
            p = await b.new_page(viewport={"width": width, "height": 780})
            await p.goto(base)
            assert await p.evaluate("document.documentElement.scrollWidth===innerWidth")
            await p.locator('nav a[href="book-2/index.html"]').focus()
            await p.keyboard.press("Enter")
            await p.wait_for_url(base + "book-2/index.html")
            assert "By Surendra Samant" in await p.locator("main").inner_text()
            await p.locator('header a[href*="1.01-"]').click()
            await p.locator('footer a[href$="#copyright-and-disclaimer"]').click()
            await p.wait_for_url(base + "book-2/index.html#copyright-and-disclaimer")
            assert await p.locator("#copyright-and-disclaimer").is_visible()
            await p.locator("footer a", has_text="Book 1").click()
            await p.wait_for_url(base + "index.html")
            await p.locator('footer a[href="copyright-and-corrections.html"]').click()
            await p.wait_for_url(base + "copyright-and-corrections.html")
            print(json.dumps(["roundtrip", width]), flush=True)
            await p.close()
        await b.close()


asyncio.run(run())
