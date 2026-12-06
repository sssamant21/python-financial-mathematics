from pathlib import Path
import csv,codecs,json,tempfile,subprocess
d=Path(__file__).parent
with (d/'identified-payments.csv').open() as f: rows=list(csv.reader(f))[1:]
raw=json.dumps(dict(batch='batch-A',revision=1,rows=rows)).encode()
bom=codecs.BOM_UTF8
bad=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'batch.json'
    for name,data,expect in [('plain',raw,''),('BOM',bom+raw,''),('double',bom+bom+raw,'SyntaxError'),
            ('invalid',raw.replace(b'C1',b'C\xff'),'ERR_ENCODING_INVALID_ENCODED_DATA'),
            ('truncated',raw+b'\xe2','ERR_ENCODING_INVALID_ENCODED_DATA')]:
        p.write_bytes(data)
        r=subprocess.run(['node',d/'batch-revision.mjs','batch-A/1',p],capture_output=True,text=True)
        ok=(r.returncode!=0 and not r.stdout and expect in r.stderr) if expect else (r.returncode==0 and len(r.stdout.splitlines())==6)
        print(name,'PASS' if ok else 'FAIL','exit',r.returncode)
        bad|=not ok
raise SystemExit(bad)
