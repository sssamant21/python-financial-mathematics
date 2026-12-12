"""Execute §19.13 with an older publication ingested after a newer revision."""
from pathlib import Path
import itertools,re,unittest
doc,=Path(__file__).resolve().parents[2].glob('chapter-19/19.13-*.md')
src,=re.findall(r'^~~~python\n(.*?)^~~~',doc.read_text(),re.M|re.S)
ns={'__name__':'listing'}
exec(compile(src,str(doc),'exec'),ns)
assert unittest.TextTestRunner().run(unittest.defaultTestLoader.loadTestsFromTestCase(ns['PointInTimeTests'])).wasSuccessful()
base,new=ns['example_rows']()
late=dict(base,published_at='2026-05-03T12:00:00Z',ingested_at='2026-05-11T12:00:00Z',value='999')
for rows in itertools.permutations((base,new,late)):
    for cutoff,want in [('2026-05-10T12:00:59Z',100),('2026-05-10T12:01:00Z',105),('2026-05-11T12:00:00Z',105)]:
        assert ns['select_as_of'](rows,'EXAMPLE','2026-03-31',cutoff)['value']==want
print('18 selection cases passed; later arrival cannot supersede later publication')
