"""Build a new directory from the pinned Pages tree and a verified Book 2 reader. Never deploy."""

import os, subprocess, sys, shutil
from pathlib import Path
from hashlib import sha256
from urllib.parse import urlsplit, unquote, parse_qs
from lxml import html
import json
from collections import Counter

if not __debug__:
    raise RuntimeError("Do not disable checks")
base = "fb21fe28372158aee08045302285fca37a84a030"
book = Path(sys.argv[1]).resolve()
out = Path(sys.argv[2]).resolve()
if out.is_relative_to(book) or out.is_relative_to(Path.cwd().resolve()):
    raise ValueError("Choose a fresh directory outside both inputs")
out.mkdir()
files = subprocess.check_output(
    ["git", "ls-tree", "--full-tree", "-r", "--name-only", base], text=True
).splitlines()
assert len(files) == 362 and ".nojekyll" in files
assert not any(p.startswith("book-2/") for p in files)
import tarfile, io

with tarfile.open(
    fileobj=io.BytesIO(
        subprocess.check_output(
            [
                "git",
                "-C",
                subprocess.check_output(
                    ["git", "rev-parse", "--show-toplevel"], text=True
                ).strip(),
                "archive",
                base,
            ]
        )
    )
) as tar:
    tar.extractall(out, filter="data")
original = {p: (out / p).read_bytes() for p in files}
assert (
    sha256(original["index.html"]).hexdigest()
    == "70ed5cee842818d33eb7d430fa690964a1d521d93359883e3c7eab245d67dd2a"
)
dest = out / "book-2"
shutil.copytree(book, dest)
link = '<a href="book-2/index.html">Book 2 — Mathematical Foundations</a>'.encode()
marker = b'<a href="index.html">Book contents</a>'
assert original["index.html"].count(marker) == 1
(out / "index.html").write_bytes(original["index.html"].replace(marker, marker + link))
for path, data in original.items():
    new = (out / path).read_bytes()
    if path == "index.html":
        assert new.count(link) == 1 and new.replace(link, b"") == data
    else:
        assert new == data, path
for p in dest.rglob("*.html"):
    s = p.read_text()
    prefix = os.path.relpath(out / "index.html", p.parent)
    marker = '<nav aria-label="Credits and reader support">'
    assert s.count(marker) == 1
    s = s.replace(marker, marker + f'<a href="{prefix}">Book 1</a>')
    if p == dest / "index.html":
        s = s.replace(
            '<nav aria-label="Book navigation">',
            '<nav aria-label="Book navigation"><a href="../index.html">Book 1</a>',
        )
    p.write_text(s)
ids = {}
edges = {}
count = Counter()
for path in sorted(out.rglob("*.html")):
    page = path.relative_to(out)
    tree = html.fromstring(path.read_text())
    ids[page] = set(tree.xpath("//@id"))
    second = page.parts[0] == "book-2"
    count["book2_pages" if second else "book1_pages"] += 1
    if second:
        assert tree.xpath('//meta[@name="author"]/@content') == ["Surendra Samant"]
        assert "© 2026 Surendra Samant" in tree.xpath("//footer")[0].text_content()
        assert len(tree.xpath("//footer/nav/a")) == 5
        if page == Path("book-2/index.html"):
            issues = [
                parse_qs(urlsplit(u).query)
                for u in tree.xpath("//a/@href")
                if "/issues/new?" in u
            ]
            assert len(issues) == 2 and all(
                i["title"][0].startswith("[Book 2]")
                and "Public Book 2 report" in i["body"][0]
                for i in issues
            )
    edges[page] = []
    for ref in tree.xpath("//a/@href|//script/@src|//link/@href|//img/@src"):
        u = urlsplit(ref)
        if u.scheme or u.netloc:
            continue
        target = (
            Path(os.path.normpath(page.parent / unquote(u.path))) if u.path else page
        )
        assert (out / target).resolve().is_relative_to(out) and (
            out / target
        ).is_file(), (page, target)
        edges[page].append((target, unquote(u.fragment)))
        count["local_links"] += 1
    if second:
        assert (Path("index.html"), "") in edges[page]
for page, links in edges.items():
    for target, fragment in links:
        if fragment:
            assert fragment in ids[target], (page, target, fragment)
            count["fragments"] += 1
assert count["book1_pages"] == 360 and count["book2_pages"] == 242
seen = set()
todo = [Path("index.html")]
while todo:
    p = todo.pop()
    if p in seen:
        continue
    seen.add(p)
    todo.extend(t for t, _ in edges[p] if t in edges)
assert all(p in seen for p in ids if p.parts[0] == "book-2")
print(
    json.dumps(
        dict(
            count,
            reachable=len(seen),
            preserved_files=len(files) - 1,
            book1_base=base,
            unlinked=sorted(str(p) for p in ids.keys() - seen),
        ),
        indent=2,
    )
)
