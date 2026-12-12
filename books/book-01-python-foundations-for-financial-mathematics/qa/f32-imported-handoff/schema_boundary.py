"""Compare §19.3 instrument JSON with the supplemental scenario-result contract."""
import json,re,runpy
from pathlib import Path
from decimal import Decimal
qa=Path(__file__).resolve().parents[1]
doc,=qa.parent.glob('chapter-19/19.03-*.md')
src,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
env={'__name__':'source'}
exec(compile(src,str(doc),'exec'),env)
raw=re.search(r'^~~~json\n(.*?)^~~~',doc.read_text(),re.M|re.S)[1].encode()
assert env['parse_record'](raw)['close']==Decimal('101.50')
ctx=runpy.run_path(str(qa/'f32-repeated-rates/review.py'))
wire=json.dumps(ctx['rows']).encode()
ctx['verify'](wire)
for fn,data,message in ((env['parse_record'],wire,'expected object with exact fields'),
                        (ctx['verify'],raw,'expected an array of result rows')):
    try: fn(data)
    except ValueError as exc: assert str(exc)==message
    else: raise AssertionError('unexpected cross-schema acceptance')
print('Both native fixtures accepted; both opposite schemas rejected')
