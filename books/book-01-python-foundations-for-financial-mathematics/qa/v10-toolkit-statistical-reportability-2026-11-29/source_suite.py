from pathlib import Path
import re,tempfile,subprocess,sys
root=Path(__file__).resolve().parents[2]/"chapter-21"
def fences(section):return re.findall(r"```python\n(.*?)```",next(root.glob(section+"-*")).read_text(),re.S)
with tempfile.TemporaryDirectory() as d:
    p=Path(d);pkg=p/"financial_toolkit";pkg.mkdir()
    (pkg/"statistics.py").write_text(fences("21.11")[0])
    (pkg/"returns.py").write_text(fences("21.09")[0])
    (pkg/"simulation.py").write_text(fences("21.12")[0])
    (pkg/"__init__.py").write_text("from .statistics import summarize_sample\nfrom .returns import simple_price_return\nfrom .simulation import simulate_two_outcome\n")
    (p/"test_stats.py").write_text(fences("21.11")[3])
    (p/"test_simulation.py").write_text(fences("21.12")[3])
    subprocess.run([sys.executable,"-B","-m","unittest","-v","test_stats","test_simulation"],cwd=p,check=True)
