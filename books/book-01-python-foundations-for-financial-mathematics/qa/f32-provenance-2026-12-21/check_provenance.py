"""Supplemental synthetic provenance contract alongside the unchanged producer."""
import hashlib
import importlib.util
import json
import platform
import re
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("bounded",HERE.parent/"f32-bounded-input-2026-12-21/check_bounded_input.py")
bounded=importlib.util.module_from_spec(spec)
spec.loader.exec_module(bounded)
source=bounded.load_source()
listing,=[b for b in re.findall(r'^~~~python\n(.*?)^~~~',bounded.SOURCE.read_text(),re.M|re.S)
          if "def run_pipeline" in b]
code_sha=hashlib.sha256(listing.encode()).hexdigest()
raw=source["example"]()
cutoff=bounded.CUTOFF
meta={"source_id":"synthetic-provider-A","release_id":"example-release-1",
      "retrieved_at":"2026-01-07T10:00:00Z"}
def handoff(raw,decision,metadata):
    # This is an illustrative live-cutoff policy for simulated data,
    # not authentication of asserted vendor metadata.
    if type(metadata) is not dict or set(metadata)!={"source_id","release_id","retrieved_at"}:
        raise ValueError("metadata fields")
    for k in ("source_id","release_id"):
        if type(metadata[k]) is not str or not re.fullmatch(r"[A-Za-z0-9._-]{1,80}",metadata[k]):
            raise ValueError("metadata identifier")
    retrieved=source["instant"](metadata["retrieved_at"])
    cutoff_time=source["instant"](decision)
    if retrieved>cutoff_time:
        raise ValueError("retrieval after cutoff")
    output, manifest=bounded.preflight(raw,decision,source)
    if any(source["instant"](r["available_at"])>retrieved for r in json.loads(raw)):
        raise ValueError("claimed retrieval before availability")
    sidecar={"source_id":metadata["source_id"],"release_id":metadata["release_id"],
             "retrieved_utc":retrieved.isoformat(),"input_sha256":manifest["input_sha256"],
             "output_sha256":manifest["output_sha256"],"decision_utc":manifest["decision_utc"],
             "listing_sha256":code_sha,"python_version":platform.python_version(),
             "implementation":platform.python_implementation(),
             "dependencies":"Python standard library","scope":"synthetic fixture assertion"}
    encoded=json.dumps(sidecar,sort_keys=True,separators=(",",":"),allow_nan=False).encode()
    return output,manifest,encoded

def identity_key(result):
    output,manifest,sidecar=result
    rec=json.loads(output)
    return tuple(rec[k] for k in ("instrument","currency","price_type","start_date","end_date"))+(manifest["decision_utc"],)

def main():
    direct=source["run_pipeline"](raw,cutoff)
    assert not {"source_id","release_id","retrieved_utc","listing_sha256"} & set(direct[1])
    print("SOURCE limitation: manifest lacks external provenance")
    before=handoff(raw,cutoff,meta)
    o,m,s=before
    d=json.loads(s)
    assert (o,m)==direct and Fraction(json.loads(o)["simple_return"])==Fraction(3,200)
    assert d["input_sha256"]==hashlib.sha256(raw).hexdigest() and d["output_sha256"]==hashlib.sha256(o).hexdigest()
    assert d["listing_sha256"]==hashlib.sha256(listing.encode()).hexdigest()
    assert d["decision_utc"]=="2026-01-07T12:00:00+00:00" and d["retrieved_utc"]=="2026-01-07T10:00:00+00:00"
    assert d["python_version"]==m["python_version"] and d["dependencies"]=="Python standard library"
    print("PASS original bytes, return, digest, code and runtime metadata")
    assert before==handoff(raw,cutoff,meta)
    print("PASS deterministic exact replay")
    assert before==handoff(raw,cutoff,dict(meta,retrieved_at="2026-01-07T05:00:00-05:00"))
    print("PASS equivalent retrieval offset")
    for date in ("2026-01-06T22:00:00Z",cutoff):
        assert handoff(raw,cutoff,dict(meta,retrieved_at=date))[:2]==direct
        print("PASS inclusive retrieval boundary",date)
    # Original source payload/manifest do not distinguish asserted release metadata.
    saved={identity_key(before):before}
    for field,value in (("source_id","synthetic-provider-B"),("release_id","example-release-2"),
                        ("retrieved_at","2026-01-07T11:00:00Z")):
        changed=handoff(raw,cutoff,dict(meta,**{field:value}))
        assert changed[:2]==direct and changed[2]!=before[2]
        assert identity_key(changed)==identity_key(before)
        assert saved[identity_key(changed)]!=changed and saved[identity_key(changed)]==before
        print("PASS same-key provenance conflict",field)
    cases=[("missing release",{k:v for k,v in meta.items() if k!="release_id"}),
           ("extra field",dict(meta,authentic=True)),("empty source",dict(meta,source_id="")),
           ("non-string release",dict(meta,release_id=1)),("oversize ID",dict(meta,release_id="x"*81)),
           ("naive retrieval",dict(meta,retrieved_at="2026-01-07T10:00:00")),
           ("post-cutoff",dict(meta,retrieved_at="2026-01-07T12:00:00.000001Z")),
           ("pre-availability",dict(meta,retrieved_at="2026-01-06T21:59:59.999999Z"))]
    for name,metadata in cases:
        try:handoff(raw,cutoff,metadata)
        except ValueError:print("PASS rejected",name)
        else:raise AssertionError(name)
    print("16 supplemental predicates plus one source limitation; no vendor corroboration")
if __name__=="__main__":
    main()
