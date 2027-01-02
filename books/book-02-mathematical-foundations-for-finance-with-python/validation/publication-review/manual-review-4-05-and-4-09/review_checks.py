"""Run with Python 3.12 and mypy 2.5.0 in a trusted checkout."""
import decimal
import re
import subprocess
import sys
from decimal import Decimal as D
import math
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parents[5]
first = root / "books/book-01-python-foundations-for-financial-mathematics/chapter-04/4.05-sets.md"
second = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-04/4.09-growth-and-rate-conversion-explorer.md"


def blocks(path, lang="python"):
    fence = chr(96)*3
    return re.findall(fence+lang+'\n(.*?)\n'+fence, path.read_text(encoding='utf-8'), re.S)


print(sys.platform, sys.version, flush=True)
*intro,lab,display = blocks(first)
assert len(intro)==3
commands = blocks(second,"bash")
import json, shlex, os
folder = second.parent / "code"
with TemporaryDirectory() as tmp:
    def write(name, content):
        (Path(tmp)/name).write_text(content, encoding="utf-8")

    def run(*args, success=True):
        result = subprocess.run([sys.executable, "-B", *args], cwd=tmp, text=True, capture_output=True)
        assert (result.returncode == 0) == success, (args, result.stdout, result.stderr)
        return (result.stdout+result.stderr).strip()

    files = ["examples.py","sets_lab.py","display_sets.py"]
    for name,content in zip(files,("\n".join(intro),lab,display),strict=True):
        write(name,content)
    modules = ["section_4_02.py","section_4_04.py","section_4_09.py","check_section_4_09.py","check_growth_recovery_boundaries.py"]
    for name in modules:
        write(name,(folder/name).read_text(encoding="utf-8"))
    run(files[0])
    suite = ("-m","unittest","-v","sets_lab")
    for opts in [(),("-O",),("-OO",)]:
        log = run(*opts,*suite)
        assert "Ran 6 tests" in log and log.endswith("OK")
        if not opts:
            print(log)
    print("PASS three introductory examples and six tests normally and under -O and -OO")
    outputs=set()
    for seed in ("1","42","3421","random"):
        os.environ["PYTHONHASHSEED"]=seed
        outputs.add(run(files[2]))
    assert len(outputs)==1
    print("PASS identical report for four hash seeds")
    print(outputs.pop())
    print(run("-c", """
from itertools import product, combinations
from collections import Counter
from sets_lab import reconcile_ids
ids=('A','B','C','D')
count=0
for k in range(5):
    for expected in combinations(ids,k):
        for n in range(6):
            for received in product(ids,repeat=n):
                e,r=list(expected),list(received)
                result=reconcile_ids(e,r)
                assert e==list(expected) and r==list(received)
                missing,matched,extra=[result[x] for x in ('missing','matched','unexpected')]
                assert missing.isdisjoint(matched) and missing|matched==set(e)
                assert extra.isdisjoint(matched) and extra|matched==set(r)
                assert matched=={x for x in e if x in r}
                assert result['duplicate_received']=={x for x,c in Counter(r).items() if c>1}
                count+=1
assert reconcile_ids(['A'],list('ABABAB'))==dict(matched={'A'},missing=set(),unexpected={'B'},duplicate_received={'A','B'})
print('PASS',count,'membership and duplicate cases plus mixed triple repeats')
"""))
    reports=[]
    for group in commands:
        for line in group.splitlines():
            tool,script,*args=shlex.split(line)
            assert tool=="python" and script in modules
            output=run(script,*args)
            if script.startswith("check_"):
                print(output)
            else:
                reports.append(json.loads(output))
    assert len(reports)==7 and reports[:1]+reports[2:4]==reports[4:]
    p,e,c,conv=reports[:4]
    with decimal.localcontext() as ctx:
        ctx.prec=100
        a=D(10000)*D('1.005')**36
        b=D(10000)*D('.18').exp()
        for report,expected in ((p,a),(e,a),(c,b)):
            assert math.isclose(report["future_value"],float(expected),rel_tol=1e-14)
            assert math.isclose(report["recovered_present_value"],10000,rel_tol=1e-14)
        assert [format(v,'.2f') for v in (a,b,b-a)]==['11966.81','11972.17','5.37']
        assert round(b,2)-round(a,2)==D('5.36')
        assert format(100*(D('1.005')**12-1),'.6f')=='6.167781'
        assert format(1200*D('1.005').ln(),'.6f')=='5.985050'
        assert format(100*conv["nominal_annual_rate"],'.6f')=='4.888949'
        assert format(100*conv["continuous_annual_rate"],'.6f')=='4.879016'
        assert [format(100*(D(x).exp()-1),'.6f') for x in ('.003','-.003')]==['0.300450','-0.299550']
        print("PASS nine commands, rates and display rounding. Balance difference",format(b-a,'.10f'))
    print(run("-c", """
from section_4_09 import periodic_result, continuous_result, report_number
import argparse, math
from decimal import Decimal as D, localcontext
for text in ('1e-999','-1e-999','1E-500','9_9e-999','١e-999'):
    try:
        report_number(text)
    except argparse.ArgumentTypeError:
        continue
    raise AssertionError(text)
for text in ('0','-0.0','0.0E-999','-0e99'):
    assert report_number(text)==0
assert report_number('5e-324')==math.ulp(0.)
count=0
with localcontext() as ctx:
    ctx.prec=100
    for m in (1,2,4,12,52,365):
        for k in range(-10,11):
            j=D(k)/100
            for n in (0,1,m,3*m,10*m):
                p=periodic_result(10000,float(j),m,n)
                expected=10000*(1+j/m)**n
                c=continuous_result(10000,p['equivalent_continuous_annual_rate'],n/m)
                for report in (p,c):
                    assert math.isclose(report['future_value'],float(expected),rel_tol=1e-13)
                count+=1
print('PASS parser boundaries and',count,'periodic and continuous comparisons')
"""))
    print(run("-m","mypy","--version"))
    print(run("-m","mypy","--strict","--cache-dir=/dev/null",*files,*modules))
