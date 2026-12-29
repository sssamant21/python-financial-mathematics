"""Run in Book 1 after the Chapter 19 suites on trusted text."""
import csv, json, sys, types
from datetime import datetime, timedelta, timezone
from decimal import Decimal, localcontext, ROUND_HALF_EVEN
from io import BytesIO
from itertools import product
from pathlib import Path
from openpyxl import load_workbook
import audit as a

manifest = dict(line.split() for line in (a.q/'ch19_manifest.txt').read_text().splitlines())
m = {}
for n in (4, 13, 14, 15):
    p = next(Path('chapter-19').glob(f'19.{n:02d}-*.md'))
    if a.blob(p) != manifest[f'19.{n}']:
        raise ValueError(p)
    mod = types.ModuleType(f'edge{n}')
    sys.modules[mod.__name__] = mod
    exec(compile(max(a.blocks(p.read_text()),key=len),str(p),'exec'),mod.__dict__)
    m[n] = mod

rows = []
def check(section, label, observed, expected):
    if observed != expected:
        raise AssertionError((section,label,observed,expected))
    rows.append((section,label,observed,expected))

for code, address in product(('#N/A','#DIV/0!','#REF!','#VALUE!','#NUM!','#NAME?','#NULL!'),
                             ('A1','A2','B2','C2','D2')):
    book = load_workbook(BytesIO(m[4].example_workbook()))
    sheet = book['Prices']
    sheet[address] = code
    assert sheet[address].data_type == 'e'
    buf = BytesIO()
    book.save(buf)
    book.close()
    try:
        m[4].parse_workbook(buf.getvalue())
    except ValueError:
        check('19.4',address+' '+code,'rejected','rejected')
    else:
        raise AssertionError((address,code))

cut = datetime(2026,5,10,12,1,tzinfo=timezone.utc)
for pub, ingest, shift, reverse in product((-1,0,1),(-1,0,1),(-240,0,330),(False,True)):
    zone = timezone(timedelta(minutes=shift))
    versions = m[13].example_rows()
    for field, delta in [('published_at',pub),('ingested_at',ingest)]:
        versions[1][field] = (cut+timedelta(microseconds=delta)).astimezone(zone).isoformat()
    if reverse:
        versions.reverse()
    got = m[13].select_as_of(versions,'EXAMPLE','2026-03-31',cut.isoformat())
    check('19.13',str((pub,ingest,shift,reverse)),got['value'],105 if max(pub,ingest)<=0 else 100)

prices = ['0.01','0.125','3','99','100','100.'+'0'*39+'1','101.50','1e6']
for first,last in product(prices,repeat=2):
    x,y = Decimal(first),Decimal(last)
    with localcontext() as ctx:
        ctx.prec = 160
        ratio = y/x-1
        ctx.prec = 28
        ctx.rounding = ROUND_HALF_EVEN
        reference = +ratio
    data = json.loads(m[14].example())
    data[0]['close'],data[1]['close'] = first,last
    raw = json.dumps(data).encode()
    with localcontext() as ctx:
        ctx.prec = 3
        output,_ = m[14].run_pipeline(raw,cut.isoformat())
        check('19.14',first+' to '+last,Decimal(json.loads(output)['simple_return']),reference)
        check('19.15',first+' to '+last,m[15].simple_return(x,y),reference)

with (a.q/'ch19_edges.csv').open('w',newline='') as out:
    writer = csv.writer(out)
    writer.writerow(['section','case','actual','expected'])
    writer.writerows(rows)
print(len(rows))
