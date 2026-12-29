"""Summarize published features and ambiguity candidates. Run on a clean Pages checkout."""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from lxml import html

root = Path(sys.argv[1])
counts = Counter()
links = defaultdict(set)
titles = defaultdict(list)
examples = []
for f in sorted(root.rglob("*.html")):
    p = f.relative_to(root).as_posix()
    tree = html.fromstring(f.read_text(encoding="utf-8"))
    counts["pages"] += 1
    for tag in [
        "main",
        "h1",
        "form",
        "input",
        "button",
        "textarea",
        "select",
        "audio",
        "video",
        "embed",
        "object",
        "canvas",
        "iframe",
        "img",
        "svg",
        "details",
        "script",
        "table",
        "math",
        "pre",
        "a",
    ]:
        counts[tag] += len(tree.xpath("//" + tag))
    for key, query in {
        "custom_controls": '//*[@role="button" or @role="slider" or @role="checkbox" or @role="textbox"]',
        "no_english_language": '/html[not(@lang="en")]',
        "refresh": '//meta[translate(@http-equiv,"REFSH","refsh")="refresh"]',
        "accesskey": "//*[@accesskey]",
        "event_handlers": "//*[@onclick or @onkeydown or @onfocus or @onchange]",
        "aria_live": '//*[@aria-live or @role="status"]',
        "positive_tabindex": "//*[@tabindex>0]",
        "named_images": "//img[normalize-space(@alt)]",
        "code_links": '//a[contains(@href,".py")]',
        "prefers_new_window": '//a[@target="_blank"]',
        "no_title": "/html[not(head/title[normalize-space()])]",
        "untitled_links": "//a[not(normalize-space()) and not(@aria-label) and not(img[@alt])]",
        "skip": '//a[@class="skip"]',
    }.items():
        counts[key] += len(tree.xpath(query))
    title = tree.findtext(".//title")
    titles[title].append(p)
    for e in tree.xpath("//a"):
        label = " ".join(e.text_content().split())
        if label.lower() in {"here", "click here", "more", "link", "read more", "this"}:
            examples.append([p, label, e.get("href")])
        if e.get("href", "").startswith("http"):
            links[label].add(e.get("href"))
print(
    json.dumps(
        dict(
            counts=counts,
            duplicate_titles=[v for v in titles.values() if len(v) > 1],
            generic_links=examples,
        ),
        indent=2,
    )
)
