"""Selected claim and markup checks, with unchanged Python listing hashes.
Usage: python check_editorial.py BASELINE_BOOK CANDIDATE_BOOK
"""
from pathlib import Path
import hashlib, re, sys
baseline, candidate=map(Path,sys.argv[1:3])
def files(root):
    return {int(p.name[3:5]):p.read_text() for p in (root/"chapter-10").glob("10.*.md")}
old,new=files(baseline),files(candidate)
assert len(old)==len(new)==15
for i in sorted(old):
    extract=lambda s: re.findall(r"(?m)^\x60{3}python[^\n]*\n(.*?)^\x60{3}\s*$",s,re.S|re.M)
    a,b=extract(old[i]),extract(new[i])
    assert a==b,i
    print("UNCHANGED",i,len(a),hashlib.sha256("\0".join(a).encode()).hexdigest())
# Check transformed equations have exactly the same TeX tokens after undoing
# source escaping; a baseline-to-baseline run simply records their count.
slash=chr(92)*2
for i in (2,3):
    for start,end,fmt in (("[","]","display"),("(",")","inline")):
        src=[x.strip().replace(slash,chr(92)) for x in re.findall(re.escape(slash+start)+r"(.*?)"+re.escape(slash+end),old[i],re.S)]
        if candidate!=baseline:
            pat=r"(?m)^\x60{3}math\n(.*?)^\x60{3}\s*$" if fmt=="display" else r"\$\x60([^\x60]+)\x60\$"
            dest=[x.strip() for x in re.findall(pat,new[i],re.S|re.M)]
            assert src==dest,(i,fmt,src,dest)
        print("EQUATION",i,fmt,len(src))
idx=(candidate/"chapter-10/README.md").read_text()
tests={
 "chapter index 10.7 native count": "twelve exercises and fourteen Python reference tests" in idx,
 "all 15 sections specific OpenStax source":all("openstax.org/books/principles-finance-2e/pages/" in s for s in new.values()),
 "10.2 origin limit and actual days": "on or after that origin only" in new[2] and "exactly 366 actual days" in new[2],
 "10.2/10.3 portable math delimiters":all(slash+"(" not in new[i] and slash+"[" not in new[i] for i in (2,3)),
 "10.5 empty inverse distinction":"zero target does not identify a unique payment" in new[5],
 "10.6 signed deferral comparison":"reduces the magnitude of the negative present value" in new[6],
 "10.9 zero stream versus API domain":"identically zero stream is trivially zero" in new[9],
 "10.11 XNPV anchor distinction":"not a drop-in reproduction of Excel" in new[11],
 "10.12 signed NPV explanation":"discounted inflows exceed discounted outflows" in new[12],
 "10.13 conventional unique root and bracket":"exactly one mathematical IRR" in new[13] and "search bracket must still contain the root" in new[13],
 "10.6/7/11 computed results":all(x in new[i] for i,x in ((6,"205.52"),(7,"260.52"),(11,"59.74"))),
}
for k,ok in tests.items(): print("PASS" if ok else "FAIL",k)
print("EDITORIAL",sum(tests.values()),"/",len(tests))
sys.exit(not all(tests.values()))
