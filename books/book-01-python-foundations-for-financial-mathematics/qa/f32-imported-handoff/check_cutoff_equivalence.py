"""Run the §19.14 listing across the second record's availability boundary."""
from pathlib import Path
import re, json
src = (Path(__file__).resolve().parents[2] / 'chapter-19/19.14-chapter-project-financial-data-pipeline.md').read_text()
ns = {"__name__": "producer"}
exec(re.search(r"~~~python\n(.*?)~~~", src, re.S)[1], ns)
run = lambda t: ns["run_pipeline"](ns["example"](), t)
results = [run(t) for t in ("2026-01-06T22:00:00Z", "2026-01-07T03:30:00+05:30",
                            "2026-01-06T18:00:00-04:00")]
assert results[0] == results[1] == results[2]
payload, manifest = results[0]
assert manifest["decision_utc"] == "2026-01-06T22:00:00+00:00"
assert json.loads(payload)["simple_return"] == "0.015"
for t in ("2026-01-06T21:59:59.999999Z", "2026-01-07T03:29:59.999999+05:30"):
    try:
        run(t)
    except ValueError as exc:
        assert str(exc) == "record unavailable at decision time"
    else:
        raise AssertionError(t)
print("three equal boundary results; two earlier cutoffs rejected")
