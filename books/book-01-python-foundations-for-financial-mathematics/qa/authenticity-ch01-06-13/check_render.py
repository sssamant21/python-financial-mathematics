"""Scoped static GFM render of Chapter 1 using pandoc and lxml.
Usage: python check_render.py BOOK_DIRECTORY.
No browser, no screenshots, no remote fetching; URLs are inspected, not visited.
"""
import hashlib, re, sys, subprocess
from pathlib import Path
from collections import Counter
import csv, json
from urllib.parse import urlsplit, unquote
from lxml import html
root=Path(sys.argv[1])
manifest={}
if len(sys.argv)>2:
    with Path(sys.argv[2]).open() as stream:
        manifest={r["path"]:r["git_blob_sha"] for r in csv.DictReader(stream,delimiter="\t")}
def blob(path):
    data=path.read_bytes()
    return hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
paths=sorted(p for chap in ("chapter-01",) for p in (root/chap).rglob("*.md") if p.name!="RECOVERY-VALIDATION.md" and p.relative_to(root).as_posix()!="chapter-01/solutions/README.md")
assert len(paths)==15
stats=Counter()
problems=[]
targets=set()
for p in paths:
    source=p.read_text()
    if manifest and manifest.get(str(p.relative_to(root)))!=blob(p):
        problems.append((p.name,"rendered file differs from pinned manifest"))
    r=subprocess.run(["pandoc","-f","gfm","-t","html5","--no-highlight","--wrap=none"],input=source,capture_output=True,text=True,check=True,timeout=30)
    dom=html.fragment_fromstring(r.stdout,create_parent="main")
    if any(x in source for x in (chr(92)*2+"(",chr(92)*2+"[")): problems.append((p.name,"literal doubled LaTeX delimiters"))
    if re.search(r"(?m)<(?:text|escape)\b", source): problems.append((p.name,"nonportable presentation markup"))
    st=Counter()
    headings=dom.xpath(".//*[self::h1 or self::h2 or self::h3 or self::h4 or self::h5 or self::h6]")
    st["headings"]=len(headings)
    if sum(h.tag=="h1" for h in headings)!=1: problems.append((p.name,"H1 count"))
    for a,b in zip(headings,headings[1:]):
        if int(b.tag[1])>int(a.tag[1])+1: problems.append((p.name,"heading jump",a.text_content(),b.text_content()))
    ids=[n.get("id") for n in dom.xpath(".//*[@id]")]
    if len(ids)!=len(set(ids)): problems.append((p.name,"duplicate IDs"))
    st["ids"]=len(ids)
    if dom.xpath(".//script|.//iframe|.//object|.//embed|.//*[@onclick or @onerror or @onload]"):
        problems.append((p.name,"active markup"))
    for image in dom.xpath(".//img"):
        st["images"]+=1
        if not image.get("alt","").strip(): problems.append((p.name,"image missing alt"))
    for t in dom.xpath(".//table"):
        st["tables"]+=1
        if not t.xpath("./thead//th"): problems.append((p.name,"table missing header"))
        widths=[len(tr.xpath("./th|./td")) for tr in t.xpath(".//tr")]
        if widths and len(set(widths))!=1: problems.append((p.name,"irregular rendered table",widths))
    # Pandoc GFM parses GitHub math fences as Math nodes rather than code.
    # Verify TeX against the parsed AST and code text against HTML separately.
    fences=re.findall(r"(?m)^\x60{3,}([^\n]*)\n(.*?)^\x60{3,}[ \t]*$",source,re.S|re.M)
    codes=[body for lang,body in fences if lang.strip()!="math"]
    math_blocks=[body.strip() for lang,body in fences if lang.strip()=="math"]
    # Ordinary dollar math is used in this chapter; omit fenced code first.
    prose=re.sub(r"(?ms)^\x60{3,}[^\n]*\n.*?^\x60{3,}[ \t]*$", "", source)
    math_blocks += [x.strip() for x in re.findall(r"(?s)(?<!\\)\$\$(.*?)\$\$",prose)]
    prose=re.sub(r"(?s)(?<!\\)\$\$.*?\$\$", "", prose)
    # This chapter uses GitHub dollar/backtick inline math. Ordinary dollars
    # occur in currency prose, inline Python code and text tables.
    math_inline=re.findall(r"\$`([^`\n]+)`\$",prose)
    ast=json.loads(subprocess.run(["pandoc","-f","gfm","-t","json"],input=source,capture_output=True,text=True,check=True,timeout=30).stdout)
    def walk(v):
        if isinstance(v,dict):
            if v.get("t")=="Math":
                yield v["c"][0]["t"],v["c"][1]
            for child in v.values(): yield from walk(child)
        elif isinstance(v,list):
            for child in v: yield from walk(child)
    parsed_math=list(walk(ast))
    actual_display=[x.strip() for t,x in parsed_math if t=="DisplayMath"]
    actual_inline=[x for t,x in parsed_math if t=="InlineMath"]
    st["display_math"]=len(actual_display)
    st["inline_math"]=len(actual_inline)
    if math_blocks!=actual_display: problems.append((p.name,"display math AST mismatch",len(math_blocks),len(actual_display)))
    if math_inline!=actual_inline: problems.append((p.name,"inline math AST mismatch",len(math_inline),len(actual_inline)))
    blocks=dom.xpath(".//pre/code")
    st["code_blocks"]=len(blocks)
    if len(codes)!=len(blocks):
        problems.append((p.name,"nonmath fence count",len(codes),len(blocks)))
    else:
        for i,(src,block) in enumerate(zip(codes,blocks),1):
            if src.rstrip("\n")!=block.text_content().rstrip("\n"):
                problems.append((p.name,"rendered fence differs",i))
    for a in dom.xpath(".//a[@href]"):
        href=a.get("href")
        st["links"]+=1
        if not a.text_content().strip() and not a.xpath(".//img[@alt]"): problems.append((p.name,"empty link",href))
        parsed=urlsplit(href)
        if parsed.scheme and parsed.scheme not in ("http","https","mailto"): problems.append((p.name,"unexpected link scheme",href))
        if not parsed.scheme and not parsed.netloc:
            st["local_links"]+=1
            target=(p.parent/unquote(parsed.path)).resolve() if parsed.path else p.resolve()
            if target.is_relative_to(root.resolve()):
                rel=str(target.relative_to(root.resolve()))
                targets.add(rel)
                if target.is_file():
                    if manifest and manifest.get(rel)!=blob(target): problems.append((p.name,"local target differs from pinned manifest",href))
                    if parsed.fragment:
                        if target==p and unquote(parsed.fragment) not in ids: problems.append((p.name,"missing same-document anchor",href))
                        elif target!=p: problems.append((p.name,"unverified cross-document anchor",href))
                elif rel not in manifest or not re.fullmatch(r"[0-9a-f]{40}",manifest[rel]):
                    problems.append((p.name,"missing local target",href))
                elif parsed.fragment:
                    problems.append((p.name,"unverified anchor in remote target",href))
            else: problems.append((p.name,"link exits book",href))
    stats.update(st)
    print(p.relative_to(root),dict(st),hashlib.sha256(source.encode()).hexdigest())
print("TOTAL",dict(stats))
print("LOCAL_TARGETS",sorted(targets))
print("FINDINGS",problems)
sys.exit(bool(problems))
