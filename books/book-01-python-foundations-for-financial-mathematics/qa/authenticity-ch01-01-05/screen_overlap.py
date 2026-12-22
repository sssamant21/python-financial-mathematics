"""Compare retrieved source excerpt prose (JSON stdin) with manuscript prose.
No external excerpt or matching phrase is persisted. This is not a plagiarism detector.
"""
import hashlib
import json
from pathlib import Path
import re
import sys

def words(s):
    return re.findall(r"[a-z]+(?:'[a-z]+)?", s.lower())

def grams(tokens, n):
    return {tuple(tokens[i:i+n]) for i in range(len(tokens)-n+1)}

def prose(path):
    s = path.read_text().split("\n## Verified References")[0].split("\n## References")[0]
    s = re.sub(r"^\x60\x60\x60.*?^\x60\x60\x60[^\n]*", "", s, flags=re.S|re.M)
    s = re.sub(r"\x60[^\x60\n]+\x60", "", s)
    return words("\n".join(line for line in s.splitlines() if not line.startswith(("#","**",">","|"))))

for source in json.load(sys.stdin):
    a = words(source["passage"])
    rows = []
    for i in source["sections"]:
        file = next(Path(sys.argv[1]).glob(f"1.0{i}-*.md"))
        b = prose(file)
        shared = grams(a, 8) & grams(b, 8)
        n = 8
        while shared and grams(a,n+1) & grams(b,n+1):
            n += 1
        rows.append({"section": i, "manuscript_words": len(b), "shared_8grams":len(shared),
                     "longest_match_at_least_8": n if shared else None})
    print(json.dumps({"url":source["url"], "source_locator":source["locator"],
                      "excerpt_sha256":hashlib.sha256(source["passage"].encode()).hexdigest(),
                      "source_words":len(a),"comparisons":rows}, sort_keys=True))
