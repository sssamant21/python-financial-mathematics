"""Supplemental bounded local scenario batch; validate every document before dispatch."""
from pathlib import Path
import sys
qa=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(qa/"f32-external-input-2026-11-29"),str(qa/"f32-json-scenario")]
from adapter import adapt
from fixture_reader import decode

def run_batch(documents, expected_date, run):
    if type(documents) not in (list,tuple) or not 1<=len(documents)<=20:
        raise ValueError("expected 1 to 20 fixture documents")
    ready=[]
    for index,raw in enumerate(documents,1):
        try: ready.append(adapt(decode(raw),expected_date))
        except ValueError as exc: raise ValueError(f"document {index}: {exc}") from exc
    return [run(values) for values in ready]


def run_identified_batch(documents, expected_date, run):
    """Explicit identity-bearing variant; the source label is not a scenario ID."""
    import re
    if type(documents) not in (list, tuple) or not 1 <= len(documents) <= 20:
        raise ValueError("expected 1 to 20 fixture documents")
    seen = set()
    ready = []
    for index, raw in enumerate(documents, 1):
        try:
            record = decode(raw)
            if "scenario_id" not in record:
                raise ValueError("missing scenario_id")
            identity = record.pop("scenario_id")
            if not isinstance(identity, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,64}", identity):
                raise ValueError("invalid scenario_id")
            if identity in seen:
                raise ValueError("duplicate scenario_id")
            seen.add(identity)
            ready.append((identity, adapt(record, expected_date)))
        except ValueError as exc:
            raise ValueError(f"document {index}: {exc}") from exc
    return [(identity, run(values)) for identity, values in ready]
