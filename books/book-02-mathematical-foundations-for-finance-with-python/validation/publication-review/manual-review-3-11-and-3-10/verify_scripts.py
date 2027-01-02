"""Verify all 11 published scripts used in the two assessment commands."""
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import sys
from urllib.request import urlopen

base = "https://sssamant21.github.io/python-financial-mathematics/book-2/chapter-03/code/"
expected = {
    'section_3_01.py': 'eb07e1078169f71842be6f64135139236f8fa5ea',
    'section_3_02.py': '13bc5e491e21f5e7da6933f6dcdcd9d1ab8c3c25',
    'section_3_03.py': '2c6dc97d109a8818ff90f287b93e7fc14608c304',
    'section_3_04.py': '24a752f3e0ef98bc2582c3f195b9112e9310790c',
    'section_3_05.py': 'a1c4ec62e164dd6e3fc3b72d39f213ef9be4df55',
    'section_3_06.py': '5c44d4e7f55618084394edae10beb2f5d9e83ae2',
    'section_3_07.py': '89d135714167a2c03810d7fe0f55f51cdff04d71',
    'section_3_08.py': '0771e6cb4558f0835af4420dfca4fd14394243e4',
    'section_3_09.py': 'db1bbffd6cbc0d4531f5aaa52d50bebe9c9bf7bf',
    'check_section_3_09.py': '80613a65925680ef42e0714e82992816ac3c0db8',
    'check_section_3_10.py': 'cacf745584bc84b5f482dd2a683480e418c7647a',
}


def compare(name):
    with urlopen(base+name, timeout=40) as response:
        data = response.read()
        blob = hashlib.sha1(f"blob {len(data)}".encode()+bytes([0])+data).hexdigest()
        return base+name, response.status, expected[name], blob, response.status == 200 and blob == expected[name]


out = csv.writer(sys.stdout, lineterminator=chr(10))
out.writerow(["url","http","expected_blob","received_blob","matched"])
with ThreadPoolExecutor(4) as pool:
    results = list(pool.map(compare, expected))
out.writerows(results)
sys.exit(0 if all(r[-1] for r in results) else 1)
