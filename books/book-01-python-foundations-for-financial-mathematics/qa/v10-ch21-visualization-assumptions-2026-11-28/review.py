from pathlib import Path
from datetime import datetime,timezone,timedelta
import hashlib,math,re,subprocess,sys,tempfile,os
book=Path(__file__).resolve().parents[2]
root=book.parents[1]
# Reconcile prior V10 pins, not repeat installed execution.
for section,pin in [('21.11','7e98df4194191241042e19c5dba66873a8b4a852'),('21.12','7e98df4194191241042e19c5dba66873a8b4a852'),('21.13','c13faeefbb83044100436a01e6190c3439018743')]:
 p=next((book/'chapter-21').glob(section+'*'))
 old=subprocess.check_output(['git','-C',str(root),'show',pin+':'+str(p.relative_to(root))])
 old_fences=re.findall(r'```python\n(.*?)```',old.decode(),re.S)
 new_fences=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
 print(section,'prior/current executable fences identical',old_fences==new_fences)
 assert old_fences==new_fences
p=next((book/'chapter-21').glob('21.14*'));blocks=re.findall(r'```python\n(.*?)```',p.read_text(),re.S)
lab=blocks[0];test=next(x for x in blocks if 'class VisualizationTests' in x);example=next(x for x in blocks if 'fig.savefig' in x)
print('source SHA256',hashlib.sha256(p.read_bytes()).hexdigest(),flush=True)
os.environ['MPLBACKEND']='Agg'
import matplotlib
import matplotlib.pyplot as plt
print('Matplotlib',matplotlib.__version__,matplotlib.get_backend())
with tempfile.TemporaryDirectory() as t:
 t=Path(t);pkg=t/'financial_toolkit';pkg.mkdir()
 (pkg/'visualization.py').write_text(lab);(pkg/'__init__.py').write_text('from .visualization import plot_price_series\n')
 (t/'test_visualization.py').write_text(test);(t/'example.py').write_text(example)
 subprocess.run([sys.executable,'-m','compileall','-q',str(t)],check=True)
 subprocess.run([sys.executable,'-m','unittest','-v','test_visualization'],cwd=t,check=True)
 subprocess.run([sys.executable,'example.py'],cwd=t,check=True)
 assert (t/'synthetic_price.png').stat().st_size>0
ns={};exec(lab,ns);plot=ns['plot_price_series']
count=0
def check(p):
 global count
 assert p;count+=1
# Same structural inputs, different fictional basis labels: chart cannot authenticate basis.
a=datetime(2025,1,2,10,tzinfo=timezone(timedelta(hours=-5)));b=datetime(2025,1,3,15,tzinfo=timezone.utc)
times=[a,b];prices=[100.,50.]
for basis in ['Unadjusted','Adjusted']:
 fig,ax=plot(times,prices,'EXAMPLE','USD',basis)
 try:
  line=ax.lines[0];check(list(line.get_ydata())==prices)
  check(list(line.get_xdata())==[a.astimezone(timezone.utc),b])
  check(basis in ax.get_title());check(ax.get_ylabel()=='Price (USD)')
  check(times==[a,b] and prices==[100.,50.])
 finally:plt.close(fig)
# Caller split adjustment hypothetical: actual chart does not infer it.
fig,ax=plot(times,[50.,50.],'EXAMPLE','USD','Adjusted')
try:check(list(ax.lines[0].get_ydata())==[50.,50.])
finally:plt.close(fig)
check(not plt.get_fignums())
print(count,'supplemental predicates passed; three prior fence sets matched')
