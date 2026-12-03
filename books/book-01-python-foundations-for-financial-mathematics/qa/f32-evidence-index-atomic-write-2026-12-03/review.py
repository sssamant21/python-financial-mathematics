from pathlib import Path
import hashlib, importlib.util, json, sys, tempfile

here = Path(__file__).resolve().parent
repo = here.parents[3]
spec = importlib.util.spec_from_file_location("candidate", Path(sys.argv[1]))
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
source = here.parent / "f32-evidence-discovery-2026-12-02" / "index.json"
entry = {"producer_id": "f32-rerun-contract", "manifest_path": "books/book-01-python-foundations-for-financial-mathematics/qa/f32-evidence-index-conflicts-2026-12-02/producer-rerun-manifest.json"}
rows = []

def check(name, value):
    ok=bool(value); rows.append(ok); print("PASS" if ok else "FAIL", name)

with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/"index.json"; original=source.read_bytes(); path.write_bytes(original)
    expected=hashlib.sha256(original).hexdigest()
    returned=module.write_index(path,entry,repo,expected)
    updated_bytes=path.read_bytes(); updated=json.loads(updated_bytes)
    check("one producer appended",len(updated["producers"])==3)
    check("existing order preserved",updated["producers"][:2]==json.loads(original)["producers"])
    check("new producer last",updated["producers"][-1]==entry)
    check("returned digest matches",returned==hashlib.sha256(updated_bytes).hexdigest())
    check("canonical trailing newline",updated_bytes.endswith(b"\n") and not updated_bytes.endswith(b"\n\n"))
    before=path.read_bytes()
    try: module.write_index(path,entry,repo,expected)
    except Exception as exc: stale=isinstance(exc,getattr(module,"StaleBaseError",()))
    else: stale=False
    check("stale base rejected",stale)
    check("stale rejection preserves bytes",path.read_bytes()==before)

with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/"index.json"; original=source.read_bytes(); path.write_bytes(original); expected=hashlib.sha256(original).hexdigest()
    try: module.write_index(path,entry,repo,expected,fail_before_replace=True)
    except RuntimeError: interrupted=True
    else: interrupted=False
    check("simulated interruption raised",interrupted)
    check("interruption preserves original bytes",path.read_bytes()==original)
    check("temporary file removed",not list(path.parent.glob(".index.json.*.tmp")))

with tempfile.TemporaryDirectory() as temp:
    path=Path(temp)/"index.json"; original=source.read_bytes(); path.write_bytes(original); expected=hashlib.sha256(original).hexdigest()
    module.write_index(path,entry,repo,expected); once=path.read_bytes(); digest=hashlib.sha256(once).hexdigest()
    check("exact duplicate idempotent",module.write_index(path,entry,repo,digest)==digest and path.read_bytes()==once)
    check("source index never mutated",source.read_bytes()==original)

failures=sum(not row for row in rows); print("SUMMARY",len(rows)-failures,"pass",failures,"fail"); raise SystemExit(bool(failures))
