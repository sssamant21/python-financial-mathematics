"""Run in the repository root: python .../audit_claims.py CANDIDATE OUTPUT.
Checks pinned Markdown blobs and fence identity; actually executes the selected sampling listing.
"""
import collections
import fractions
import hashlib
import itertools
import json
import math
import re
import subprocess
import sys
import unittest
from pathlib import Path

q = Path(__file__).resolve().parent
manifest = json.loads((q / "manifest.json").read_text())
base = manifest["baseline"]
candidate = sys.argv[1]
assert subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip() == candidate
def git_blob(revision, path):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"])
def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
def fences(data):
    # All fenced content, including non-Python and info strings, must remain identical.
    blocks = []
    current = None
    for line in data.splitlines(keepends=True):
        m = re.match(rb"^ {0,3}(`{3,}|~{3,})([^\r\n]*)", line)
        if current is None and m:
            current = [m[1], [line]]
        elif current is not None:
            current[1].append(line)
            if m and m[1][:1] == current[0][:1] and len(m[1]) >= len(current[0]) and not m[2].strip():
                blocks.append(b"".join(current[1]))
                current = None
    assert current is None, "unclosed fence"
    return blocks
def status_claims(data):
    return len(re.findall(rb"(?im)^.*deferred until[^\n]*(?:manuscript|chapter)[^\n]*$",data))
rows=[]
for row in manifest["sections"]:
    p = row["path"]
    before = git_blob(base, p)
    after = git_blob(candidate, p)
    assert blob_sha(before) == row["baseline_blob"]
    assert after == Path(p).read_bytes()
    assert fences(before) == fences(after), p
    for url in row["added_urls"]:
        assert url.encode() not in before and url.encode() in after, (p,url)
    assert status_claims(after) == 0, p
    rows.append(dict(section=row["section"],baseline_blob=blob_sha(before),candidate_blob=blob_sha(after),
                     unchanged_fences=len(fences(before)),new_links=len(row["added_urls"]),
                     baseline_stale_notices=status_claims(before),candidate_stale_notices=status_claims(after)))
assert len(rows)==127
# Enumerate the exact sampling distribution, without a simulation or the source's estimator.
F = fractions.Fraction
population = [F(x) for x in (1,3,7,11)]
def mean(x): return sum(x)/len(x)
def var(x,ddof): return sum((i-mean(x))**2 for i in x)/(len(x)-ddof)
sampling = []
source_path = next(row["path"] for row in manifest["sections"] if row["section"]=="15.07")
for rev in (base,candidate):
    data=git_blob(rev,source_path)
    block=next(block for block in fences(data) if b"def finite_population_correction(" in block)
    script=b"".join(block.splitlines(keepends=True)[1:-1])
    namespace={"__name__":"sampling_observer"}
    exec(compile(script,source_path,"exec"),namespace)
    r=unittest.TestResult()
    unittest.defaultTestLoader.loadTestsFromTestCase(namespace["SamplingTests"]).run(r)
    assert r.wasSuccessful() and r.testsRun==12
    cases=[]
    for n in (2,3,4):
        samples=list(itertools.combinations(population,n))
        actual=var([mean(s) for s in samples],0)
        expected=(1-F(n,4))*var(population,1)/n
        assert actual==expected
        squared_se=[(namespace["standard_error_mean"](list(map(int,s)))*namespace["finite_population_correction"](n,4))**2 for s in samples]
        assert math.isclose(sum(squared_se)/len(squared_se),float(actual),rel_tol=1e-14,abs_tol=1e-14)
        cases.append({"sample_size":n,"enumerated_samples":len(samples),"exact_sampling_variance":str(actual),"formula":str(expected),"mean_squared_source_estimated_se":sum(squared_se)/len(squared_se)})
    sampling.append({"revision":rev,"listing_sha256":hashlib.sha256(script).hexdigest(),"native_existing_methods":r.testsRun,"cases":cases})
result={"baseline":base,"candidate":candidate,"sections":len(rows),"unchanged_fences":sum(x["unchanged_fences"] for x in rows),
        "new_reference_occurrences":sum(x["new_links"] for x in rows),
        "baseline_stale_notices":sum(x["baseline_stale_notices"] for x in rows),"candidate_stale_notices":sum(x["candidate_stale_notices"] for x in rows),
        "sampling":sampling,"rows":rows}
Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="rows"},indent=2))
