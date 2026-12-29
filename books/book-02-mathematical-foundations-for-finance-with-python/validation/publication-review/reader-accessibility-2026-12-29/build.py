"""Transform a clean combined Pages export into a separate candidate."""

import html
import re
import shutil
import sys
from pathlib import Path

from lxml import html as dom

here = Path(__file__).resolve().parent
src, out = map(lambda v: Path(v).resolve(), sys.argv[1:])
if src in out.parents or out == src or out.exists():
    raise ValueError("Use a new directory outside the source")
shutil.copytree(src, out, ignore=shutil.ignore_patterns(".git"))
js = (here / "scroll.js").read_text()
css = (here / "reading.css").read_text()
for file in ["book.css", "book-2/reader.css"]:
    p = out / file
    p.write_text(p.read_text() + css, encoding="utf-8", newline="\n")
p = out / "book-2/reader.js"
p.write_text(p.read_text().split("function sizeRegions()")[0] + js)
(out / "scroll.js").write_text(js)


def title(node):
    return " ".join("".join(node.xpath(".//text()[not(ancestor::annotation)]")).split())


def caption(table, i):
    h = table.xpath(
        "preceding::*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6][1]"
    )[0]
    page = title(table.xpath("preceding::h1[1]")[0])
    subject = title(h)
    if subject != page:
        subject = page + " · " + subject
    return html.escape(f"Table {i} — {subject}", quote=False)


count = 0
for file in sorted(out.rglob("*.html")):
    s = file.read_text(encoding="utf-8")
    doc = dom.fromstring(s)
    # Distinguish current availability from earlier acceptance decisions.
    route = file.relative_to(out).as_posix()
    if (
        route
        == "book-2/chapter-01/solutions/1.15-solutions-and-reference-implementations.html"
    ):
        s = s.replace(
            "Chapter 01 — Solutions and Reference Implementations",
            "1.15 — Solutions and Reference Implementations",
        )
    if route == "MASTER-TOC.html":
        first = s.index("</h1>") + 5
        s = s[:first] + s[first:].replace("<h1 ", "<h2 ").replace("</h1>", "</h2>")
    if re.fullmatch("chapter-[0-9]+/README.html", route):
        s = s.replace(
            "Publication remains on hold.",
            "This educational edition is available online. Independent review remains open.",
        )
        s = s.replace(
            "<strong>Publication remains on hold</strong> for both the manuscript and solutions.",
            "The manuscript and solutions are online as an educational edition. Independent review remains open.",
        )
        s = s.replace(
            "Scoped review · release on hold",
            "Scoped review · published educational edition",
        )
        s = s.replace(
            "Independent acceptance and book-wide release checks remain open.",
            "Published educational edition. Independent acceptance remains open.",
        )
    if route.startswith("book-2/chapter-11/11.10-"):
        s = s.replace(
            "Sections 11.1–11.10 drafted on the unpublished review branch",
            "Sections 11.1–11.10 drafted on the review branch before publication",
        )
    if route.startswith("book-2/chapter-21/21.01-"):
        s = s.replace(
            "Hold publication pending review and an authorized decision.",
            "The educational edition is online. Independent acceptance remains pending.",
        )
    tables = doc.xpath("//table")
    if not file.is_relative_to(out / "book-2"):
        s = s.replace(
            '<main class="reader-page">', '<main id="book-content" class="reader-page">'
        )
        s = s.replace(
            '<main id="book-content"', '<main tabindex="-1" id="book-content"'
        )
        s = s.replace(
            "<body>", '<body><a class="skip" href="#book-content">Skip to content</a>'
        )
        prefix = re.search(r'href="([./]*)book.css"', s)[1]
        s = s.replace(
            "</head>", f'<script defer src="{prefix}scroll.js"></script></head>'
        )
        s = re.sub(r"<th(?=[ >])", '<th scope="col"', s)
    labels = iter(caption(t, i) for i, t in enumerate(tables, 1))
    s = re.sub("<table>", lambda m: "<table><caption>" + next(labels) + "</caption>", s)
    if s.count("<caption>") != len(tables):
        raise ValueError(file)
    count += len(tables)
    file.write_text(s, encoding="utf-8", newline="\n")
if count != 922:
    raise ValueError(count)
