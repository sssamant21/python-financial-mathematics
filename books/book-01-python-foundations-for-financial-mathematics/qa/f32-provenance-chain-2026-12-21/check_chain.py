"""Synthetic bounded provenance chain and atomic local recovery exercise."""
import hashlib
import importlib.util
import json
import math
import re
import sqlite3
import tempfile
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent
BOOK=HERE.parents[1]
spec=importlib.util.spec_from_file_location("provenance",HERE.parent/"f32-provenance-2026-12-21/check_provenance.py")
provenance=importlib.util.module_from_spec(spec)
spec.loader.exec_module(provenance)
source=provenance.source
consumer_doc=BOOK/"chapter-21/21.09-return-and-performance-module.md"
listing,=[b for b in re.findall(r'^\x60\x60\x60python\n(.*?)^\x60\x60\x60',consumer_doc.read_text(),re.M|re.S)
          if "def linked_return(" in b]
consumer={"__name__":"source"}
exec(compile(listing,str(consumer_doc),"exec"),consumer)
cutoff=provenance.cutoff
meta=provenance.meta
rows=json.loads(provenance.raw)
rows[1]["close"]="125"
rows.append(dict(rows[1], observation_date="2026-01-07", close="109.375",available_at="2026-01-07T09:00:00Z"))
def pair(x,y):
    return json.dumps([x,y],sort_keys=True,separators=(",",":")).encode()
p1,p2=pair(rows[0],rows[1]),pair(rows[1],rows[2])

def build(raw,meta,decision):
    output,manifest,sidecar=provenance.handoff(raw,decision,meta)
    return (raw,output,json.dumps(manifest,sort_keys=True,separators=(",",":")).encode(),sidecar)

def chain(items,decision=cutoff):
    if not 1<=len(items)<=10000:
        raise ValueError("chain length")
    results=[]
    last=None
    identity=None
    rates=[]
    for raw,metadata in items:
        bundle=build(raw,metadata,decision)
        current=json.loads(bundle[0])
        side=json.loads(bundle[3])
        release=(side["source_id"],side["release_id"])
        if identity is not None and (identity!=release or current[0]!=last):
            raise ValueError("inconsistent source release or shared endpoint")
        identity=release
        last=current[1]
        exact=Fraction(json.loads(bundle[1])["simple_return"])
        # The producer requires strictly positive closes. A rounded -1 is
        # never a genuine total loss in this handoff; reject before linking.
        try:
            rate=float(exact)
        except OverflowError as exc:
            raise ValueError("positive-price return outside float range") from exc
        if not math.isfinite(rate) or rate <= -1 or (exact!=0 and rate==0):
            raise ValueError("positive-price return lost in conversion")
        rates.append(rate)
        results.append(bundle)
    return results,consumer["linked_return"](rates)

TABLES=("raw","output","manifest","sidecar")
def setup(path):
    with sqlite3.connect(path) as con:
        for t in TABLES:con.execute(f"CREATE TABLE {t}(k TEXT PRIMARY KEY, v BLOB NOT NULL)")
def key(bundle):
    r=json.loads(bundle[1])
    m=json.loads(bundle[2])
    return json.dumps([r[k] for k in ("instrument","currency","price_type","start_date","end_date")]+[m["decision_utc"]])
def read(con,k):
    # One transaction snapshot, no inner join hiding partial retention.
    return tuple((r[0] if r else None) for t in TABLES for r in [con.execute(f"SELECT v FROM {t} WHERE k=?",(k,)).fetchone()])
def classify(saved,wanted):
    if all(x is None for x in saved):return "absent"
    if any(x is None for x in saved):return "incomplete"
    try:
        side=json.loads(saved[3])
        # Rebuild using original retained raw, current pinned listing and recorded assertions.
        replay=build(saved[0],{"source_id":side["source_id"],"release_id":side["release_id"],
                              "retrieved_at":side["retrieved_utc"]},side["decision_utc"])
    except (ValueError,KeyError,TypeError):
        return "inconsistent"
    if replay!=saved:return "inconsistent"
    return "unchanged" if saved==wanted else "conflict"
def apply(path,bundle,rollback=False):
    k=key(bundle)
    con=sqlite3.connect(path)
    try:
        con.execute("BEGIN IMMEDIATE")
        saved=read(con,k)
        status=classify(saved,bundle)
        if status=="absent":
            # Deliberate interrupted write prior to completing the transaction.
            for i,(t,v) in enumerate(zip(TABLES,bundle)):
                con.execute(f"INSERT INTO {t} VALUES (?,?)",(k,v))
                if rollback and i==1:
                    con.rollback()
                    return "rolled back"
            con.commit()
            return "inserted"
        con.commit()
        return status
    finally:con.close()

def expect_reject(name,items):
    try:chain(items)
    except ValueError:print("PASS rejected",name)
    else:raise AssertionError(name)

def main():
    original=consumer["linked_return"]
    calls=[]
    def counted(rates):
        calls.append(tuple(rates))
        return original(rates)
    consumer["linked_return"]=counted
    bundles,total=chain([(p1,meta),(p2,meta)])
    assert calls==[(.25,-.125)] and total==float(Fraction(3,32))
    assert Fraction(rows[-1]["close"])/Fraction(rows[0]["close"])-1==Fraction(3,32)
    print("PASS actual source pair returns 1/4, -1/8; linked 3/32")
    # JSON record key ordering/whitespace is irrelevant to decoded endpoint identity.
    equivalent=json.dumps([rows[1],rows[2]],indent=2).encode()
    assert chain([(p1,meta),(equivalent,meta)])[1]==total
    print("PASS decoded shared endpoint with different raw JSON")
    before=len(calls)
    expect_reject("changed intermediate close",[(p1,meta),(pair(dict(rows[1],close="124"),rows[2]),meta)])
    expect_reject("changed availability",[(p1,meta),(pair(dict(rows[1],available_at="2026-01-06T21:00:00Z"),rows[2]),meta)])
    expect_reject("changed source",[(p1,meta),(p2,dict(meta,source_id="other"))])
    expect_reject("changed release",[(p1,meta),(p2,dict(meta,release_id="other"))])
    expect_reject("reversed intervals",[(p2,meta),(p1,meta)])
    expect_reject("late final release",[(p1,meta),(pair(rows[1],dict(rows[2],available_at="2026-01-07T11:00:00Z")),meta)])
    expect_reject("empty chain",[])
    assert len(calls)==before
    print("PASS no consumer call for seven rejected chains")

    bundle=bundles[0];k=key(bundle)
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/"local.sqlite"
        setup(path)
        assert apply(path,bundle,rollback=True)=="rolled back"
        with sqlite3.connect(path) as con:assert read(con,k)==(None,)*4
        print("PASS interrupted insert rolled back all four artifacts")
        assert apply(path,bundle)=="inserted"
        assert apply(path,bundle)=="unchanged"
        with sqlite3.connect(path) as con:assert read(con,k)==bundle
        print("PASS lost acknowledgement replay and persisted exact bytes")
        changed=build(p1,dict(meta,release_id="different"),cutoff)
        assert key(changed)==k and changed[:3]==bundle[:3]
        assert apply(path,changed)=="conflict"
        with sqlite3.connect(path) as con:assert read(con,k)==bundle
        print("PASS same-key provenance conflict preserves four original artifacts")
        # Seed deliberately malformed retained state; recovery is read-only on conflict.
        for i,t in enumerate(TABLES):
            with sqlite3.connect(path) as con:con.execute(f"DELETE FROM {t} WHERE k=?",(k,))
            assert apply(path,bundle)=="incomplete"
            with sqlite3.connect(path) as con:
                partial=read(con,k)
                assert partial[i] is None and all(partial[j]==bundle[j] for j in range(4) if j!=i)
                con.execute(f"INSERT INTO {t} VALUES (?,?)",(k,bundle[i]))
            print("PASS preserve incomplete",t)
        for i,t in enumerate(TABLES):
            altered=bundle[i]+b" "
            with sqlite3.connect(path) as con:con.execute(f"UPDATE {t} SET v=? WHERE k=?",(altered,k))
            assert apply(path,bundle)=="inconsistent"
            with sqlite3.connect(path) as con:
                assert read(con,k)[i]==altered
                con.execute(f"UPDATE {t} SET v=? WHERE k=?",(bundle[i],k))
            print("PASS preserve inconsistent",t)
        assert apply(path,bundles[1])=="inserted"
        with sqlite3.connect(path) as con:
            assert all(con.execute(f"SELECT count(*) FROM {t}").fetchone()==(2,) for t in TABLES)
            assert read(con,key(bundles[1]))==bundles[1]
            assert read(con,k)==bundle
        print("PASS distinct interval keys and original bytes retained")
    print("PASS all scoped source/chain/persistence cases")

if __name__=="__main__":
    main()
