"""Verify links and execute the reviewed examples in a temporary copy of the candidate."""

from collections import Counter
from pathlib import Path
import csv, hashlib, json, os, re, shutil, subprocess, sys, tempfile
from urllib.parse import urlsplit, unquote
from lxml import html

if not __debug__:
    raise RuntimeError("Run this verifier without optimization")
root = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent


def mapped(p):
    return (
        p.with_name("index.html") if p.name == "README.md" else p.with_suffix(".html")
    )


pages = {
    mapped(p): p
    for p in [
        Path("README.md"),
        Path("MASTER-TOC.md"),
        *Path(".").glob("chapter-*/**/*.md"),
    ]
}
assert len(pages) == 242 and set(pages) == {
    p.relative_to(root) for p in root.rglob("*.html")
}
with (here.parent / "final/sections.csv").open() as f:
    lessons = [mapped(Path(r["path"])) for r in csv.DictReader(f)]
assert len(set(lessons)) == 215
count = Counter()
links = {}
ids = {}
examples = []
for name, md in sorted(pages.items()):
    t = html.fromstring((root / name).read_text())
    assert len(t.xpath("//main/h1")) == 1 and t.get("lang") == "en", name
    assert not t.xpath(
        '//input|//merror|//span[@class="math inline"]|//span[@class="math display"]'
    ), name
    raw = md.read_text()
    assert len(t.xpath("//table")) == len(
        re.findall(r"(?m)^\s*\|[ :|-]*---[ :|-]*\|\s*$", raw)
    ), name
    for table in t.xpath("//table"):
        rows = table.xpath(".//tr")
        assert len(rows) > 1 and len({len(r) for r in rows}) == 1
        assert len(rows[0]) == len(table.xpath('.//th[@scope="col"]'))
    count["tables"] += len(t.xpath("//table"))
    count["math"] += len(t.xpath("//math"))
    count["checklist_items"] += len(
        t.xpath('//li/span/strong[text()="Checked" or text()="Unchecked"]')
    )
    for m in t.xpath("//math"):
        assert m.xpath('./semantics/annotation[@encoding="application/x-tex"]'), name
    ids[name] = set(t.xpath("//@id"))
    assert len(ids[name]) == len(t.xpath("//@id")), name
    links[name] = []
    for a in t.xpath("//a|//script|//link|//img"):
        u = urlsplit(a.get("href") or a.get("src"))
        if u.scheme:
            assert u.scheme in ("http", "https") and a.tag == "a"
            count["online_links"] += 1
            continue
        q = Path(os.path.normpath(name.parent / unquote(u.path))) if u.path else name
        assert (root / q).resolve().is_relative_to(root) and (root / q).is_file(), (
            name,
            q,
        )
        links[name].append((q, unquote(u.fragment)))
        count["local_targets"] += 1
    if name in lessons:
        n = lessons.index(name)
        for rel, target in [
            ("prev", lessons[n - 1] if n else Path("index.html")),
            ("next", lessons[n + 1] if n < 214 else Path("MASTER-TOC.html")),
        ]:
            anchors = t.xpath(f'//a[@rel="{rel}"]')
            assert len(anchors) == 2 and all(
                Path(os.path.normpath(name.parent / a.get("href"))) == target
                for a in anchors
            )
            count["navigation_controls"] += len(anchors)
    pres = t.xpath("//pre")
    count["blocks"] += len(pres)
    for block in pres:
        lang = block.get("class")
        if not lang:
            assert block.text_content().startswith("python ")
            subprocess.run(
                ["bash", "-n"], input=block.text_content(), text=True, check=True
            )
            count["shell_syntax"] += 1
        if lang in (None, "bash", "sh", "text"):
            for script in re.findall(
                r"(?:^|\s)([\w./-]+\.py)(?=\s|$)", block.text_content()
            ):
                assert any(
                    (root / path).is_file()
                    for path in (
                        Path(name.parts[0]) / "code" / Path(script).name,
                        Path(script),
                        Path(name.parts[0]) / script,
                    )
                ), (name, script)
                count["script_names"] += 1
    for lang in ("python", "bash", "sh", "text", "json", "mermaid"):
        src = [
            m[2]
            for m in re.finditer(
                r"(?ms)^(```|~~~)" + lang + r"\s*?\n(.*?)^\1[ \t]*$", raw
            )
        ]
        nodes = t.xpath(f'//pre[@class="{lang}"]')
        assert [v.rstrip("\n") for v in src] == [
            p.text_content().rstrip("\n") for p in nodes
        ], (name, lang)
        for pre in nodes:
            code = pre.text_content()
            if lang == "python":
                expected = None
                note = pre.getnext()
                if name.name.startswith("2.07-"):
                    note = t.xpath('//p[text()="Expected output:"]')[0]
                if (
                    note is not None
                    and note.text_content().strip() == "Expected output:"
                ):
                    expected = note.getnext().text_content().strip()
                examples.append((name, code, expected))
            elif lang in ("bash", "sh"):
                subprocess.run(["bash", "-n"], input=code, text=True, check=True)
                count["shell_syntax"] += 1
            elif lang == "json":
                json.loads(code)
for name, edges in links.items():
    for dest, frag in edges:
        if frag:
            assert frag in ids[dest], (name, dest, frag)
            count["fragment_links"] += 1
seen = set()
stack = [Path("index.html")]
while stack:
    p = stack.pop()
    if p not in seen:
        seen.add(p)
        stack.extend(q for q, _ in links[p] if q in links)
assert seen == set(pages)
count["reachable"] = len(seen)
for p in Path(".").glob("chapter-*/**/*.py"):
    assert p.read_bytes() == (root / p).read_bytes()
    compile(p.read_bytes(), str(p), "exec")
    count["python_files"] += 1
assert len(examples) == 50
print(dict(count), flush=True)
with tempfile.TemporaryDirectory() as tmp:
    shutil.copytree(root, tmp, dirs_exist_ok=True)
    for name, code, expected in examples:
        cwd = Path(tmp) / name.parts[0] / "code"
        job = subprocess.run(
            [sys.executable, "-B", "-c", code],
            text=True,
            capture_output=True,
            cwd=cwd,
            timeout=90,
        )
        assert job.returncode == 0 and not job.stderr, (name, job.stderr)
        if expected is not None:
            assert job.stdout.strip() == expected, (
                name,
                job.stdout[:200],
                expected[:200],
            )
            count["expected_stdout"] += 1
        count["python_examples"] += 1
print(json.dumps(count, sort_keys=True))
