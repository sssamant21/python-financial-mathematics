"""Usage: python fetch_refs.py register.csv output.csv. Check public publisher responses."""

import csv, sys, subprocess, concurrent.futures, random
from pathlib import Path
from urllib.parse import urldefrag
from datetime import datetime, timezone

urls = sorted({urldefrag(x["source"]).url for x in csv.DictReader(open(sys.argv[1]))})
random.Random(26).shuffle(urls)


def fetch(u):
    proc = subprocess.run(
        [
            "curl",
            "--proto",
            "=https,http",
            "--proto-redir",
            "=https,http",
            "-sL",
            "--max-time",
            "25",
            "--retry",
            "1",
            "--retry-max-time",
            "28",
            "-o",
            "/dev/null",
            "-w",
            "%{http_code}\t%{size_download}\t%{url_effective}",
            u,
        ],
        capture_output=True,
        text=True,
    )
    return [
        u,
        *proc.stdout.split("\t"),
        proc.returncode,
        datetime.now(timezone.utc).isoformat(),
    ]


out = Path(sys.argv[2])
prev = {}
if out.exists():
    for row in list(csv.reader(out.open()))[1:]:
        if row[1] == "200" and row[4] == "0" and int(row[2]):
            prev[row[0]] = row
with concurrent.futures.ThreadPoolExecutor(12) as pool, open(out, "w") as fp:
    w = csv.writer(fp, lineterminator="\n")
    w.writerow(["url", "status", "bytes", "effective", "curl_exit", "utc"])
    w.writerows(prev.values())
    for row in pool.map(fetch, [u for u in urls if u not in prev]):
        w.writerow(row)
        fp.flush()
