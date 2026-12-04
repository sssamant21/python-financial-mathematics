"""Same six ASCII JSON results, different byte encodings."""
import json, runpy
from pathlib import Path
ctx = runpy.run_path(str(Path(__file__).with_name("review.py")))
doc = json.dumps(ctx["rows"])
for encoding in ("utf-16", "utf-16-le", "utf-16-be", "utf-32", "utf-32-le", "utf-32-be", "utf-8-sig"):
    try: ctx["verify"](doc.encode(encoding))
    except ValueError: continue
    raise AssertionError(f"accepted alternate wire encoding: {encoding}")
ctx["verify"](doc.encode("utf-8"))
ctx["verify"](doc)
print("UTF-8 bytes and text agree; seven alternate encodings/BOM forms rejected")
