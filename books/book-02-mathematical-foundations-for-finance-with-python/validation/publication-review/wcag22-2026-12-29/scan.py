"""Run on a clean Pages checkout. Arguments are site root, Chromium executable and axe.min.js."""

import asyncio
import json
import sys
from pathlib import Path

from playwright.async_api import async_playwright

root, chrome, axe = [Path(p).resolve() for p in sys.argv[1:4]]
inventory = sorted(root.rglob("*.html"))
assert len(inventory) == 602
files = iter(inventory)


async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(
            executable_path=str(chrome), args=["--no-sandbox", "--disable-gpu"]
        )

        async def worker():
            page = await browser.new_page(viewport={"width": 1280, "height": 900})
            await page.add_init_script(path=axe)
            for f in files:
                await page.goto(f.as_uri(), wait_until="load")
                result = await page.evaluate("""async()=>{
                  if (!document.styleSheets.length) throw Error('CSS missing');
                  await document.fonts.ready;
                  const a=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22a','wcag22aa']},resultTypes:['violations','incomplete']});
                  const summary=i=>[i.id,i.nodes.length,i.nodes[0].target,i.nodes[0].failureSummary?.slice(0,180)];
                  return {version:axe.version,passed:a.passes.length,incomplete:a.incomplete.map(summary),violations:a.violations.map(summary)}
                }""")
                print(
                    json.dumps(
                        dict(
                            page=f.relative_to(root).as_posix(),
                            browser=browser.version,
                            **result,
                        )
                    ),
                    flush=True,
                )

        await asyncio.gather(*(worker() for _ in range(5)))
        await browser.close()


asyncio.run(main())
