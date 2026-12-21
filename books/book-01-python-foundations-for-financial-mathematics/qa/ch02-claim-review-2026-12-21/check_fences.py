"""Compile Chapter 2 Python fences, with two pinned, pedagogical loop fragments."""
import hashlib,json,re,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
expected={
 ('2.10-break-continue-and-loop-control.md',1):'bac8b727b669d9df87b7a3da93a0c1762df146a884dd243e23b8c82592ba862c',
 ('2.10-break-continue-and-loop-control.md',5):'9d2d6247e56e19347c8ec1b951f8e895b001e3a630d61d782b6588353b8cb57e',
}
rows=[];seen=set()
for p in sorted(root.rglob("*.md")):
    for i,m in enumerate(re.finditer(r"(?ms)^(```|~~~)python[^\n]*\n(.*?)^\1[ \t]*$",p.read_text()),1):
        code=m.group(2);sha=hashlib.sha256(code.encode()).hexdigest();key=(p.name,i)
        try:
            compile(code,f"{p.name}:{i}","exec")
        except SyntaxError as e:
            if expected.get(key)!=sha or e.msg!="'break' outside loop":raise
            # Both are expressly loop-body illustrations, not standalone code.
            # Confirm the same statements compile within an enclosing loop.
            compile("for _ in (): \n"+"".join("    "+line for line in code.splitlines(keepends=True)),f"{p.name}:{i}:context","exec")
            seen.add(key);status="context_only_expected_SyntaxError"
        else:
            if key in expected:raise AssertionError("Expected fragment changed")
            status="standalone_compiles"
        rows.append(dict(path=str(p.relative_to(root)),index=i,sha256=sha,status=status))
assert seen==set(expected)
print(json.dumps(rows,indent=2))
