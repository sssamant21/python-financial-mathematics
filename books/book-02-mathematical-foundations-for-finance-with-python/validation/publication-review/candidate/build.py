"""Build from the book root. Output must be a new directory outside the repository."""

from pathlib import Path
from html import escape
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urlsplit, unquote, quote
from lxml import html
import csv, os, re, subprocess, shutil, sys

HERE = Path(__file__).resolve().parent
SITE = Path(sys.argv[1]).resolve()
SITE.mkdir()
BASE = "https://github.com/sssamant21/python-financial-mathematics/blob/31423babafe9ebd7633c326c265e0383aa009046/"
BOOK = "books/book-02-mathematical-foundations-for-finance-with-python/"
HOME, TOC = Path("README.md"), Path("MASTER-TOC.md")
pages = [HOME, TOC, *sorted(Path(".").glob("chapter-*/**/*.md"))]
paths = {
    p: p.with_name("index.html") if p.name == "README.md" else p.with_suffix(".html")
    for p in pages
}
with (HERE.parent / "final/sections.csv").open() as f:
    sections = {Path(r["path"]): r["section"] for r in csv.DictReader(f)}
order = list(sections)
for p in Path(".").glob("chapter-*/**/*"):
    if p.suffix in {".py", ".svg", ".json"} and p.is_file():
        (SITE / p).parent.mkdir(exist_ok=True, parents=True)
        shutil.copyfile(p, SITE / p)
for asset in ["reader.css", "reader.js"]:
    shutil.copyfile(HERE / asset, SITE / asset)


def build(p):
    def local(q):
        return os.path.relpath(q, p.parent)

    def link(q, name, rel=""):
        return f'<a href="{local(paths[q])}"{rel}>{escape(name)}</a>'

    def rewrite(m):
        raw = m[2]
        u = urlsplit(raw)
        if u.scheme or not u.path:
            return m[0]
        q = Path(os.path.normpath(p.parent / unquote(u.path)))
        if not q.is_file():
            raise ValueError((p, q))
        if q in paths:
            dest = local(paths[q])
        elif (SITE / q).is_file() and q.suffix in {".py", ".svg", ".json"}:
            dest = local(q)
        else:
            dest = BASE + quote(os.path.normpath(BOOK + str(q)))
        return m[1] + dest + ("#" + u.fragment if u.fragment else "") + '"'

    res = subprocess.run(
        [
            "pandoc",
            "-f",
            "markdown+tex_math_single_backslash+tex_math_dollars+gfm_auto_identifiers+autolink_bare_uris-raw_html-implicit_figures-smart",
            "--mathml",
            "--no-highlight",
            "--wrap=none",
            "-t",
            "html5",
            str(p),
        ],
        check=True,
        text=True,
        capture_output=True,
    )
    if res.stderr:
        raise ValueError(res.stderr)
    s = re.sub(r'((?:href|src)=")([^"]+)"', rewrite, res.stdout)
    # The release checklists are records, not editable controls.
    s = (
        s.replace(
            '<label><input type="checkbox" checked="" />',
            "<span><strong>Checked</strong> · ",
        )
        .replace(
            '<label><input type="checkbox" />', "<span><strong>Unchecked</strong> · "
        )
        .replace("</label>", "</span>")
    )
    if p == TOC:
        s = re.sub(r"<h1 [^>]+>.*?</h1>", "<h1>Table of contents</h1>", s, count=1)
        s = s.replace('<h1 id="chapter-', '<h2 id="chapter-')
        s = re.sub(r'(<h2 id="chapter-.*?</)h1>', r"\1h2>", s)
    s = re.sub(r"<colgroup>.*?</colgroup>", "", s, flags=re.S)
    s = re.sub(r"<table[^>]*>", '<div class="scroll"><table>', s).replace(
        "</table>", "</table></div>"
    )
    s = re.sub(r"<th(?=[ >])", '<th scope="col"', s)

    if 'class="mermaid"' in s:
        old = re.search(r'<pre class="mermaid">.*?</pre>', s, re.S)[0]
        labels = re.findall(r"&quot;(.*?)&quot;", old)
        if len(labels) != 6:
            raise ValueError(old)
        diagram = (
            "<figure><figcaption>"
            + labels[0]
            + " draws on five modules</figcaption><ul>"
            + "".join(
                '<li><span aria-hidden="true">→</span> '
                + link(order[-8 + i], l)
                + "</li>"
                for i, l in enumerate(labels[1:])
            )
            + "</ul></figure>"
        )
        s = s.replace(
            old,
            diagram + "<details><summary>Diagram source</summary>" + old + "</details>",
        )
    s = re.sub(
        r'(<math display="(block|inline)".*?</math>)',
        r'<span class="formula \2">\1</span>',
        s,
        flags=re.S,
    )
    t = html.fromstring(s)
    title = t.xpath("//h1")[0].text_content()
    toc = ""
    for h in t.xpath("//h2[@id]"):
        for x in h.xpath(".//annotation"):
            x.drop_tree()
        toc += f'<a href="#{h.get("id")}">{escape(h.text_content())}</a>'
    nav = link(HOME, "Book 2") + link(TOC, "Contents")
    chapter = Path(p.parts[0]) / "README.md"
    label = "Reader’s guide" if p == HOME else "Curriculum"
    if chapter in paths:
        n = int(p.parts[0][-2:])
        label = f"Chapter {n:02d}"
        if p != chapter:
            nav += link(chapter, label)
    if p in sections:
        i = order.index(p)
        label += f"   /   Section {sections[p]}"
        prev = order[i - 1] if i else HOME
        nxt = order[i + 1] if i + 1 < len(order) else TOC
        nav += link(prev, "← " + sections.get(prev, "Home"), ' rel="prev"') + link(
            nxt, sections.get(nxt, "Contents") + " →", ' rel="next"'
        )
    elif p == HOME:
        nav += link(order[0], "Begin 1.1 →")
    elif p == chapter:
        first = next(q for q in order if q.parent == p.parent)
        nav += link(first, "Begin " + sections[first] + " →")
    filename = SITE / paths[p]
    filename.parent.mkdir(exist_ok=True, parents=True)
    filename.write_text(
        f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="author" content="Surendra Samant"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>{escape(title)} · Book 2</title>
<link rel="stylesheet" href="{local("reader.css")}"><script defer src="{local("reader.js")}"></script></head>
<body id="top"><a class="skip" href="#main">Skip to content</a>
<header><div class="bar"><b>Financial Mathematics <i>/</i> Python</b><span>Review draft</span></div>
<nav aria-label="Book navigation">{nav}</nav></header>
<div class="layout"><aside><details id="outline"><summary>On this page</summary><nav aria-label="On this page">{toc}</nav></details></aside>
<main id="main" tabindex="-1"><div class="label">{label}</div>{s}
<nav class="end" aria-label="Continue reading">{nav}<a href="#top">Back to top ↑</a></nav></main></div>
<footer><strong>Book 2 · © 2026 Surendra Samant</strong> · Free educational edition
<nav aria-label="Credits and reader support">
<a href="{local(paths[HOME])}#about-the-author">About the author</a>
<a href="{local(paths[HOME])}#editorial-credits">Editorial credits</a>
<a href="{local(paths[HOME])}#copyright-and-disclaimer">Copyright and disclaimer</a>
<a href="{local(paths[HOME])}#copyright-concerns-and-corrections">Copyright concerns and corrections</a>
</nav>References and repository records open online.</footer></body></html>""",
        encoding="utf-8",
    )


with ThreadPoolExecutor(5) as pool:
    list(pool.map(build, pages))
