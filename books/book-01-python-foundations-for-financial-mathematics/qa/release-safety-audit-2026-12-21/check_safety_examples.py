"""Check the three selected executable teaching-safety contracts."""
import ast
import csv
import os
import re
import sys
import tempfile
from pathlib import Path

book=Path(sys.argv[1]).resolve()
def blocks(rel):
    data=(book/rel).read_text()
    return [b for _,b in re.findall(r'^(```|~~~)python[^\n]*\n(.*?)^\1\s*$',data,re.M|re.S)]
def selected(rel,marker):
    block,=[b for b in blocks(rel) if marker in b]
    return block
def safety_anti_example():
    b=selected("chapter-01/1.10-working-with-financial-inputs-and-outputs.md",'Enter value: ')
    assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="eval" for n in ast.walk(ast.parse(b))),"unsafe illustration is executable"
def bind_calls():
    rel="chapter-03/3.05-default-and-keyword-arguments.md"
    first=selected(rel,"def future_value(present_value, periodic_rate, periods):")
    bad=selected(rel,"invalid_calls = [")
    assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id=="eval" for n in ast.walk(ast.parse(bad))),"binding example uses eval"
    ns={}
    exec(first,ns)
    original=ns["future_value"]
    calls=[]
    # Signature preserved; increment only when binding succeeds.
    def observed(present_value,periodic_rate,periods):
        calls.append((present_value,periodic_rate,periods))
        return original(present_value,periodic_rate,periods)
    ns["future_value"]=observed
    exec(bad,ns)
    assert len(ns["invalid_calls"])==3 and calls==[]
    assert observed(ns["Decimal"]("1000"),ns["Decimal"](".05"),2)==ns["Decimal"]("1102.50")
def no_clobber():
    b=selected("chapter-19/19.02-csv-and-text-data.md",'with open("output.csv"')
    cwd=Path.cwd()
    try:
        with tempfile.TemporaryDirectory() as d:
            os.chdir(d)
            exec(b,{})
            p=Path("output.csv")
            assert list(csv.DictReader(p.open(newline="")))==[{"instrument":"EXAMPLE","close":"101.50"}]
            original=b"existing user data\n"
            p.write_bytes(original)
            try:exec(b,{})
            except FileExistsError:pass
            else:raise AssertionError("existing output was overwritten")
            assert p.read_bytes()==original
    finally:os.chdir(cwd)

fail=0
for fn in (safety_anti_example,bind_calls,no_clobber):
    try:fn()
    except Exception as e:fail+=1;print("FAIL",fn.__name__,type(e).__name__,e)
    else:print("PASS",fn.__name__)
print(f"{3-fail}/3 passed")
sys.exit(bool(fail))
