"""Inspect structure and visible editorial markers on a static copy of the two books."""

import csv
import re
import sys
from pathlib import Path

from lxml import html

site = Path(sys.argv[1])
writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(
    [
        "page",
        "missing_link_text",
        "skipped_heading_levels",
        "empty_headings",
        "tables",
        "no_th",
        "no_caption",
        "no_direct_name",
        "focusable_wrapper",
        "explicit_scope",
        "editorial_markers",
        "replacement_characters",
    ]
)
for path in sorted(site.rglob("*.html")):
    tree = html.fromstring(path.read_bytes().decode("utf-8"))
    levels = [int(e.tag[1]) for e in tree.xpath("//h1|//h2|//h3|//h4|//h5|//h6")]
    tables = tree.xpath("//table")

    def empty(node):
        return not (
            node.text_content().strip()
            or node.get("aria-label")
            or node.get("aria-labelledby")
            or node.xpath('.//img[@alt!=""]')
        )

    no_name = sum(empty(e) for e in tree.xpath("//a[@href]"))
    jumps = sum(b > a + 1 for a, b in zip(levels, levels[1:]))
    blank = sum(empty(e) for e in tree.xpath("//h1|//h2|//h3|//h4|//h5|//h6"))
    text = " ".join(
        tree.xpath(
            "//main//text()[not(ancestor::pre or ancestor::code or ancestor::math)]"
        )
    )
    flags = re.findall(r"\b(?:TODO|FIXME|TBD|XXX|lorem ipsum)\b|<<<<<<<|>>>>>>>", text)
    writer.writerow(
        [
            path.relative_to(site).as_posix(),
            no_name,
            jumps,
            blank,
            len(tables),
            sum(not t.xpath(".//th") for t in tables),
            sum(not t.xpath("./caption") for t in tables),
            sum(
                not (
                    t.get("aria-label")
                    or t.get("aria-labelledby")
                    or t.xpath("./caption")
                )
                for t in tables
            ),
            sum(t.getparent().get("tabindex") == "0" for t in tables),
            sum(bool(t.xpath(".//th[@scope]")) for t in tables),
            len(flags),
            text.count("\ufffd"),
        ]
    )
