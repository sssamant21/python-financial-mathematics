"""Reconcile current static inventory and proof with previous source-review evidence.
Usage: python reconcile_proof.py BOOK_DIR PROOF_DIR STATIC_JSON OUTPUT_JSON
The output is an editorial screening inventory, not a plagiarism or rights clearance.
"""
import collections,json,re,sys,tarfile
from pathlib import Path
from lxml import html
book,proof,static,output=map(Path,sys.argv[1:])
current=json.loads(static.read_text())
artifact=json.loads((proof/'report.json').read_text())
assert current['revision']==artifact['source']
with tarfile.open(book/'qa/f165-f185-model-boundaries-2026-12-21/regression-evidence.tar.gz','r:gz') as z:
 prior=json.load(z.extractfile('referenced/model-static-final.json'))
def urls(record):return {u for row in record['rows'] for u in row['external_refs']}
old,new=urls(prior),urls(current)
crosswalk=(book/'qa/ch14-ch21-attribution-2026-12-21/README.md').read_text()
added=sorted(new-old);removed=sorted(old-new)
assert all(u in crosswalk for u in added)
pattern=re.compile(r'\b(?:adapted from|reproduced from|reprinted from|copied from|courtesy of|used with permission|licensed under|CC BY|public domain|attribution required)\b|©',re.I)
quotes=[];markers=[];figures=[]
for row in artifact['rows']:
 p=proof/'html'/row['html']
 main=html.parse(str(p)).xpath('//main')[0]
 for e in main.xpath('.//pre'):e.drop_tree()
 for e in main.xpath('.//blockquote'):
    t=' '.join(e.text_content().split())
    quotes.append(dict(path=row['html'],words=len(t.split()),text=t))
 for e in main.xpath('.//p|.//li|.//td|.//blockquote'):
    t=' '.join(e.text_content().split())
    if pattern.search(t):markers.append(dict(path=row['html'],marker=pattern.search(t).group(0),text=t))
 for e in main.xpath('.//img|.//svg|.//figure'):figures.append(dict(path=row['html'],element=e.tag))
result=dict(revision=current['revision'],prior_url_count=len(old),current_url_count=len(new),added_covered_by_prior_crosswalk=added,removed=removed,
    quote_candidates=quotes,reuse_markers=markers,embedded_image_svg_figure_elements=figures,
    limitation='Selected provenance marker screening and manual candidate disposition only; no similarity comparison or publisher/author rights clearance.')
output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'prior_urls':len(old),'current_urls':len(new),'added':len(added),'removed':len(removed),'blockquote_candidates':len(quotes),'reuse_markers':len(markers),'embedded_image_svg_figure_elements':len(figures)},indent=2))
