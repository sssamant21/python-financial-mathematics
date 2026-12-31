"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import io
import re
import subprocess
import sys
from contextlib import redirect_stdout
from decimal import Decimal as D
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-03/3.07-type-hints-for-financial-functions.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-03/3.06-monotonicity-and-bounds.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
examples = blocks(first)
assert len(examples) == 11
expected, = blocks(first, "text")
for i,code in enumerate(examples[:10],1):
    ns = {}
    with redirect_stdout(io.StringIO()) as out:
        if i == 3:
            exec(examples[0],ns)
        exec(code,ns)
    if i == 4:
        assert out.getvalue().strip() == "Amount: 100.00"
assert out.getvalue().strip() == expected
for rate in (-10,0,3,7,10):
    for periods in range(11):
        assert F(ns["future_value"](D(1000),D(rate)/100,periods)) == 1000*F(100+rate,100)**periods
for args,error in [(("1000",D(0),2),TypeError), ((D(1),D(0),-1),ValueError)]:
    try:
        ns["future_value"](*args)
    except error:
        pass
    else:
        raise AssertionError(args)
print("PASS Book 1: ten runtime blocks, 55 projections and invalid arguments",flush=True)
folder = second.parent / "code"
sys.path.insert(0,str(folder))
for script in ("section_3_06.py","check_section_3_06.py"):
    subprocess.run([sys.executable,"-B",script],cwd=folder,check=True)
for code in blocks(second):
    exec(code,{})
from section_3_06 import analyze
for m,b,q,lo,hi in [(8,-40,6,-40,8),(-3,-40,6,-58,-40),(6,-25,10,-25,35),(-2,15,8,-1,15)]:
    vals = [m*n+b for n in range(q+1)]
    assert (min(vals),max(vals)) == (lo,hi)
    assert analyze(vals)["maximum"] == hi
for domain,answer in [(range(6),None),(range(7),6),(range(0,11,5),10)]:
    assert next((n for n in domain if 8*n-41>=0),None) == answer
print("PASS Book 2: both examples, extrema and three sales constraints",flush=True)
with TemporaryDirectory() as temp:
    base = Path(temp)
    for i,code in enumerate(examples,1):
        name = {10:"type_hints_lab.py",11:"type_hints_bad_calls.py"}.get(i,f"example{i}.py")
        if i==3:
            code=examples[0]+"\n"+code
        (base/name).write_text(code+"\n",encoding="utf-8")
    for src in folder.glob("*3_06.py"):
        (base/src.name).write_bytes(src.read_bytes())
    for flags in ([], ["-O"], ["-OO"]):
        proc = subprocess.run([sys.executable,"-I",*flags,"type_hints_lab.py"],
                              capture_output=True,text=True,cwd=temp)
        if flags:
            assert proc.returncode and "assertions enabled" in proc.stderr and "PASS" not in proc.stdout
        else:
            assert proc.returncode == 0 and proc.stdout.strip() == expected
    print("PASS: standalone lab output and rejection of both optimized runs",flush=True)
    tool = [sys.executable,"-m","mypy"]
    subprocess.run(tool+["--version"],check=True,cwd=temp)
    bad = ["example2.py","type_hints_bad_calls.py"]
    good = sorted(p.name for p in base.glob("*.py") if p.name not in bad)
    subprocess.run(tool+["--strict"]+good,cwd=temp,check=True)
    for src,count in zip(bad,[1,3]):
        proc = subprocess.run(tool+["--strict",src],cwd=temp,text=True,capture_output=True)
        print(proc.stdout.strip())
        assert proc.returncode == 1 and proc.stdout.count("[arg-type]") == count
        assert proc.stdout.count("error:") == count
    print("PASS: only expected negative diagnostics")
