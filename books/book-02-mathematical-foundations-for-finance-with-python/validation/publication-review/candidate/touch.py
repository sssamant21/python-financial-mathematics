"""Touch emulation in Chromium. Arguments: site path and Chromium executable."""

from pathlib import Path
from playwright.sync_api import sync_playwright
import sys

if not __debug__:
    raise RuntimeError("Run without optimization")
root = Path(sys.argv[1]).resolve()
with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=sys.argv[2], args=["--no-sandbox", "--disable-gpu"]
    )
    p = b.new_page(
        is_mobile=True,
        has_touch=True,
        viewport={"width": 390, "height": 844},
        device_scale_factor=2,
    )
    for chapter in range(1, 22):
        p.goto(
            next((root / f"chapter-{chapter:02}").glob(f"{chapter}.01-*.html")).as_uri()
        )
        assert p.evaluate(
            'innerWidth==390 && document.documentElement.scrollWidth==390 && !document.querySelector("#outline").open'
        )
        p.locator("#outline summary").tap()
        p.locator("#outline a").first.tap()
        assert p.evaluate("!!document.getElementById(location.hash.slice(1))")
        p.locator("header [rel=next]").tap()
        p.wait_for_url(f"**/{chapter}.02-*.html")
        assert p.evaluate("document.documentElement.scrollWidth==390")
        print(chapter, flush=True)
    b.close()
