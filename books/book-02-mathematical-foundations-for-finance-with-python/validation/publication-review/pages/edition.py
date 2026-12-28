"""Prepare the approved educational edition in a new directory from the staged Pages tree."""

from pathlib import Path
import re, shutil, sys

if not __debug__:
    raise RuntimeError("Run without optimization")
src, out = map(lambda x: Path(x).resolve(), sys.argv[1:3])
assert not out.is_relative_to(src)
shutil.copytree(src, out, ignore=shutil.ignore_patterns(".git"))
book = out / "book-2"
pages = sorted(book.rglob("*.html"))
assert len(pages) == 242
for p in pages:
    s = p.read_text()
    for old, new in [
        ('<meta name="robots" content="noindex,nofollow">', ""),
        ("<span>Review draft</span>", "<span>Educational edition</span>"),
        (
            "</nav>References and repository records open online.",
            "</nav>Draft and review labels describe the manuscript’s editorial history. References and repository records open online.",
        ),
    ]:
        assert s.count(old) == 1, (p, old)
        s = s.replace(old, new)
    if p == book / "index.html":
        s = s.replace(
            "<strong>Draft manuscripts:</strong> 215/215 numbered sections across Chapters 1–21. <strong>Canonical chapters:</strong> 0/21.",
            "<strong>Free educational edition</strong> · 21 chapters · 215 sections · 28 December 2026",
        )
        s = s.replace(
            "Detailed draft review covers all 215 sections.",
            "All 215 sections are available online.",
        ).replace(
            "test scope and outstanding release gates", "test coverage and limitations"
        )
        s = s.replace(
            "Independent review and publication approval remain open.",
            "Windows execution and independent external review remain deferred. The publication decision covers this educational edition only.",
        )
        s = s.replace(" draft sections</td>", " sections available</td>")
        s, n = re.subn(
            r"<p><strong>Release decision</strong>.*?</p>",
            "<p><strong>Publication approved on 28 December 2026.</strong> The Linux and Chromium checks cover the scenarios described in the review record. Physical devices, other browsers and assistive technology have not been fully tested.</p>",
            s,
        )
        assert n == 1 and "Hold publication" not in s
    p.write_text(s)
for f in src.rglob("*"):
    if (
        f.is_file()
        and ".git" not in f.parts
        and not (f.is_relative_to(src / "book-2") and f.suffix == ".html")
    ):
        assert (out / f.relative_to(src)).read_bytes() == f.read_bytes()
