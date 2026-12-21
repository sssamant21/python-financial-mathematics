"""Run exact Chapter 1 notebook cells and local authenticated HTTP check.

Usage: python review.py SOURCE.md OUTPUT_DIRECTORY PINNED_GIT_BLOB_SHA
Use an interpreter with nbclient, ipykernel, jupyterlab, numpy, pandas and matplotlib.
"""
import hashlib
import importlib.metadata
import json
import math
import os
from pathlib import Path
import platform
import re
import secrets
import socket
import subprocess
import sys
import tempfile
import time
import urllib.request
from fractions import Fraction

import nbformat
from nbclient import NotebookClient
from traitlets.config import Config

source,out,expected=sys.argv[1:4]
transport=sys.argv[4] if len(sys.argv)>4 else "tcp"
assert transport in ("tcp","ipc")
raw=Path(source).read_bytes()
blob=hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
assert blob==expected, (blob,expected)
out=Path(out)
out.mkdir(parents=True,exist_ok=True)
blocks=re.findall(r'^\x60\x60\x60python\n(.*?)^\x60\x60\x60',raw.decode(),re.M|re.S)
select=lambda marker: next(b for b in blocks if marker in b)
cells=[blocks[0],select('import pandas as pd'),select('future_value ='),select('cash_flows =')]
report=dict(blob=blob,transport=transport,platform=platform.platform(),interpreter=sys.executable,
            prefix=sys.prefix,base_prefix=sys.base_prefix,
            versions={p:importlib.metadata.version(p) for p in
                      ('numpy','pandas','matplotlib','jupyterlab','nbclient','ipykernel')},
            checks={})
try:
    with tempfile.TemporaryDirectory(prefix='book1-notebook-') as tmp:
        tmp=Path(tmp)
        kernel=tmp/'kernels'/'book1-qa'
        kernel.mkdir(parents=True)
        (kernel/'kernel.json').write_text(json.dumps(dict(
            argv=[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],
            display_name='Book 1 QA',language='python')))
        os.environ['JUPYTER_PATH']=str(tmp)
        nb=nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell(c) for c in cells])
        nb.metadata.kernelspec=dict(name='book1-qa',display_name='Book 1 QA',language='python')
        config=Config()
        config.KernelManager.transport=transport
        if transport=='ipc':
            config.KernelManager.ip=str(tmp/'kernel-ipc')
        NotebookClient(nb,timeout=60,kernel_name='book1-qa',config=config,
                       resources={'metadata':{'path':str(tmp)}}).execute()
        texts=[''.join(o.get('text','') for o in cell.outputs if o.output_type=='stream').strip()
               for cell in nb.cells]
        expected_fv=Fraction(1000)*Fraction(21,20)**3
        report['checks']['kernel_identity']=texts[0]==sys.executable
        report['checks']['library_versions']=all(v in texts[1] for p,v in report['versions'].items()
                                                 if p in ('numpy','pandas','matplotlib'))
        report['checks']['future_value']=math.isclose(float(texts[2]),float(expected_fv),rel_tol=1e-15,abs_tol=0)
        report['checks']['cash_flow_sum']=float(texts[3].splitlines()[-1])==sum((100,120,150))
        report['notebook_outputs']=texts
        nbformat.write(nb,out/'executed.ipynb')
        assert all(report['checks'].values()), report['checks']
        with socket.socket() as probe:
            probe.bind(('127.0.0.1',0)); port=probe.getsockname()[1]
        token=secrets.token_hex(24)
        args=[str(Path(sys.executable).parent/'jupyter'),'lab','--no-browser','--ip=127.0.0.1',
              f'--port={port}','--ServerApp.port_retries=0','--ServerApp.allow_root=True',
              f'--IdentityProvider.token={token}',f'--ServerApp.root_dir={tmp}']
        # Do not retain command line, server logs or token in evidence.
        with tempfile.TemporaryFile() as log:
            server=subprocess.Popen(args,stdout=log,stderr=subprocess.STDOUT)
            try:
                opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
                for _ in range(100):
                    if server.poll() is not None:break
                    try:
                        url=f'http://127.0.0.1:{port}/lab'
                        req=urllib.request.Request(url,headers={'Authorization':'token '+token})
                        with opener.open(req,timeout=1) as response:
                            status=response.status
                            html=response.read().decode()
                        if status==200 and 'jupyter' in html.lower():
                            report['checks']['authenticated_http']=True
                            break
                    except OSError:
                        time.sleep(.2)
                else:
                    report['checks']['authenticated_http']=False
                report['checks'].setdefault('authenticated_http',False)
            finally:
                server.terminate()
                try:server.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    server.kill();server.wait(timeout=5)
                report['checks']['server_stopped']=server.poll() is not None
        assert all(report['checks'].values()),report['checks']
finally:
    (out/'results.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
