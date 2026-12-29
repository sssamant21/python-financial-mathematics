import sys
from pathlib import Path
import re, collections
from lxml import html

a = collections.Counter()
for f in Path(sys.argv[1]).rglob("*.html"):
    t = html.fromstring(f.read_text())
    z = re.match(r"^(\d+)\.(\d+)-", f.name)
    if z:
        title = " ".join(t.xpath("//h1")[0].text_content().split())
        n = ".".join(str(int(s)) for s in z.groups())
        if not re.search(r"(?<![0-9])" + re.escape(n) + r"(?![0-9])", title):
            a["missing " + f.name[:50]] += 1
        a["sections"] += 1
    for node in t.xpath("//main//p|//main//li"):
        for x in node.xpath("./text()"):
            m = re.search(
                r"\b(the|of|an|to|with|for|a|and|is|this|in|from|your|or|by|at|as|be|on|if|when|then|can|are)\s+\1\b",
                x,
                re.I,
            )
            if m:
                a[f.name[:36] + " " + x[max(m.start() - 24, 0) : m.end() + 24]] += 1
print(len(a), a.most_common(15))
