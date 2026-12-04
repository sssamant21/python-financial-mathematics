"""Exercise the local 64 KiB JSON wire budget before parser dispatch."""
import json, runpy
from pathlib import Path
from unittest.mock import patch
ctx=runpy.run_path(str(Path(__file__).with_name("review.py")))
data=json.dumps(ctx["rows"]).encode().ljust(65536)
for payload in (data,data.decode()):
    ctx["verify"](payload)
for payload in (data+b" ",data.decode()+" ","é"*32769):
    with patch.object(json,"loads",side_effect=AssertionError("oversize reached JSON decoder")):
        try: ctx["verify"](payload)
        except ValueError: continue
        raise AssertionError("oversize accepted")
print("Exact 65536-byte controls passed; three oversized inputs rejected before parsing")
