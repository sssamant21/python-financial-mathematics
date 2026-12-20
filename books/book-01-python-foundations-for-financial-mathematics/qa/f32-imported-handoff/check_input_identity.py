"""Execute §19.14 with equal records encoded two ways."""
from pathlib import Path
import hashlib, json, re
source = (Path(__file__).resolve().parents[2] / 'chapter-19/19.14-chapter-project-financial-data-pipeline.md').read_text()
ns = {"__name__": "producer"}
exec(re.search(r"~~~python\n(.*?)~~~", source, re.S)[1], ns)
raw = ns["example"]()
pretty = json.dumps(json.loads(raw), sort_keys=True, indent=2).encode()
assert raw != pretty and json.loads(raw) == json.loads(pretty)
runs = [ns["run_pipeline"](v, "2026-01-07T12:00:00Z") for v in (raw, pretty)]
for data, (output, manifest) in zip((raw, pretty), runs):
    assert manifest["input_sha256"] == hashlib.sha256(data).hexdigest()
    assert json.loads(output)["simple_return"] == "0.015"  # 1.50/100
    print(len(data), manifest["input_sha256"])
assert runs[0][0] == runs[1][0]
assert {k for k in runs[0][1] if runs[0][1][k] != runs[1][1][k]} == {"input_sha256"}
