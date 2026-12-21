"""Check authenticated local JupyterLab HTML independently of kernel startup."""
import json,os,secrets,socket,subprocess,sys,tempfile,time,urllib.request,urllib.error
from pathlib import Path
with tempfile.TemporaryDirectory(prefix='book1-lab-http-') as tmp:
    with socket.socket() as sock:
        sock.bind(('127.0.0.1',0))
        port=sock.getsockname()[1]
    token=secrets.token_hex(24)
    args=[str(Path(sys.executable).parent/'jupyter'),'lab','--no-browser','--ip=127.0.0.1',
          f'--port={port}','--ServerApp.port_retries=0','--ServerApp.allow_root=True',
          f'--IdentityProvider.token={token}',f'--ServerApp.root_dir={tmp}']
    result={'html_status':None,'api_status':None,'unauthenticated_api_status':None}
    with tempfile.TemporaryFile() as log:
        server=subprocess.Popen(args,stdout=log,stderr=subprocess.STDOUT)
        try:
            opener=urllib.request.build_opener(urllib.request.ProxyHandler({}))
            base=f'http://127.0.0.1:{port}'
            headers={'Authorization':'token '+token}
            for _ in range(100):
                if server.poll() is not None:break
                try:
                    with opener.open(urllib.request.Request(base+'/lab',headers=headers),timeout=1) as r:
                        code=r.status; html=r.read().decode()
                    if code==200 and 'jupyter' in html.lower():
                        result['html_status']=code
                        break
                except OSError: time.sleep(.2)
            if result['html_status']==200:
                with opener.open(urllib.request.Request(base+'/api/status',headers=headers),timeout=3) as r:
                    result['api_status']=r.status
                    result['api_fields']=sorted(json.load(r))
                # Separate opener: no auth header and no cookie jar.
                try:
                    with opener.open(base+'/api/status',timeout=3) as r:
                        result['unauthenticated_api_status']=r.status
                except urllib.error.HTTPError as exc:
                    result['unauthenticated_api_status']=exc.code
        finally:
            result['server_exit_before_cleanup']=server.poll()
            if server.poll() is None:
                server.terminate()
                try:server.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    server.kill();server.wait(timeout=5)
            result['server_stopped']=server.poll() is not None
            print(json.dumps(result,indent=2))
assert result['html_status']==result['api_status']==200 and result['unauthenticated_api_status'] in (401,403) and result['server_stopped']
