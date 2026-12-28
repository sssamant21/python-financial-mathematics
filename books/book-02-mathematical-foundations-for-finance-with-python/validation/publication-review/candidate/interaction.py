"""Offline keyboard, zoom/reflow and CSS contrast checks. Arguments: site path, Chromium."""

from playwright.sync_api import sync_playwright
from pathlib import Path
import re, sys, json

if not __debug__:
    raise RuntimeError("Run without optimization")
root = Path(sys.argv[1]).resolve()


def lum(s):
    rgb = [int(i) / 255 for i in re.findall(r"\d+", s)]
    assert len(rgb) == 3, s
    return sum(
        w * (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
        for w, v in zip((0.2126, 0.7152, 0.0722), rgb)
    )


def ratio(pair):
    a, b = sorted(map(lum, pair.split("/")))
    return (b + 0.05) / (a + 0.05)


colors = set()
with sync_playwright() as pw:
    b = pw.chromium.launch(
        executable_path=sys.argv[2], args=["--no-sandbox", "--disable-gpu"]
    )
    p = b.new_page(viewport={"width": 320, "height": 740})
    for path in sorted(root.rglob("*.html")):
        p.goto(path.as_uri())
        colors.update(p.evaluate("""()=>{
    const pairs=new Set();
    document.querySelector('#outline').open=true;
    document.querySelectorAll('body *').forEach(e=>{
     if(!e.getClientRects().length || !Array.from(e.childNodes).some(n=>n.nodeType==3&&n.textContent.trim())) return;
     let parent=e,bg;
     do {bg=getComputedStyle(parent).backgroundColor;parent=parent.parentElement}
     while (bg=='rgba(0, 0, 0, 0)' && parent);
     pairs.add(getComputedStyle(e).color+'/'+bg);
    });return [...pairs];
  }"""))
    print(
        json.dumps({pair: round(ratio(pair), 3) for pair in sorted(colors)}), flush=True
    )
    assert min(map(ratio, colors)) >= 4.5
    for width in [320, 1280]:
        for i in range(1, 22):
            path = next((root / f"chapter-{i:02}").glob(f"{i}.01-*.html"))
            p = b.new_page(viewport={"width": width, "height": 740})
            p.goto(path.as_uri())
            key = p.keyboard.press
            key("Tab")
            assert p.evaluate('document.activeElement.matches(".skip:focus-visible")')
            key("Enter")
            assert p.evaluate('document.activeElement.id=="main"')
            toc = p.locator("#outline summary")
            toc.focus()
            key("Enter")
            if width == 1280:
                key("Enter")
            key("Tab")
            assert p.evaluate('document.activeElement.matches("#outline a")')
            key("Enter")
            assert p.evaluate("!!document.getElementById(location.hash.slice(1))")
            p.locator("header [rel=next]").focus()
            key("Enter")
            p.wait_for_url(f"**/{i}.02-*.html")
            p.locator("header [rel=prev]").focus()
            key("Enter")
            p.wait_for_url(path.as_uri())
            p.close()
        print("Navigation passed", width, 21, flush=True)
    p = b.new_page()
    p.set_viewport_size({"width": 320, "height": 740})
    for page, selector in [
        ("1.01-", "pre"),
        ("4.03-", ".formula"),
        ("1.08-", ".scroll"),
    ]:
        p.goto(next(root.rglob(page + "*.html")).as_uri())
        p.evaluate("sizeRegions()")
        el = p.locator(selector + "[tabindex]").first
        el.focus()
        p.keyboard.press("ArrowRight")
        p.wait_for_function("e=>e.scrollLeft>0", arg=el.element_handle(), timeout=3000)
        p.keyboard.press("Tab")
        assert el.evaluate("e=>e!=document.activeElement")
        print("Keyboard scroll passed", selector, flush=True)
    for prefix in ["1.01-", "3.02-", "4.03-", "7.07-", "14.05-", "21.02-", "21.10-"]:
        p.goto(next(root.rglob(prefix + "*.html")).as_uri())
        p.evaluate("document.documentElement.style.fontSize='200%';sizeRegions()")
        assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"), prefix
    print("Double root font passed", 7)
    b.close()
