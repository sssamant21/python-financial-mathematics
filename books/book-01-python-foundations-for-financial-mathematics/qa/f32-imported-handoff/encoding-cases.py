"""Schedule wire format: strict UTF-8, optionally one leading UTF-8 BOM."""
import codecs,sys,tempfile,subprocess
from pathlib import Path
d=Path(__file__).parent
data=(d/"tied-schedule.json").read_bytes()
failed=False
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/"schedule.json"
    for name,raw,accept in [('plain',data,True),('bom',codecs.BOM_UTF8+data,True),('double',codecs.BOM_UTF8*2+data,False),('invalid',data.replace(b'opening',b'open\xffing'),False),('utf16',data.decode().encode('utf-16'),False)]:
        p.write_bytes(raw)
        for cmd,mark in [(['node',d/'check-tied-schedule.mjs'],'252'),([sys.executable,d/'file-settlement.py'],'residual 0.000000000')]:
            r=subprocess.run([*cmd,p],text=True,capture_output=True)
            good=(r.returncode==0 and mark in r.stdout) if accept else (r.returncode!=0 and not r.stdout)
            print(name,cmd[1].name,'PASS' if good else 'FAIL','expected',accept)
            failed|=not good
sys.exit(failed)
