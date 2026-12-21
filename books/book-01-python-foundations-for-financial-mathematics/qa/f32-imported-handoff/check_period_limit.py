"""Source listings with a supplemental two-interval adapter and call count."""
from pathlib import Path
from fractions import Fraction
import json,re
root=Path(__file__).resolve().parents[2]
def listing(pattern, fence, marker):
    doc,=root.glob(pattern)
    block,=[x for x in re.findall('^'+fence+'python\n(.*?)^'+fence,doc.read_text(),re.M|re.S) if marker in x]
    ns={'__name__':'source'}
    exec(block,ns)
    return ns
producer=listing('chapter-19/19.14*','~~~','def run_pipeline')
consumer=listing('chapter-21/21.09*',chr(96)*3,'def linked_return')
from datetime import date,timedelta
base=json.loads(producer['example']())[0]
def row(i):
    day=(date(1990,1,1)+timedelta(days=i)).isoformat()
    return dict(base, observation_date=day, available_at=day+'T22:00:00Z',
                close='100' if i<10000 else '125')
rates=[]
for i in range(10001):
    raw=json.dumps([row(i),row(i+1)]).encode()
    payload,_=producer['run_pipeline'](raw,'2020-01-01T00:00:00Z')
    rates.append(float(json.loads(payload)['simple_return']))
    if len(rates)==10000:
        assert consumer['linked_return'](rates)==.25
try: consumer['linked_return'](rates)
except ValueError as exc: print('10001 periods rejected:',exc)
else: raise AssertionError('oversized chain accepted')
print('10001 observations, 10000 periods: 25% endpoint')

for observations in ([],[row(0)]):
    try: producer['run_pipeline'](json.dumps(observations).encode(),'2020-01-01T00:00:00Z')
    except ValueError as exc: assert str(exc)=='exactly two records required'
    else: raise AssertionError('insufficient observations accepted')
try: consumer['linked_return']([])
except ValueError: pass
else: raise AssertionError('empty chain reported a return')
payload,_=producer['run_pipeline'](json.dumps([row(0),row(1)]).encode(),'2020-01-01T00:00:00Z')
assert consumer['linked_return']([float(json.loads(payload)['simple_return'])])==0.
print('empty and singleton observations rejected; two equal closes returned zero')

first=row(0)
revision=dict(first,close='125',available_at=row(1)['available_at'])
for pair in ([first,revision],[revision,first]):
    try: producer['run_pipeline'](json.dumps(pair).encode(),'2020-01-01T00:00:00Z')
    except ValueError as exc: assert str(exc)=='same instrument and increasing dates required'
    else: raise AssertionError('revision treated as a second period endpoint')
control=dict(revision,observation_date=row(1)['observation_date'])
out,_=producer['run_pipeline'](json.dumps([first,control]).encode(),'2020-01-01T00:00:00Z')
assert consumer['linked_return']([float(json.loads(out)['simple_return'])])==.25
print('same-date revisions rejected in both orders; distinct-date control: 25%')

# Same start, end date and cutoff; only the supplied end release changes.
start=row(0)
early=dict(row(1),close='110')
late=dict(early,close='125',available_at=row(2)['available_at'])
import hashlib
release_manifests=[]
for end,expected in ((early,Fraction(1,10)),(late,Fraction(1,4))):
    raw=json.dumps([start,end]).encode()
    out,manifest=producer['run_pipeline'](raw,'2020-01-01T00:00:00Z')
    assert manifest['input_sha256']==hashlib.sha256(raw).hexdigest()
    assert manifest['output_sha256']==hashlib.sha256(out).hexdigest()
    release_manifests.append(manifest)
    assert Fraction(json.loads(out)['simple_return'])==expected
print('both eligible supplied releases accepted separately: 10% and 25%')

a,b=release_manifests
assert {key for key in a if a[key]!=b[key]}=={'input_sha256','output_sha256'}
print('only input and output digests changed between releases')

def release_result(end_record):
    return producer['run_pipeline'](json.dumps([start,end_record]).encode(),'2020-01-01T00:00:00Z')
original=release_result(early)
assert original==release_result(early)
reissued=release_result(dict(early,available_at=late['available_at']))
assert original[0]==reissued[0]
assert {k for k in original[1] if original[1][k]!=reissued[1][k]}=={'input_sha256'}
print('same-key policy example: exact replay matches; reissue conflicts only on input digest')

# Supplemental sequential policy model, not a transactional sink.
def logical_key(result):
    data,manifest=result
    report=json.loads(data)
    return tuple(report[k] for k in ('instrument','currency','price_type','start_date','end_date'))+(manifest['decision_utc'],)
records={}
def apply(result):
    key=logical_key(result)
    if key not in records:
        records[key]=result
        return 'inserted'
    return 'unchanged' if records[key]==result else 'conflict'
assert [apply(x) for x in (original,original,reissued)]==['inserted','unchanged','conflict']
assert records=={logical_key(original):original}
print('supplemental key model preserved original on conflict')

# Supplemental local SQLite transaction exercise, not a production sink.
import sqlite3,tempfile
with tempfile.TemporaryDirectory() as tmp:
    db=Path(tmp)/'sink.sqlite'
    key=json.dumps(logical_key(original))
    payload,meta=original
    con=sqlite3.connect(db)
    con.executescript('CREATE TABLE outputs(k TEXT PRIMARY KEY,v BLOB); CREATE TABLE manifests(k TEXT PRIMARY KEY,v TEXT);')
    con.execute('INSERT INTO outputs VALUES (?,?)',(key,payload))
    con.close()  # interrupted before manifest and commit
    con=sqlite3.connect(db)
    assert all(con.execute('SELECT count(*) FROM '+table).fetchone()==(0,) for table in ('outputs','manifests'))
    with con:
        con.execute('INSERT INTO outputs VALUES (?,?)',(key,payload))
        con.execute('INSERT INTO manifests VALUES (?,?)',(key,json.dumps(meta)))
    con.close()  # committed; simulate missing acknowledgement
    con=sqlite3.connect(db)
    saved=con.execute('SELECT outputs.v, manifests.v FROM outputs JOIN manifests USING(k) WHERE k=?',(key,)).fetchone()
    assert (saved[0],json.loads(saved[1]))==original
    con.close()
print('precommit close rolled back partial output; postcommit reopen recovered matching pair')

# Two independent connections with deliberately overlapping write attempts.
with tempfile.TemporaryDirectory() as tmp:
    db=Path(tmp)/'writers.sqlite'
    a=sqlite3.connect(db,timeout=0)
    b=sqlite3.connect(db,timeout=0)
    a.execute('CREATE TABLE reports(k TEXT PRIMARY KEY,payload BLOB,manifest TEXT)')
    key=json.dumps(logical_key(original))
    assert logical_key(original)==logical_key(reissued)
    assert b.execute('SELECT 1 FROM reports WHERE k=?',(key,)).fetchone() is None
    a.execute('BEGIN IMMEDIATE')
    a.execute('INSERT INTO reports VALUES (?,?,?)',(key,original[0],json.dumps(original[1])))
    try: b.execute('BEGIN IMMEDIATE')
    except sqlite3.OperationalError as exc: assert exc.sqlite_errorcode==sqlite3.SQLITE_BUSY
    else: raise AssertionError('second writer acquired reserved lock')
    a.commit()
    for candidate,expected in ((reissued,'conflict'),(original,'unchanged')):
        b.execute('BEGIN IMMEDIATE')
        data,meta=b.execute('SELECT payload,manifest FROM reports WHERE k=?',(key,)).fetchone()
        assert ('unchanged' if (data,json.loads(meta))==candidate else 'conflict')==expected
        b.commit()
    assert a.execute('SELECT count(*) FROM reports').fetchone()==(1,)
    a.close()
    b.close()
print('second writer busy; fresh transaction distinguished conflict from exact replay')

# Recovery classifications using actual source artifacts; no writes on mismatch.
def recovery(saved, replay):
    data,manifest=saved
    if data is None and manifest is None:
        return "absent"
    if data is None or manifest is None:
        return "incomplete publication"
    if hashlib.sha256(data).hexdigest()!=manifest['output_sha256']:
        return 'inconsistent stored pair'
    return 'unchanged' if saved==replay else 'conflict'
assert recovery(original,original)=='unchanged'
assert recovery((original[0]+b'\n',original[1]),original)=='inconsistent stored pair'
assert recovery(reissued,original)=='conflict'
print('recovery distinguished altered bytes, consistent reissue and identical replay')

# Deliberately seeded partial states, not an assertion that an atomic commit tears.
with sqlite3.connect(':memory:') as db:
    db.executescript('CREATE TABLE o(k PRIMARY KEY,v BLOB); CREATE TABLE m(k PRIMARY KEY,v TEXT);')
    db.execute('INSERT INTO o VALUES (?,?)',('output-only',original[0]))
    db.execute('INSERT INTO m VALUES (?,?)',('manifest-only',json.dumps(original[1])))
    for k,status in [('unused','absent'),('output-only','incomplete publication'),('manifest-only','incomplete publication')]:
        data,meta=db.execute('SELECT (SELECT v FROM o WHERE k=?),(SELECT v FROM m WHERE k=?)',(k,k)).fetchone()
        assert recovery((data,json.loads(meta) if meta is not None else None),original)==status
print('one snapshot distinguished empty key and both orphan directions')

# Stored JSON is untrusted on read. Check its shape before classifying a replay.
def recover_json(data, raw_manifest, replay):
    if data is None or raw_manifest is None:
        return recovery((data, raw_manifest), replay)
    try:
        def unique(pairs):
            obj = {}
            for key, value in pairs:
                if key in obj:
                    raise ValueError('duplicate manifest field')
                obj[key] = value
            return obj
        meta = json.loads(raw_manifest, object_pairs_hook=unique)
    except (ValueError, UnicodeDecodeError):
        return 'invalid manifest'
    if not isinstance(meta, dict) or type(meta.get('schema_version')) is not int:
        return 'invalid manifest'
    if meta['schema_version'] != 1:
        return 'unsupported schema'
    if set(meta) != set(replay[1]):
        return 'invalid manifest'
    for field in ('schema_version', 'record_count', 'decimal_precision'):
        if type(meta[field]) is not int:  # JSON booleans compare equal to 0/1.
            return 'invalid manifest'
    for field in ('rounding', 'python_version', 'decision_utc'):
        if not isinstance(meta[field], str):
            return 'invalid manifest'
    for field in ('input_sha256', 'output_sha256'):
        if not isinstance(meta[field], str) or not re.fullmatch('[0-9a-f]{64}', meta[field]):
            return 'invalid manifest'
    return recovery((data, meta), replay)

for malformed in ('{', 'null', '[]', '{}',
                  json.dumps(dict(original[1], input_sha256=0)),
                  json.dumps(dict(original[1], output_sha256='x'*64))):
    assert recover_json(original[0], malformed, original) == 'invalid manifest'
assert recover_json(original[0], json.dumps(original[1]), original) == 'unchanged'
print('six malformed retained manifests rejected; matching serialized control unchanged')

wire=json.dumps(original[1])
duplicate='{"output_sha256":"wrong",'+wire[1:]
assert recover_json(original[0],duplicate,original)=='invalid manifest', 'duplicate masked by last value'
assert recover_json(original[0],wire[:-1]+',"output_sha256":"wrong"}',original)=='invalid manifest'
print('duplicate digest rejected in both field orders')

for field, value in [('schema_version', True), ('record_count', 2.0),
                     ('decimal_precision', '28'), ('rounding', None),
                     ('python_version', []), ('decision_utc', {})]:
    raw=json.dumps(dict(original[1], **{field:value}))
    status=recover_json(original[0],raw,original)
    assert status=='invalid manifest', (field,status)
print('six metadata type substitutions rejected')

for version in (0, 2):
    for manifest in (dict(original[1], schema_version=version),
                     {'schema_version':version, 'different_layout':True}):
        status=recover_json(original[0],json.dumps(manifest),original)
        assert status=='unsupported schema', (version,status)
print('unsupported integer versions distinguished from v1 conflicts and malformed v1')

for orphan in ('{', 'null', '{"schema_version":99}', json.dumps(original[1])):
    status=recover_json(None,orphan,original)
    assert status=='incomplete publication', (orphan,status)
assert recover_json(original[0],'{',original)=='invalid manifest'
print('four manifest-only states classified before parsing; paired corruption still invalid')

# Preserve the original wire encoding as well as the decoded fields.
with tempfile.TemporaryDirectory() as tmp:
    path=Path(tmp)/'evidence.sqlite'
    key=json.dumps(logical_key(original))
    wire=json.dumps(original[1], indent=2, sort_keys=True).encode()+b'\n'
    before=(key,original[0],wire)
    con=sqlite3.connect(path)
    con.execute('CREATE TABLE retained(k TEXT PRIMARY KEY, payload BLOB, manifest BLOB)')
    con.execute('INSERT INTO retained VALUES (?,?,?)',before)
    con.commit()
    con.close()
    for candidate,expected in ((reissued,'conflict'),(original,'unchanged')):
        con=sqlite3.connect(path)
        with con:
            con.execute('BEGIN IMMEDIATE')
            stored=con.execute('SELECT payload,manifest FROM retained WHERE k=?',(key,)).fetchone()
            assert recover_json(*stored,candidate)==expected
        con.close()
        con=sqlite3.connect(path)
        assert con.execute('SELECT k,payload,manifest FROM retained').fetchall()==[before]
        con.close()
print('conflicting reissue and exact retry preserved the committed key and both byte strings')

# Two as-of decisions deliberately use the same eligible pair of observations.
raw=json.dumps([start,early]).encode()
later=producer['run_pipeline'](raw,'2020-01-02T00:00:00Z')
assert later[0]==original[0]
assert {k for k in original[1] if original[1][k]!=later[1][k]}=={'decision_utc'}
assert logical_key(original)[:-1]==logical_key(later)[:-1]
assert logical_key(original)[-1]!=logical_key(later)[-1]
with sqlite3.connect(':memory:') as db:
    db.execute('CREATE TABLE decisions(k TEXT PRIMARY KEY, payload BLOB, meta TEXT)')
    for item in (original,later):
        db.execute('INSERT INTO decisions VALUES (?,?,?)',
                   (json.dumps(logical_key(item)),item[0],json.dumps(item[1])))
    assert db.execute('SELECT count(*) FROM decisions').fetchone()==(2,)
    for item in (original,later):
        saved=db.execute('SELECT payload,meta FROM decisions WHERE k=?',
                         (json.dumps(logical_key(item)),)).fetchone()
        assert recover_json(*saved,item)=='unchanged'
print('two decision cutoffs kept distinct keys for identical inputs and output')

# Instrument identity remains part of the key even when price changes coincide.
other_start=dict(start,instrument='OTHER')
other_end=dict(early,instrument='OTHER')
other=producer['run_pipeline'](json.dumps([other_start,other_end]).encode(),'2020-01-01T00:00:00Z')
left,right=map(lambda result:json.loads(result[0]),(original,other))
assert left['instrument']=='EXAMPLE' and right['instrument']=='OTHER'
assert {k for k in left if left[k]!=right[k]}=={'instrument'}
assert Fraction(left['simple_return'])==Fraction(right['simple_return'])==Fraction(1,10)
assert logical_key(original)[1:]==logical_key(other)[1:]
assert logical_key(original)[0]!=logical_key(other)[0]
for pair in ([start,other_end],[other_start,early]):
    try: producer['run_pipeline'](json.dumps(pair).encode(),'2020-01-01T00:00:00Z')
    except ValueError as exc: assert str(exc)=='same instrument and increasing dates required'
    else: raise AssertionError('mixed-instrument observations accepted')
with sqlite3.connect(':memory:') as db:
    db.execute('CREATE TABLE instruments(k TEXT PRIMARY KEY, payload BLOB, meta TEXT)')
    for item in (original,other):
        db.execute('INSERT INTO instruments VALUES (?,?,?)',
                   (json.dumps(logical_key(item)),item[0],json.dumps(item[1])))
    before=db.execute('SELECT * FROM instruments ORDER BY k').fetchall()
    for item in (original,other):
        data,meta=db.execute('SELECT payload,meta FROM instruments WHERE k=?',
                            (json.dumps(logical_key(item)),)).fetchone()
        assert recover_json(data,meta,item)=='unchanged'
    assert db.execute('SELECT * FROM instruments ORDER BY k').fetchall()==before
    assert len(before)==2
print('two instruments, same dates and 10% return: isolated keys; mixed pairs rejected')
