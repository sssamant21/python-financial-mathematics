"""Compare current GitHub Pages HTML with the reviewed Git blob IDs."""
import csv
import hashlib
import sys
from pathlib import Path
from urllib.request import urlopen

base = "https://sssamant21.github.io/python-financial-mathematics/"
from concurrent.futures import ThreadPoolExecutor

folder = Path(__file__).parent
previous = folder.parent / "manual-review-3-15-and-4-04" / "publication.csv"
with previous.open(encoding="utf-8") as f:
    expected = {r["url"]: r["expected_blob"] for r in csv.DictReader(f)}
with (folder / "pages.csv").open(encoding="utf-8") as f:
    expected.update({base+r["page"]: r["html"] for r in csv.DictReader(f)})


def compare(url):
    with urlopen(url, timeout=30) as response:
        data = response.read()
        blob = hashlib.sha1(f"blob {len(data)}".encode()+bytes([0])+data).hexdigest()
        return url, response.status, expected[url], blob, response.status == 200 and blob == expected[url]


out = csv.writer(sys.stdout, lineterminator=chr(10))
out.writerow(["url","http","expected_blob","received_blob","matched"])
with ThreadPoolExecutor(5) as pool:
    results = list(pool.map(compare, expected))
out.writerows(results)
sys.exit(0 if len(results) == 62 and all(r[-1] for r in results) else 1)
