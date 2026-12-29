"""Run with a Pages checkout and the audit register as arguments."""

import csv, sys, collections
from pathlib import Path
from urllib.parse import urlsplit, unquote, urljoin
from lxml import html

root = Path(sys.argv[1]).resolve()
files = sorted(root.rglob("*.html"))
base = "https://example.invalid/python-financial-mathematics/"
actual = collections.Counter()
links = []
issues = []
ids = {}
metrics = collections.Counter()
for f in files:
    p = f.relative_to(root).as_posix()
    tree = html.parse(str(f))
    names = tree.xpath("//*[@id]/@id")
    ids[p] = set(names)
    if len(names) != len(ids[p]):
        issues.append([p, "duplicate id"])
    for label, condition in [
        ("lang", tree.xpath("/html/@lang")),
        ("viewport", tree.xpath('//meta[@name="viewport"]')),
        ("title", tree.xpath("//title/text()")),
        ("main", tree.xpath("//main")),
        ("h1", tree.xpath("//h1")),
        ("author", tree.xpath('//meta[@name="author" and @content="Surendra Samant"]')),
        ("alt", not tree.xpath("//img[not(@alt)]")),
    ]:
        if not condition:
            issues.append([p, label])
    metrics["pages"] += 1
    for el in ["table", "math", "pre", "img"]:
        metrics[el] += len(tree.xpath("//*[local-name()=$el]", el=el))
    for u in tree.xpath("//a/@href|//link/@href|//script/@src|//img/@src"):
        if u.startswith(("https:", "http:", "mailto:", "data:", "//")):
            if (
                u.startswith("http")
                and not u.startswith("https://github.com/sssamant21/")
                and tree.xpath("//a[@href=$url]", url=u)
            ):
                actual[p, u] += 1
            continue
        v = urlsplit(urljoin(base + p, u))
        dest = unquote(v.path).removeprefix("/python-financial-mathematics/")
        if (root / dest).is_dir():
            dest += "index.html"
        links.append((p, dest, unquote(v.fragment)))
for p, dest, frag in links:
    if not (root / dest).is_file() or frag and frag not in ids.get(dest, set()):
        issues.append([p, dest, frag])
metrics["internal"] = len(links)
metrics["fragments"] = sum(bool(x[2]) for x in links)
expected = collections.Counter(
    (r["page"], r["source"]) for r in csv.DictReader(open(sys.argv[2]))
)
metrics["external"] = actual.total()
metrics["source_urls"] = len(set(u for p, u in actual))
metrics["source_pages"] = len(set(p for p, u in actual))
print(dict(metrics))
print("Register differences", (actual - expected).total(), (expected - actual).total())
print(
    "Page issues",
    len(issues),
    collections.Counter(v[1] for v in issues).most_common(10),
)
for item in issues[:10]:
    print(item)
if issues or expected != actual or len(files) != 602:
    sys.exit(1)
