"""GET all published HTML pages and shared assets. Compare response bytes with a verified checkout."""

from pathlib import Path
import hashlib, csv, subprocess, sys, concurrent.futures as cf, time
from datetime import datetime, timezone
from urllib.parse import quote

root = Path(sys.argv[1]).resolve()
base = "https://sssamant21.github.io/python-financial-mathematics/"
pages = sorted(p.relative_to(root).as_posix() for p in root.rglob("*.html"))
if len(pages) != 602:
    raise ValueError("Expected 602 pages")
assets = [
    "book.css",
    "scroll.js",
    "book-2/reader.css",
    "book-2/reader.js",
    "book-2/chapter-03/graph-3-02.svg",
]


def get(path):
    url = base + quote(path)
    expected = hashlib.sha256(
        (
            root / (path + "index.html" if path.endswith("/") or not path else path)
        ).read_bytes()
    ).hexdigest()
    for n in range(4):
        suffix = "" if n == 0 else f"?edition=860c7c3-{n}"
        res = subprocess.run(
            [
                "curl",
                "--silent",
                "--show-error",
                "--max-time",
                "30",
                "--compressed",
                "-w",
                "\n%{http_code}",
                url + suffix,
            ],
            capture_output=True,
        )
        data, _, code = res.stdout.rpartition(b"\n")
        actual = hashlib.sha256(data).hexdigest()
        ok = res.returncode == 0 and code == b"200" and expected == actual
        if ok:
            break
        if n < 3:
            time.sleep(2 + n * 3)
    return (
        url,
        code.decode(),
        len(data),
        expected,
        actual,
        ok,
        n + 1,
        suffix,
        datetime.now(timezone.utc).isoformat(timespec="seconds"),
    )


with open(sys.argv[2], "x") as f, cf.ThreadPoolExecutor(max_workers=12) as pool:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(
        [
            "url",
            "http",
            "bytes",
            "expected_sha256",
            "received_sha256",
            "matched",
            "attempts",
            "query",
            "utc",
        ]
    )
    failures = []
    for future in cf.as_completed(
        [pool.submit(get, p) for p in ["", "book-2/", *assets, *pages]]
    ):
        row = future.result()
        w.writerow(row)
        f.flush()
        if not row[5]:
            failures.append(row[0])
            print(row[:3], flush=True)
    print("Missing or differing responses", len(failures))
    if failures:
        sys.exit(1)
