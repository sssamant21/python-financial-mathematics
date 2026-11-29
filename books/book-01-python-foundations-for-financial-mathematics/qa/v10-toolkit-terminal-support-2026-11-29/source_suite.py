from pathlib import Path
import re,tempfile,subprocess,sys
root=Path(__file__).resolve().parents[2]/"chapter-21"
def fences(section):return re.findall(r"```python\n(.*?)```",next(root.glob(section+"-*")).read_text(),re.S)
with tempfile.TemporaryDirectory() as d:
    p=Path(d);pkg=p/"financial_toolkit";pkg.mkdir()
    stats=next(x for x in fences("21.11") if "def summarize_sample(" in x)
    sim=next(x for x in fences("21.12") if "def simulate_two_outcome(" in x)
    tests=next(x for x in fences("21.12") if "class SimulationTests(" in x)
    (pkg/"statistics.py").write_text(stats);(pkg/"simulation.py").write_text(sim)
    (pkg/"__init__.py").write_text("from .statistics import summarize_sample\nfrom .simulation import simulate_two_outcome\n")
    (p/"test_simulation.py").write_text(tests)
    subprocess.run([sys.executable,"-B","-m","unittest","-v","test_simulation"],cwd=p,check=True)
