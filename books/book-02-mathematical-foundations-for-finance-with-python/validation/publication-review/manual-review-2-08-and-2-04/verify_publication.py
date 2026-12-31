"""Compare the public lessons with the HTML blob IDs in the eight review inventories."""
import csv
import hashlib
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

directory = Path(__file__).resolve().parent
previous = directory.parent / "manual-review-2-01-and-1-12"
base = "https://sssamant21.github.io/python-financial-mathematics/"


def check(item):
    url = base + item["page"]
    request = Request(url, headers={"Cache-Control": "no-cache"})
    try:
        with urlopen(request, timeout=30) as response:
            data = response.read()
            status = response.status
        prefix = f"blob {len(data)}".encode() + bytes([0])
        received = hashlib.sha1(prefix + data).hexdigest()
        return url, status, item["html"], received, status == 200 and received == item["html"]
    except OSError as error:
        return url, str(error), item["html"], "", False


if __name__ == "__main__":
    pages = []
    for folder in (previous, directory.parent / "manual-review-2-02-and-1-13", directory.parent / "manual-review-2-03-and-1-14", directory.parent / "manual-review-2-04-and-1-15", directory.parent / "manual-review-2-05-and-2-01", directory.parent / "manual-review-2-06-and-2-02", directory.parent / "manual-review-2-07-and-2-03", directory):
        with (folder / "pages.csv").open(encoding="utf-8") as inventory:
            pages.extend(csv.DictReader(inventory))
    if len(pages) != 18:
        raise ValueError("Expected eighteen pages")
    with ThreadPoolExecutor(max_workers=10) as pool:
        rows = list(pool.map(check, pages))
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["url", "http", "expected_blob", "received_blob", "matched"])
    writer.writerows(rows)
    sys.exit(0 if all(row[-1] for row in rows) else 1)
