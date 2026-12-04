from datetime import date
import json,sys
from pathlib import Path
qa=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(qa/"f32-snapshot-batch"))
import batch
raw=(qa/"f32-json-scenario/fixture.json").read_bytes()
def doc(identity,target="130.00"):
    obj=json.loads(raw); obj.update(scenario_id=identity,target_balance=target)
    return json.dumps(obj).encode()
calls=[]
def observe(values):
    calls.append(values["target_balance"])
    return calls[-1]
def apply(rows):
    if "--baseline" in sys.argv:
        return batch.run_batch(rows,date(2026,12,3),observe)
    return batch.run_identified_batch(rows,date(2026,12,3),observe)
for rows,reason in (([raw],"missing"),([doc("A"),raw],"missing"),([doc("A"),doc("A","110.00")],"duplicate"),
                    ([doc("A"),doc(" ")],"invalid")):
    calls.clear()
    try: apply(rows)
    except ValueError as exc: assert reason in str(exc) and f"document {len(rows)}" in str(exc)
    else: raise AssertionError("invalid batch accepted")
    assert not calls
assert apply([doc("B","110.00"),doc("A")])==[("B",110),("A",130)]
assert calls==[110,130]
print("missing, invalid and duplicate IDs rejected before dispatch; two distinct IDs retain input/output association")
