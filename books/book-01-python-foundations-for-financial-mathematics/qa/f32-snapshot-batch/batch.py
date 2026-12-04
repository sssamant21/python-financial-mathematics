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
