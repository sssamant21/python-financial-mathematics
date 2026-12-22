"""Static GFM render, code preservation and grounded local link checks."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
from lxml import html
import csv
import hashlib
import re
import subprocess
import sys

root=Path(sys.argv[1]).resolve()
manifest=Path(sys.argv[2])
targets={r["path"]:r["git_blob_sha"] for r in csv.DictReader(manifest.open(),delimiter="\t")}
p=next((root/"chapter-04").glob("4.08-*.md"))
source=p.read_text()
def blob(f):
    d=f.read_bytes()
    return hashlib.sha1(f"blob {len(d)}\0".encode()+d).hexdigest()
assert blob(p)==targets[str(p.relative_to(root))], "source manifest mismatch"
dom=html.fragment_fromstring(subprocess.run(["pandoc","-f","gfm","-t","html5","--no-highlight","--wrap=none"],input=source,capture_output=True,text=True,check=True).stdout,create_parent="main")
headings=dom.xpath(".//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6]")
assert sum(x.tag=="h1" for x in headings)==1
assert all(int(b.tag[1])<=int(a.tag[1])+1 for a,b in zip(headings,headings[1:]))
ids=[n.get("id") for n in dom.xpath(".//*[@id]")]
assert len(ids)==len(set(ids))
fences=re.findall(r"(?ms)^\x60\x60\x60[^\n]*\n(.*?)^\x60\x60\x60[ \t]*$",source)
rendered=dom.xpath(".//pre/code")
assert [f.rstrip("\n") for f in fences]==[x.text_content().rstrip("\n") for x in rendered]
assert not dom.xpath(".//script|.//iframe|.//object|.//embed|.//*[@onclick or @onerror or @onload]")
for t in dom.xpath(".//table"):
    assert t.xpath("./thead//th")
    assert len(set(len(tr.xpath("./th|./td")) for tr in t.xpath(".//tr")))==1
links=dom.xpath(".//a[@href]")
local=0
for a in links:
    url=urlsplit(a.get("href"))
    assert a.text_content().strip()
    if url.scheme:
        assert url.scheme in ("https","http","mailto")
        continue
    local+=1
    link=(p.parent/unquote(url.path)).resolve()
    assert link.is_relative_to(root)
    key=str(link.relative_to(root))
    assert key in targets and re.fullmatch(r"[0-9a-f]{40}",targets[key])
    assert not url.fragment
    if link.is_file():
        assert blob(link)==targets[key]
    print("LOCAL",key,targets[key])
print("TOTAL",{"documents":1,"headings":len(headings),"code_fences":len(fences),"tables":len(dom.xpath(".//table")),"links":len(links),"local_links":local})
print("FINDINGS []")
