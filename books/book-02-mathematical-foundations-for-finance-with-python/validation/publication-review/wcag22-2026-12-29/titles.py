"""Prepare the Book 1 title correction in a separate review copy."""

import sys
from pathlib import Path
from shutil import copytree, ignore_patterns

from lxml import html

site, out = (Path(p).resolve() for p in sys.argv[1:])
if site in out.parents or out.exists():
    raise ValueError("Use a new output directory outside the site")
copytree(site, out, ignore=ignore_patterns(".git"))
old = "Book 1 — Python Foundations for Financial Mathematics"
for name, role in [
    ("README.html", "Overview and chapter progress"),
    ("MASTER-TOC.html", "Master table of contents"),
]:
    file = out / name
    s = file.read_text(encoding="utf-8")
    for tag in ["title", "h1"]:
        text = f">{old}</{tag}>"
        if s.count(text) != 1:
            raise ValueError(name)
        s = s.replace(text, f">{role} · {old}</{tag}>")
    file.write_text(s, encoding="utf-8", newline="\n")
titles = [html.parse(str(f)).findtext(".//title") for f in out.rglob("*.html")]
if len(set(titles)) != 602 or len(titles) != 602 or not all(titles):
    raise ValueError("Check missing or duplicate titles")
print("602 unique document titles")
