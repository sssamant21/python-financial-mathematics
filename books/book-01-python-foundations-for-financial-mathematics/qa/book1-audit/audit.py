"""Run from Book 1 root after reviewing the manuscript code. Requires Python 3.12."""
import re,json,csv,sys,hashlib,os,subprocess,tempfile,concurrent.futures,platform,importlib.metadata
from pathlib import Path
q=Path(__file__).parent.resolve()
base=json.loads((q/'base.json').read_text())
toc=dict(re.findall(r'^(\d+\.\d+) — (.+?)\s*$',Path('MASTER-TOC.md').read_text(),re.M))
def blob(p):
    d=p.read_bytes()
    return hashlib.sha1(f'blob {len(d)}\0'.encode()+d).hexdigest()
def blocks(s,lang='(?:python|py)'):
    return [m[2] for m in re.finditer(r'(?ms)^(`{3,}|~{3,})'+lang+r'[ \t]*\n(.*?)^\1[ \t]*$',s)]
def code(ch,n):
    p=next(p for p in Path(f'chapter-{ch:02}').glob(f'{ch}.{n:02}-*.md') if 'solutions-and-' not in p.name)
    return blocks(p.read_text())
def run(args,wd,timeout=70):
    if sys.platform=="win32":
        timeout=max(480,timeout)
    try:
        env={**os.environ,'OPENBLAS_NUM_THREADS':'1','MPLBACKEND':'Agg','MPLCONFIGDIR':str(wd/'mpl'),'HOME':str(wd),'PYTHONDONTWRITEBYTECODE':'1'}
        r=subprocess.run([sys.executable,*args],cwd=wd,capture_output=True,text=True,timeout=timeout,env=env)
        return r.returncode,(r.stdout+r.stderr).replace(str(wd),'<work>')
    except subprocess.TimeoutExpired:return 124,'TIMEOUT'
def files_for(ch,n,comp,s,py):
    files={}
    for i,src in enumerate(py):
        if 'unittest' not in src or 'def test_' not in src:continue
        if ch==3:
            if n==13:files['reproducibility_lab.py']=code(3,12)[-1]
            else:files['financial_functions.py']=code(3,14)[0]
        if ch==4 and comp:files['portfolio_holdings_manager.py']=code(4,13)[0]
        if ch==5:
            if n>=12:continue
            names={1:['holdings_core','run_holdings'],2:['quantity_rules','import_styles'],3:[],4:['schedule_utils','run_schedule'],5:['finance_lab/holdings','finance_lab/views','finance_lab/__init__','finance_lab/__main__'],9:['financial_layout/__init__','financial_layout/quantities','financial_layout/__main__'],10:['configuration','config_demo'],11:['research']}[n]
            for key,body in zip(names,py[i-len(names):i]):files[key+'.py']=body
            for key,body in zip({9:['fixtures/holdings.json'],10:['development.json'],11:['inflows.json','settings.json']}.get(n,[]),blocks(s,'json')):files[key]=body
        if ch in (6,7,8) or (ch,n) in [(17,14),(20,15),(21,1),(21,2),(21,4),(21,16)]:
            deps=[x for x in re.findall(r'^from (\w+) import',src,re.M) if x not in sys.stdlib_module_names and x not in ('numpy','pandas','matplotlib','scipy','openpyxl')]
            if deps and i:files[deps[-1]+'.py']=max(py[:i],key=len)
            if (ch,n)==(7,17):files['panel.py']=py[0]
            if (ch,n) in ((7,5),(7,17),(8,13)):files['holdings.csv' if n==5 else 'prices.csv']=blocks(s,'csv')[0]
        if ch==21 and n==3:
            files['financial_toolkit/__init__.py'],files['financial_toolkit/time_value.py']=py[:2]
        if ch==21 and 5<=n<=17 and n!=16:
            for j,key in enumerate('time_value cashflows loans bonds returns portfolio statistics simulation validation visualization'.split(),5):
                if j>n:break
                files['financial_toolkit/'+key+'.py'],files['financial_toolkit/__init__.py']=code(21,j)[:2]
            if n==17:files['examples/integrated_case.py']=py[0]
        if (ch,n) in [(5,9),(21,17)]:
            files['tests/__init__.py']=''
            files['tests/test_section.py']=src
        else:files['test_section.py']=src
    return files
def audit(path):
    p=Path(path)
    s=p.read_text()
    match=re.match(r'(\d+)\.(\d+)-',p.name)
    if not match:return
    ch,n=map(int,match.groups())
    sid=f'{ch}.{n}'
    comp='solutions-and-reference' in p.name
    label=sid+('-solutions' if comp else '')
    py=blocks(s)
    title=s.splitlines()[0].lstrip('# ').strip()
    issues=[]
    if not comp and title!=sid+' — '+toc.get(sid,'?'):issues.append('TOC title comparison')
    logs=[]
    for i,src in enumerate(py,1):
        try:compile(src,path,'exec')
        except SyntaxError as e:issues.append(f'check context of fence {i}');logs.append(f'{i} {e}')
    urls=sorted(set(re.findall(r'https?://[^\s)>\]]+',s)))
    refs=[line for line in s.splitlines() if re.match(r'^#+ .*?(?:[Rr]eferences|[Ss]ources)',line)]
    tests='pending';count=0;types='pending'
    files=files_for(ch,n,comp,s,py)
    if files:
        with tempfile.TemporaryDirectory() as td:
            wd=Path(td)
            for name,src in files.items():
                f=wd/name;f.parent.mkdir(parents=True,exist_ok=True);f.write_text(src)
            target='tests.test_section' if 'tests/test_section.py' in files else 'test_section'
            rc,out=run(['-m','unittest','-v',target],wd)
            found=re.search(r'Ran (\d+) test',out)
            count=int(found.group(1)) if found else 0
            tests='pass' if not rc and count and out.strip().endswith('OK') else 'inspect'
            logs.append(out)
            # Check each standalone target with its own project path.
            if ch in (3,4):
                tr,details=run(['-m','mypy','--strict','--cache-dir',str(work/('cache'+str(ch)+str(n)+str(comp))),'.'],wd)
                types='pass' if tr==0 else 'inspect'
                logs.append(details)
            else:
                folder=work/('s'+label.replace('.','_').replace('-','_'))
                for name,src in files.items():
                    if name.endswith('.py'):
                        f=folder/name;f.parent.mkdir(exist_ok=True,parents=True);f.write_text(src)
                (folder/'__init__.py').touch()
    prior='prior scoped' if ch<=3 or ch==4 and n<=10 else 'pending'
    return dict(section=label,path=path,blob=blob(p),prior=prior,python_fences=len(py),compile_title=' | '.join(issues) or 'clear',test_status=tests,tests_run=count,strict=types,reference_headings=len(refs),url_count=len(urls),math_finance='pending',explanation='pending',sources='pending',release='hold'),urls,logs
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        work=Path(tmp)
        with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
            data=[x for x in pool.map(audit,sorted(base)) if x]
        rows=[x[0] for x in data]
        assert len(rows)==330 and len([r for r in rows if 'solutions' not in r['section']])==322
        print(len(rows),sum(x['tests_run'] for x in rows),flush=True)
        (q/'runtime.log').write_text(''.join('### '+r['section']+'\n'+'\n'.join(logs)+'\n' for r,urls,logs in data if logs))
        rc,out=run(['-m','mypy','--strict','--no-incremental','--cache-dir=/dev/null',*[p.name for p in work.glob('s*')]],work,180)
        (q/'strict.log').write_text(f'exit={rc}\n'+out)
        for row in rows:
            if row['test_status']!='pending' and row['strict']=='pending':
                folder='s'+row['section'].replace('.','_').replace('-','_')+'/'
                row['strict']='inspect batch' if rc not in (0,1) or folder in out else 'no batch diagnostics'
        with (q/'sections.csv').open('w') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
        (q/'sources.tsv').write_text(''.join(f"{row['section']}\t{url}\n" for row,urls,logs in data for url in urls))
        (q/'environment.txt').write_text(sys.version+'\n'+platform.platform()+'\n'+'\n'.join(x+' '+importlib.metadata.version(x) for x in ('numpy','scipy','matplotlib','pandas','mypy','openpyxl')))

