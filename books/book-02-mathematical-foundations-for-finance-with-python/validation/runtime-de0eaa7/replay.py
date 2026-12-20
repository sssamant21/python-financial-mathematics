import pathlib,subprocess,sys,concurrent.futures,os,json
root=pathlib.Path(sys.argv[1])
files=sorted(p for p in root.rglob('*.py') if p.resolve()!=pathlib.Path(__file__).resolve())
for p in files: compile(p.read_bytes(),str(p),'exec')
checks=[p for p in files if p.name.startswith(('check_','test_'))]
def run(p):
 r=subprocess.run([sys.executable,'-B',p.name],cwd=p.parent,capture_output=True,text=True,timeout=120,env=dict(os.environ,OPENBLAS_NUM_THREADS='1'))
 return [str(p.relative_to(root)),r.returncode,r.stdout,r.stderr]
with concurrent.futures.ThreadPoolExecutor(4) as pool: rows=list(pool.map(run,checks))
print(len(files),len(rows),[(p,c,e[-250:]) for p,c,o,e in rows if c])
pathlib.Path('checks.json').write_text(json.dumps(rows))
