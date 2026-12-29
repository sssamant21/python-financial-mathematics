"""Use actual keyboard events and Chromium's accessibility tree on a static candidate."""

import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

root = Path(sys.argv[1]).resolve()


async def main():
    async with async_playwright() as pw:
        b = await pw.chromium.launch(
            executable_path=sys.argv[2], args=["--no-sandbox", "--disable-gpu"]
        )
        files = iter(
            [f for f in sorted(root.rglob("*.html")) if "<table>" in f.read_text()]
        )

        async def scan():
            p = await b.new_page(viewport={"width": 320, "height": 740})
            session = await p.context.new_cdp_session(p)
            for f in files:
                await p.goto(f.as_uri())
                await p.evaluate(
                    "document.querySelectorAll('details').forEach(d=>d.open=true)"
                )
                await p.evaluate(
                    "async()=>{await document.fonts.ready;await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))}"
                )
                nodes = (await session.send("Accessibility.getFullAXTree"))["nodes"]
                names = [
                    n.get("name", {}).get("value", "")
                    for n in nodes
                    if n.get("role", {}).get("value") == "table"
                ]
                caps = await p.locator("caption").all_text_contents()
                errors = []
                if sorted(names) != sorted(caps):
                    errors.append(["name", names, caps])
                measured = []
                for kind, sel in [
                    ("table", ".scroll,.table-wrap"),
                    ("math", ".formula,.math-wrap"),
                    ("code", "pre"),
                ]:
                    el = await p.evaluate_handle(
                        """sel=>[...document.querySelectorAll(sel)].find(e=>e.tabIndex===0&&e.scrollWidth>e.clientWidth+6)""",
                        sel,
                    )
                    if not el.as_element():
                        continue
                    await el.as_element().focus()
                    await p.keyboard.press("Shift+Tab")
                    await p.keyboard.press("Tab")
                    if not await el.evaluate(
                        "e=>e===document.activeElement&&e.matches(':focus-visible')&&getComputedStyle(e).outlineStyle!=='none'"
                    ):
                        errors.append([kind, "focus"])
                    await p.keyboard.press("ArrowRight")
                    try:
                        await p.wait_for_function(
                            "e=>e.scrollLeft>0", arg=el, timeout=1500
                        )
                    except Exception:
                        errors.append([kind, "scroll"])
                    await p.keyboard.press("Tab")
                    if await el.evaluate("e=>e===document.activeElement"):
                        errors.append([kind, "trap"])
                    measured.append(kind)
                print(
                    json.dumps(
                        dict(
                            file=f.relative_to(root).as_posix(),
                            tables=len(caps),
                            tested=measured,
                            errors=errors,
                        )
                    ),
                    flush=True,
                )

        await asyncio.gather(*(scan() for _ in range(4)))
        await b.close()


asyncio.run(main())
