"""Replay the retained single-provider fixture under its named selection policy."""
import hashlib,json,runpy
from fractions import Fraction
from pathlib import Path
here=Path(__file__).resolve().parent
h=runpy.run_path(str(here/'asof_ties.py'))
def replay(raw,receipt,*,match_environment=False):
    digests=('snapshot_sha256','pair_sha256','output_sha256')
    if (not isinstance(receipt,dict)
            or any(not isinstance(receipt.get(k),str) or not receipt[k].strip()
                   for k in ('policy','cutoff',*digests))
            or any(len(receipt[k])!=64 or any(c not in '0123456789abcdef' for c in receipt[k])
                   for k in digests)):
        raise ValueError('invalid replay receipt')
    if receipt['policy']!='first-base/latest-eligible-unique-v1':
        raise ValueError('unknown policy')
    if receipt.get('selector_sha256')!=hashlib.sha256((here/'asof_ties.py').read_bytes()).hexdigest():
        raise ValueError('selector source mismatch')
    if receipt.get('listing_sha256')!=h['p']['__listing_sha256__']:
        raise ValueError('listing source mismatch')
    if hashlib.sha256(raw).hexdigest()!=receipt['snapshot_sha256']:
        raise ValueError('snapshot mismatch')
    try:
        rows=json.loads(raw.decode('utf-8'),object_pairs_hook=h['p']['no_duplicates'],parse_constant=h['p']['no_constant'])
    except (UnicodeDecodeError,json.JSONDecodeError) as exc:
        raise ValueError('invalid UTF-8 or JSON') from exc
    if not isinstance(rows,list) or len(rows)<2 or any(not isinstance(r,dict) for r in rows):
        raise ValueError("invalid snapshot layout")
    base,*history=rows
    # This fixture policy expects one base date and revisions of one later date.
    from datetime import date
    try:
        parsed=[date.fromisoformat(r['observation_date']) for r in rows]
        if any(day.isoformat()!=r['observation_date'] for day,r in zip(parsed,rows)):
            raise ValueError('noncanonical date')
        start,*rest=parsed
    except (KeyError,TypeError,ValueError) as exc:
        raise ValueError('invalid observation date') from exc
    dates=set(rest)
    if len(dates)!=1 or start>=min(dates):
        raise ValueError('invalid first-base layout')
    fields=('instrument','currency','price_type')
    if any(not isinstance(row.get(k),str) or not row[k].strip()
           for row in (base,*history) for k in fields):
        raise ValueError('invalid price series key')
    if any(row[k]!=base[k] for row in history for k in fields):
        raise ValueError('mixed price series')
    cut=receipt['cutoff']
    selected=h['select'](history,cut)
    pair=json.dumps([base,selected],sort_keys=True).encode()
    out,m=h['p']['run_pipeline'](pair,cut)
    if (m['input_sha256'],m['output_sha256'])!=(receipt['pair_sha256'],receipt['output_sha256']):
        raise ValueError('replay mismatch')
    if (type(receipt.get("record_count")) is not int or receipt["record_count"]!=m["record_count"]
            or receipt.get("decision_utc")!=m["decision_utc"]):
        raise ValueError("decision manifest mismatch")
    if type(receipt.get("schema_version")) is not int or receipt["schema_version"]!=m["schema_version"]:
        raise ValueError("manifest schema mismatch")
    if match_environment and receipt.get('reported_environment')!={
            k:m[k] for k in ('python_version','decimal_precision','rounding')}:
        raise ValueError('reported environment mismatch')
    return Fraction(json.loads(out)['simple_return'])
raw=(here/'replay-snapshot.json').read_bytes()
receipts=json.loads((here/'replay-receipts.json').read_bytes())
for receipt,expected in zip(receipts,(Fraction(3,200),Fraction(1,50)),strict=True):
    assert replay(raw,receipt)==expected
    for data,changes,reason in [(raw+b' ',{},'snapshot mismatch'),(raw,{'policy':'unknown'},'unknown policy'),
                                 (raw,{'output_sha256':'0'*64},'replay mismatch')]:
        try: replay(data,{**receipt,**changes})
        except ValueError as exc: assert str(exc)==reason
        else: raise AssertionError(reason)
print('Two pinned receipts replayed; six altered byte/policy/output cases rejected')
