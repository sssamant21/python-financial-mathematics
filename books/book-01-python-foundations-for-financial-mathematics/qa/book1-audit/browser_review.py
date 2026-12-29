"""Usage: python browser_review.py HTML_DIR CHROMIUM AXE_MIN_JS [--reflow]
Run offline on trusted proof files only. Requires Playwright and axe-core.
"""
from pathlib import Path
import sys,json
from playwright.sync_api import sync_playwright

if not __debug__:
    raise RuntimeError("Assertions required")
root=Path(sys.argv[1]).resolve()
def path(prefix):
    matches=list(root.rglob(prefix+'*.html'))
    assert len(matches)==1,prefix
    return matches[0].as_uri()

with sync_playwright() as w:
    b=w.chromium.launch(executable_path=sys.argv[2],args=['--disable-gpu','--single-process','--no-zygote'])
    p=b.new_page(viewport=dict(width=320,height=640),reduced_motion='reduce',offline=True)
    print('Chromium',b.version,flush=True)
    if '--reflow' in sys.argv:
        pages=sorted(root.rglob('*.html'))
        assert len(pages)==(360 if (root/"copyright-and-corrections.html").exists() else 359)
        for f in pages[int(sys.argv[5])::int(sys.argv[6])] if len(sys.argv)==7 else pages:
            p.goto(f.as_uri())
            assert p.evaluate("document.documentElement.scrollWidth <= innerWidth"),f
            assert p.evaluate("""()=>[...document.querySelectorAll('pre,.math-wrap,.table-wrap')]
                .every(el=>el.tabIndex===0 && el.getAttribute('aria-label'))"""),f
        if len(sys.argv)==7:
            print('PASS shard',sys.argv[5],len(pages[int(sys.argv[5])::int(sys.argv[6])]),'pages at 320 CSS pixels and labeled tab stops')
            sys.exit(0)
        print('PASS',len(pages),'pages at 320 CSS pixels and focusable code, math and table containers')
    def tab(reverse=False):
        p.keyboard.press('Shift+Tab' if reverse else 'Tab')
        return p.evaluate("""()=>{let e=document.activeElement;return [e.tagName,e.innerText.slice(0,32),getComputedStyle(e).outlineStyle]}""")
    p.goto(path('index'))
    assert tab()==['A','Book contents','solid']
    has_notices=p.locator('#copyright').count()==1
    if has_notices:
        assert tab()[1].startswith('Report a copyright concern')
    assert tab()[1] in ('Manuscript index','Book overview')
    if has_notices:
        assert tab(True)[1].startswith('Report a copyright concern')
    assert tab(True)[1]=='Book contents'
    if has_notices:tab()
    for _ in range(4): link=tab()
    assert link[1].startswith('1.1 '),link
    p.keyboard.press('Enter')
    p.wait_for_url('**/1.01-*.html')
    assert tab()[1]=='Book contents'
    assert tab()[1]=='Chapter index'
    p.keyboard.press('Enter')
    p.wait_for_url('**/chapter-01/README.html')
    assert tab()[1]=='Book contents'
    p.keyboard.press('Enter')
    p.wait_for_url('**/index.html')
    print('PASS Tab, Shift+Tab, Enter from index to lesson, chapter and back')
    for pat,selector in [('2.12-','pre'),('1.09-','.math-wrap'),('7.13-','.table-wrap')]:
        p.goto(path(pat))
        for n in range(120):
            item=tab()
            if p.evaluate("""s=>{let e=document.activeElement;return e.matches(s)&&
                (e.scrollWidth>e.clientWidth+1)}""",selector):break
        else:raise AssertionError(pat)
        assert item[2]=='solid'
        if selector:
            p.keyboard.press('ArrowRight')
            p.wait_for_function('document.activeElement.scrollLeft>0',timeout=3000)
        p.evaluate('window.checkFocus=document.activeElement')
        tab()
        assert p.evaluate('window.checkFocus!==document.activeElement')
        tab(True)
        assert p.evaluate('window.checkFocus===document.activeElement')
        print('PASS',pat,selector,'focus, leave and return', 'horizontal scroll')
    p.goto(path('11.14-'))
    assert '$57.42 in total interest, versus $9.74 for period 20.' in p.locator('main').inner_text()
    print('PASS currency example 11.14')
    p.goto(path('9.01-'))
    ax=p.context.new_cdp_session(p)
    roles={n['role']['value'] for n in ax.send('Accessibility.getFullAXTree')['nodes'] if not n['ignored']}
    assert {'navigation','main','heading','link','MathMLMath'}<=roles,sorted(roles)
    print('PASS navigation, main, headings, links and MathML exposed')
    violations=[]
    for width in (320,1280):
        p.set_viewport_size(dict(width=width,height=800))
        for pat in (('copyright-and-corrections',) if has_notices else ()) + ('index','1.09-','2.12-','4.14-solutions','7.13-','9.01-','11.14-','12.03-','15.05-','18.12-','20.08-','21.06-'):
            p.goto(path(pat))
            p.add_script_tag(path=sys.argv[3])
            result=p.evaluate("""async()=>{let r=await axe.run(document,{runOnly:{type:'tag',
                values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}})
                return {version:axe.version,violations:r.violations.map(x=>[x.id,x.nodes.length]),
                        incomplete:r.incomplete.map(x=>x.id)}}""")
            print(width,pat,json.dumps(result),flush=True)
            if result['violations']:violations.append((width,pat))
    assert not violations,violations
