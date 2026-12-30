"""Verify the worked examples in a source checkout with assertions enabled."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import json
import re
import subprocess
import sys

root = Path(__file__).resolve().parents[5]
chapter = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-01"


def examples(path):
    return re.findall(r"```python\n(.*?)\n```", path.read_text(encoding="utf-8"), re.S)


blocks = examples(root / "books/book-01-python-foundations-for-financial-mathematics/chapter-02/2.04-modeling-financial-decision-rules.md")
expected = [
    'At minimum', 'Reconciled', 'True', 'Requirement Satisfied', '', '', '', 'Profit',
    '1250.00', 'True', 'True', 'High', 'Exceptional', 'True True True',
    'Review Required', 'Send item for review.', '0.008', 'True', 'Target met.',
    'True', 'True', 'True', 'True', 'False True', '', '2400.00 0.12', 'High',
    'True', 'False', 'False', 'True True True', 'True\nFalse', 'Target Missed'
]
for n, (code, answer) in enumerate(zip(blocks, expected, strict=True), 1):
    if n not in (6, 7, 8, 16, 26, 27):
        scope = {}
    with redirect_stdout(StringIO()) as output:
        exec(code, scope)
    assert output.getvalue().strip() == answer, n

for rate, label in [('0.0499','Below Target'), ('0.05','Target'), ('0.0999','Target'),
                    ('0.10','High'), ('0.1499','High'), ('0.15','Exceptional')]:
    code = blocks[11].replace('0.10', rate, 1)
    with redirect_stdout(StringIO()) as output:
        exec(code, {})
    assert output.getvalue().strip() == label
for a, b, c in product([False, True], repeat=3):
    code = blocks[27].replace('50000.00', '50000.01' if a else '50000.00', 1)
    code = code.replace('0.011', '0.011' if b else '0.010', 1)
    code = code.replace('10000.00', '10000.00' if c else '9999.99', 1)
    with redirect_stdout(StringIO()) as output:
        exec(code, {})
    assert output.getvalue().strip() == str(a or (b and c))
with redirect_stdout(StringIO()) as output:
    exec(blocks[32].replace(' > ', ' >= '), {})
assert output.getvalue().strip() == 'Target Achieved'
print("PASS: 33 blocks, return thresholds, eight review cases and corrected boundary")

solution = root / "books/book-02-mathematical-foundations-for-finance-with-python/chapter-01/solutions/1.15-solutions-and-reference-implementations.md"
with TemporaryDirectory() as temp:
    folder = Path(temp)
    prefix = 'import sys\nsys.path.insert(0, ' + repr(str(chapter / "code")) + ')\n'
    subprocess.run([sys.executable, '-B', '-c', prefix + examples(solution)[0]], cwd=temp, check=True)
    for problem, status, passes in [(18, 1, 1), (19, 0, 3)]:
        report = folder / f'report-{problem}.json'
        run = subprocess.run([sys.executable, '-B', chapter / 'code/section_1_14.py',
                              f'problem-{problem}.json', '--output', report], cwd=temp)
        assert run.returncode == status
        assert json.loads(report.read_text(encoding='utf-8'))["counts"]["PASS"] == passes
for script in ['section_1_15.py', 'check_section_1_15.py', 'check_chapter_01.py']:
    subprocess.run([sys.executable, '-B', 'code/' + script], cwd=chapter, check=True)
